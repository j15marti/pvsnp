"""GCR-7 YES-only adversary. Python 3.10+. Run directly for self-tests.
Affine forms are integer masks: bit 0 is one, next bits inputs, then ANDs.
Vertices are zero based. The step deletes the last vertex.
"""
from dataclasses import dataclass
from itertools import combinations, product
from math import comb
from random import Random

def bit(i):
    return 1 << (i+1)

def edges(n):
    return list(combinations(range(n),2))

def sub(a, mapping):
    b = 0
    while a:
        v = a & -a
        b ^= mapping[v.bit_length()-1]
        a ^= v
    return b

@dataclass
class Circuit:
    m: int
    gates: list
    out: list

    def run(self,x):
        assert len(x)==self.m
        state=1+sum(bit(i)*v for i,v in enumerate(x))
        def val(a):
            return (state&a).bit_count()%2
        for j,(a,b) in enumerate(self.gates):
            state |= bit(self.m+j)*(val(a)&val(b))
        return [val(a) for a in self.out]

    def change(self,inputs,m,skip=-1,repl=0):
        mapping=[1]+inputs
        gates=[]
        for j,(a,b) in enumerate(self.gates):
            if j==skip:
                mapping.append(sub(repl,mapping))
            else:
                mapping.append(bit(m+len(gates)))
                gates.append((sub(a,mapping),sub(b,mapping)))
        return Circuit(m,gates,[sub(a,mapping) for a in self.out])

def valid(x,w,k):
    return sum(w)>=k and all(e or not(w[i] and w[j])
        for e,(i,j) in zip(x,edges(len(w))))

@dataclass
class Failure:
    x: list
    witness: list

def checked(c,x,w,k):
    assert valid(x,w,k) and not valid(x,c.run(x),k)
    return Failure(x,w)

@dataclass
class Step:
    parent: Circuit
    child: Circuit
    embedding: Circuit
    k: int

    def lift(self,f):
        checked(self.child,f.x,f.witness,self.k)
        x=self.embedding.run(f.x)
        return checked(self.parent,x,f.witness+[0],self.k)

def indices(mask):
    while mask:
        b=mask & -mask
        yield b.bit_length()-1
        mask ^= b

def prune(c):
    """Linear dependencies of quadratic parts in inputs and kept products."""
    table={}
    mapping=[1]+[bit(i) for i in range(c.m)]
    kept=[]
    for left,right in c.gates:
        a,b=sub(left,mapping),sub(right,mapping)
        linear=0
        terms=set()
        for i in indices(a):
            for j in indices(b):
                if not i or not j or i==j:
                    linear ^= 1<<max(i,j)
                else:
                    pair=(min(i,j),max(i,j))
                    terms.symmetric_difference_update([pair])
        while terms:
            key=max(terms)
            if key not in table: break
            old,mask=table[key]
            terms ^= old
            linear ^= mask
        if terms:
            wire=bit(c.m+len(kept))
            kept.append((a,b))
            table[max(terms)]=(terms,wire^linear)
            mapping.append(wire)
        else:
            mapping.append(linear)
    return Circuit(c.m,kept,[sub(a,mapping) for a in c.out])

def common(c,identity=0):
    """Affine consequences of joint quadratic equations, modulo identity=0."""
    basis={}
    piv={}
    def insert(a,b,lin=0):
        terms=set()
        for i in indices(a):
            for j in indices(b):
                if not i or not j or i==j:
                    lin ^= 1<<max(i,j)
                else:
                    terms.symmetric_difference_update([(min(i,j),max(i,j))])
        while terms:
            key=max(terms)
            if key not in basis:
                basis[key]=(terms,lin)
                return
            old,v=basis[key]
            terms ^= old
            lin ^= v
        while lin.bit_length()>c.m+1:
            j=lin.bit_length()-1
            if j not in piv:
                piv[j]=lin
                return
            lin ^= piv[j]
    for j,(a,b) in enumerate(c.gates):
        g=bit(c.m+j)
        insert(a,b,g)
        insert(g,a^1)
        insert(g,b^1)
    if identity:
        for j in range(1+c.m+len(c.gates)):
            insert(identity,1<<j)
    mapping=[1]+[bit(i) for i in range(c.m)]
    gates=[]
    for a,b in c.gates:
        j=len(mapping)
        if j in piv:
            mapping.append(sub(piv[j]^(1<<j),mapping))
        else:
            mapping.append(bit(c.m+len(gates)))
            gates.append((sub(a,mapping),sub(b,mapping)))
    return Circuit(c.m,gates,[sub(a,mapping) for a in c.out])

def close(c,identity=0):
    while True:
        smaller=common(c,identity)
        identity=0
        if len(smaller.gates)==len(c.gates): return smaller
        c=smaller

def reduce_at(parent,n,k,w,B,legacy=False):
    E=edges(n)
    O=[v for v in range(n) if v!=w]
    def edge(i,j): return tuple(sorted((i,j)))
    S=[edge(w,v) for v in B]
    X=[e for e in E if e not in S]
    M=len(X)
    R=[edge(w,v) for v in O if v not in B]
    c=parent.change([bit((X+S).index(e)) for e in E],len(E))
    c.out += [bit((X+S).index(e)) for e in E]
    live=sum(bit(M+i) for i in range(len(S)))
    def test(on,free):
        y=c.run([int(e in on) for e in X]+[int(bool(free&bit(M+i))) for i in range(len(S))])
        ans,x=y[:n],y[n:]
        if not valid(x,ans,k):
            for omitted in O:
                subset=[a for a in O if a!=omitted][:k]
                z=[int(i in subset) for i in range(n)]
                if valid(x,z,k): return checked(parent,x,z,k)
            raise AssertionError("no test witness")
    while live:
        state=(1<<(1+c.m))-1
        for j,(a,b) in enumerate(c.gates):
            h=a if a&live else b
            if h&live: break
            state |= bit(c.m+j)*(((state&a).bit_count()*(state&b).bit_count())%2)
        else:
            change=live&-live
            for on in [set(X),set(combinations(O[:k],2))]:
                for free in (live,live^change):
                    f=test(on,free)
                    if f: return f
            raise AssertionError("stall")
        value=(state&h).bit_count()%2
        other=b if a&live else a
        v=h&live
        v &= -v
        inputs=[bit(i) for i in range(c.m)]
        inputs[v.bit_length()-2]=h^v^value
        # Only earlier wires occur in the replacement.
        repl=sub(other,[1]+inputs+[bit(c.m+i) for i in range(j)]) if value else 0
        c=c.change(inputs,c.m,j,repl)
        live ^= v
    outside=set(combinations(O,2))
    broken=outside-{edge(B[0],B[1])}
    for on in [set(X),outside,broken]+[broken|{e} for e in R]:
        f=test(on,0)
        if f: return f
    table={e:bit(i) for i,e in enumerate(combinations(O,2))}
    emb=c.change([table.get(e,0) for e in X]+[0]*len(S),len(table))
    base=Circuit(emb.m,emb.gates,[emb.out[i] for i in O])
    if legacy:
        row=emb.out[w]
        j=row.bit_length()-base.m-2
        child=prune(base.change([bit(i) for i in range(base.m)],base.m,j,row^bit(base.m+j)))
    else:
        child=close(base,emb.out[w])
    emb.out=emb.out[n:]
    assert len(child.gates)<=len(parent.gates)-k+1
    return Move(parent,child,emb,k,w)

@dataclass
class Move:
    parent: Circuit
    child: Circuit
    embedding: Circuit
    k: int
    w: int
    def lift(self,f):
        checked(self.child,f.x,f.witness,self.k)
        z=f.witness.copy()
        z.insert(self.w,0)
        return checked(self.parent,self.embedding.run(f.x),z,self.k)

def reduce_best(c,n,k):
    full=[1]*c.m
    ans=c.run(full)
    if not valid(full,ans,k): return checked(c,full,[1]*n,k)
    marked=[i for i,a in enumerate(ans) if a][:k]
    best=None
    for w in marked:
        for skip in marked:
            if w==skip: continue
            B=[v for v in marked if v!=w and v!=skip]
            a=reduce_at(c,n,k,w,B)
            if isinstance(a,Failure): return a
            if best is None or len(a.child.gates)<len(best.child.gates): best=a
    return best

def terminal(c,n,k):
    assert n==k+1 and len(c.gates)<2*k-3
    E=edges(n)
    full=[1]*len(E)
    y=c.run(full)
    if not valid(full,y,k): return checked(c,full,[1]*n,k)
    prefix=max(0,len(c.gates)-k+1)
    basis={}
    for i in [j for j in range(n) if y[j]][:k]:
        row=c.out[i]>>(1+c.m+prefix)
        support=1<<i
        while row and row.bit_length() in basis:
            b,a=basis[row.bit_length()]
            row ^= b
            support ^= a
        if not row: break
        basis[row.bit_length()]=(row,support)
    assert not row and support
    v=support.bit_length()-1
    star=[1<<i for i,e in enumerate(E) if v in e]
    directions=[a^star[0] for a in star[1:]]
    def state(x):
        mask=1+sum(bit(i)*a for i,a in enumerate(full)) ^ (x<<1)
        for j,(a,b) in enumerate(c.gates[:prefix]):
            mask |= bit(c.m+j)*((a&mask).bit_count()%2)*((b&mask).bit_count()%2)
        return mask
    zero=state(0)
    for left,_ in c.gates[:prefix]:
        def changed(x):
            return ((state(x)^zero)&left).bit_count()%2
        pivot=next((x for x in directions if changed(x)),0)
        if pivot:
            directions=[x^pivot if changed(x) else x for x in directions if x!=pivot]
    p,q=directions[:2]
    for a in (p,q,p^q):
        x=[1^((a>>i)&1) for i in range(c.m)]
        if not valid(x,c.run(x),k):
            return checked(c,x,[int(i!=v) for i in range(n)],k)
    raise AssertionError("common kernel parity contradiction")

def terminal_rank(c,n,k):
    assert n==k+1 and len(c.gates)<k
    E=edges(n)
    for v in range(n):
        star=[i for i,e in enumerate(E) if v in e]
        for size in (2,3):
            for missing in combinations(star,size):
                x=[int(i not in missing) for i in range(len(E))]
                if not valid(x,c.run(x),k):
                    return checked(c,x,[int(i!=v) for i in range(n)],k)
    raise AssertionError("undersized selector passed terminal tests")

def attack(c,n,k):
    history=[]
    while n-k>=2:
        a=reduce_best(c,n,k)
        if isinstance(a,Failure):
            f=a
            break
        history.append(a)
        c,n=a.child,n-1
    else:
        if len(c.gates)>=2*k-3: return history
        f=terminal(c,n,k)
    for a in reversed(history):
        f=a.lift(f)
    return f

def selftest():
    rng=Random(104)
    for _ in range(100):
        gates=[tuple(rng.randrange(bit(4+j)) for _ in range(2)) for j in range(10)]
        c=Circuit(4,gates,[bit(4+i) for i in range(10)])
        eq=rng.randrange(bit(14))
        for f in [0,eq]:
            a=close(c,f)
            for x in product((0,1),repeat=4):
                mask=1+sum(bit(i)*v for i,v in enumerate(list(x)+c.run(x)))
                if not (mask&f).bit_count()%2: assert a.run(x)==c.run(x)
    for t in (1,8,32):
        gates=[]
        for i in range(t):
            a,b,z=[bit(3*i+j) for j in range(3)]
            g=bit(3*t+3*i)
            gates.extend([(a,b),(g,z),(g,z^a)])
        c=Circuit(3*t,gates,[bit(3*t+j) for j in range(len(gates))])
        print("original, old, joint",len(gates),len(prune(c).gates),len(close(c).gates))
        assert len(prune(c).gates)==3*t and len(close(c).gates)==2*t
    for n,k in [(6,4),(7,4)]:
        E=edges(n)
        m=len(E)
        gates=[]
        def mul(x,y):
            gates.append((x,y))
            return bit(m+len(gates)-1)
        seen=0
        out=[0]*n
        for S in combinations(range(n),k):
            h=1
            for e in combinations(S,2): h=mul(h,bit(E.index(e)))
            chosen=mul(h,1^seen)
            seen ^= chosen
            for i in S: out[i] ^= chosen
        c=Circuit(m,gates,out)
        raw=c
        c=close(c)
        print("pre-pruned parent",len(c.gates))
        counts=[]
        old=[]
        for w in range(k):
            for skip in range(k):
                if w==skip: continue
                a=reduce_at(c,n,k,w,[v for v in range(k) if v not in (w,skip)])
                counts.append(len(a.child.gates))
                old.append(len(reduce_at(c,n,k,w,[v for v in range(k) if v not in (w,skip)],True).child.gates))
        a=reduce_best(c,n,k)
        print("legacy min/max",min(old),max(old))
        print("n, original, min/max child",n,len(gates),min(counts),max(counts))
        assert min(counts)==len(a.child.gates)
        for x in product((0,1),repeat=a.child.m):
            if any(all(x[edges(n-1).index(e)] for e in combinations(S,2))
                   for S in combinations(range(n-1),k)):
                assert valid(x,a.child.run(x),k)
        c=raw
        # Hide a corruption on one outside graph absent from local tests.
        w=0
        h=1
        for e in combinations(range(1,n),2):
            h=mul(h,bit(E.index(e))^int(e in [(1,n-1),(2,n-1)]))
        bad=Circuit(m,gates,[out[0]]+[v^h for v in out[1:]])
        a=reduce_at(bad,n,k,0,[1,2])
        x=[int(e not in [(0,n-2),(1,n-2)]) for e in edges(n-1)]
        f=a.lift(Failure(x,[1]*k+[0]*(n-1-k)))
        checked(bad,f.x,f.witness,k)
    for n,k in [(6,4),(9,6),(12,8)]:
        for s in range((n-k+1)*(k-1)-1):
            m=comb(n,2)
            gates=[tuple(rng.randrange(bit(m+j)) for _ in range(2)) for j in range(s)]
            c=Circuit(m,gates,[rng.randrange(bit(m+s)) for _ in range(n)])
            c.out=[a^b^1 for a,b in zip(c.out,c.run([1]*m))]
            f=attack(c,n,k)
            checked(c,f.x,f.witness,k)
    print("All tests passed")

if __name__=="__main__": selftest()
