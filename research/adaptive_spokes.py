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

def reduce_one(parent,n,k):
    d=n-k
    assert d>=2 and k>=4 and d+2<k
    q=d+1
    w=n-1
    U=list(range(d+1,w))
    E=edges(n)
    assert parent.m==len(E) and len(parent.out)==n
    X=[e for e in E if not(e[1]==w and e[0]<q)]
    M=len(X)
    forms={e:bit(i) for i,e in enumerate(X)}
    for i in range(q):
        forms[i,w]=bit(M+i)
    c=parent.change([forms[e] for e in E],M+q)
    c.out += [forms[e] for e in E]
    live=sum(bit(M+i) for i in range(q))

    def probe(on,v=0):
        result=c.run([int(e in on) for e in X]+
                     [int(bool(v & bit(M+i))) for i in range(q)])
        y,x=result[:n],result[n:]
        if valid(x,y,k):
            return y
        # Only for the explicit tests, whose cliques are listed below.
        for S in candidates:
            a=[int(i in S) for i in range(n)]
            if valid(x,a,k):
                return checked(parent,x,a,k)
        raise AssertionError("test lacks a witness")

    while live.bit_count()>1:
        for j,(a,b) in enumerate(c.gates):
            h=a if a&live else b
            if h&live:
                break
        else:
            p,r=[i for i in range(q) if bit(M+i)&live][:2]
            for active in (False,True):
                if active:
                    on=set(combinations(U,2))|{(i,u) for i in (p,r) for u in U}|{(u,w) for u in U}
                    candidates=[U+[w,p],U+[w,r]]
                else:
                    candidates=[list(range(k))]
                    on=set(combinations(range(k),2))
                for s in (bit(M+p),bit(M+r)):
                    result=probe(on,s)
                    if isinstance(result,Failure): return result
            raise AssertionError("inconsistent slopes")
        pivot=(h&live)&-(h&live)
        # Solve h=0. Its earlier product references must be reindexed
        # only after the removed product, so they keep their indices.
        inputs=[bit(i) for i in range(c.m)]
        inputs[pivot.bit_length()-2]=h^pivot
        c=c.change(inputs,c.m,j,0)
        live ^= pivot

    one=live
    p=one.bit_length()-2-M
    r,z=[i for i in range(q) if i!=p][:2]
    for a,b in ((0,0),(0,1),(1,0),(1,1)):
        on=set(combinations(U,2))|{(i,u) for i in (p,r,z) for u in U}
        on |= {(u,w) for u in U[3:]}
        if a: on.add((U[0],w))
        else: on.add(tuple(sorted((p,z))))
        if b: on.add((U[1],w))
        else: on.add(tuple(sorted((r,z))))
        candidates=[U+[w,p],U+[w,r],U+[z,p],U+[z,r]]
        if a==b: on.add((U[2],w))
        result=probe(on,one)
        if isinstance(result,Failure): return result
        assert result[w]==a*b

    remaining=edges(n-1)
    table={e:bit(i) for i,e in enumerate(remaining)}
    m=len(remaining)
    emb=c.change([table.get(e,0) for e in X]+[int(i==p) for i in range(q)],m)
    identity=emb.out[w]
    j=identity.bit_length()-2-m
    assert j>=0
    child=emb.change([bit(i) for i in range(m)],m,j,identity^bit(m+j))
    child.out=child.out[:w]
    emb.out=emb.out[n:]
    assert len(child.gates)==len(parent.gates)-q
    return Step(parent,prune(child),emb,k)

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
        a=reduce_one(c,n,k)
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
    rng=Random(13)
    for l in (3,4,5,6):
        n,k=3*l,2*l
        m=comb(n,2)
        for s in range(sum(d+1 for d in range(2,l+1))+2*k-3):
            gates=[tuple(rng.randrange(bit(m+j)) for _ in range(2)) for j in range(s)]
            c=Circuit(m,gates,[rng.randrange(bit(m+s)) for _ in range(n)])
            f=attack(c,n,k)
            checked(c,f.x,f.witness,k)
    for k in range(5,14):
        n=k+1
        m=comb(n,2)
        for s in range(2*k-3):
            gates=[tuple(rng.randrange(bit(m+j)) for _ in range(2)) for j in range(s)]
            c=Circuit(m,gates,[rng.randrange(bit(m+s)) for _ in range(n)])
            c.out=[a^b^1 for a,b in zip(c.out,c.run([1]*m))]
            f=terminal(c,n,k)
            checked(c,f.x,f.witness,k)
    # Correct exhaustive solver and an intentionally faulty version.
    n,k=7,5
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
        for e in combinations(S,2):
            h=mul(h,bit(E.index(e)))
        chosen=mul(h,1^seen)
        seen ^= chosen
        for i in S: out[i] ^= chosen
    c=Circuit(m,gates,out)
    a=reduce_one(c,n,k)
    assert isinstance(a,Step)
    for mask in range(1<<a.child.m):
        x=[(mask>>j)&1 for j in range(a.child.m)]
        if any(all(x[edges(n-1).index(e)] for e in combinations(S,2))
               for S in combinations(range(n-1),k)):
            assert valid(x,a.child.run(x),k)
    # Erase vertex 0 from the answer only when all outside edges are present.
    h=1
    for e in edges(n-1):
        h=mul(h,bit(E.index(e)))
    bad=Circuit(m,gates,[v^h if i==0 else v for i,v in enumerate(out)])
    a=reduce_one(bad,n,k)
    assert isinstance(a,Step)
    x=[1]*a.child.m
    # Force an unmistakable invalid answer by toggling all outside bits instead.
    bad=Circuit(m,gates,[v^h if i<n-1 else v for i,v in enumerate(out)])
    a=reduce_one(bad,n,k)
    f=a.lift(Failure(x,[1]*(n-1)))
    checked(bad,f.x,f.witness,k)
    # Corrupt only the identity used during final pruning. A child error
    # must still lift, even if the other original output bits were correct.
    final=mul(1,h)
    bad=Circuit(m,gates,out[:-1]+[out[-1]^final])
    a=reduce_one(bad,n,k)
    assert isinstance(a,Step)
    # If the removed product has no downstream uses the child may be correct.
    # Add an equivalent output expression via another copy of the trigger.
    copy=mul(h,1)
    bad=Circuit(m,gates,[v^final^copy for v in out[:-1]]+[out[-1]^final])
    a=reduce_one(bad,n,k)
    f=a.lift(Failure(x,[1]*(n-1)))
    checked(bad,f.x,f.witness,k)
    for _ in range(100):
        m=5
        gates=[tuple(rng.randrange(bit(m+j)) for _ in range(2)) for j in range(12)]
        circuit=Circuit(m,gates,[bit(m+j) for j in range(12)])
        small=prune(circuit)
        for x in product((0,1),repeat=m):
            assert circuit.run(x)==small.run(x)
    # Exercise each spare-vertex ordering and all four control corners.
    for d in range(2,6):
        k=d+3
        n=k+d
        w=n-1
        U=list(range(d+1,w))
        for p in range(d+1):
            r,z=[i for i in range(d+1) if i!=p][:2]
            for a,b in product((0,1),repeat=2):
                for wr,wz in product((0,1),repeat=2):
                    on=set(combinations(U,2))|{(i,u) for i in (p,r,z) for u in U}
                    on |= {(u,w) for u in U[3:]}|{(p,w)}
                    for i,v in enumerate((a,b,a==b)):
                        if v: on.add((U[i],w))
                    if not a: on.add(tuple(sorted((p,z))))
                    if not b: on.add(tuple(sorted((r,z))))
                    if wr: on.add((r,w))
                    if wz: on.add((z,w))
                    winners=[S for S in combinations(range(n),k) if set(combinations(S,2))<=on]
                    assert winners and all((w in S)==(a*b) for S in winners)
    print("Passed attacks, exhaustive six-vertex residual, lifting, quadratic pruning and corners")

if __name__=="__main__":
    selftest()
