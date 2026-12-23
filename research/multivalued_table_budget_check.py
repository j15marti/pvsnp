"""Finite checks for the multivalued table budget and algebraic oracle ledger."""
from itertools import product
from math import isqrt
from random import Random
from hashlib import sha256
import json

def pack(bits):
    return sum(int(v)<<i for i,v in enumerate(bits))

def digits(index, n, base=2):
    return tuple((index//(base**i))%base for i in range(n))

def bit_test(mask,index):
    # Exact arithmetic predicate from the manuscript.
    return mask % (1<<(index+1)) >= (1<<index)

class Bank:
    def __init__(self,n,q):
        self.n=n
        self.q=q
        self.rows=[]
        self.rules=[]
        for i in range(n):
            self.add((i,),lambda b:b in (0,1))
    def var(self, inputs, rule):
        out=self.n
        self.n+=1
        self.rules.append((out,inputs,rule))
        self.add(inputs+(out,),lambda *v: v[-1]==rule(*v[:-1]))
        return out
    def add(self,scope,pred):
        canon=tuple(sorted(scope))
        perm=tuple(canon.index(v) for v in scope)
        assert len(set(scope))==len(scope)
        mask=0
        for tup in product(range(self.q),repeat=len(scope)):
            if pred(*(tup[i] for i in perm)):
                idx=sum(v*self.q**i for i,v in enumerate(tup))
                mask|=1<<idx
        self.rows.append((canon,mask))
        return len(self.rows)-1
    def eval(self,row,values):
        scope,mask=row
        idx=sum(values[v]*self.q**i for i,v in enumerate(scope))
        return bit_test(mask,idx)
    def lift(self,bits):
        values=list(bits)
        # Rules can use a separately supplied suffix coder.
        for out,inputs,rule in self.rules:
            assert out==len(values)
            v=rule(*(values[i] for i in inputs))
            assert 0<=v<self.q
            values.append(v)
        return values

def compile_table(ell,r,q,truth):
    bank=Bank(ell,q)
    blocks=[tuple(range(j*ell//r,(j+1)*ell//r)) for j in range(r)]
    options=[]
    for ids in blocks:
        t=min((q-1).bit_length()-1,len(ids))
        p=len(ids)-t
        pre,suf=ids[:p],ids[p:]
        # A code node is defined by unary/binary bit checks, not a long row.
        s=bank.n
        bank.n+=1
        bank.rules.append((s,suf,lambda *v:pack(v)))
        bank.add((s,),lambda v,t=t:v<1<<t)
        for i,b in enumerate(suf):
            bank.add((s,b),lambda v,x,i=i: (v>>i&1)==x)
        flags={():bank.var((),lambda:1)}
        for j,i in enumerate(pre,1):
            for alpha in product((0,1),repeat=j):
                flags[alpha]=bank.var((flags[alpha[:-1]],i),
                    lambda flag,v,bit=alpha[-1]:int(flag==1 and v==bit))
        block=[]
        for alpha in product((0,1),repeat=p):
            y=bank.var((flags[alpha],s),lambda flag,v:1+v if flag==1 else 0)
            block.append((alpha,y,t))
        options.append(block)
    base_count=len(bank.rows)
    lookup={}
    for choice in product(*options):
        scope=tuple(x[1] for x in choice)
        def pred(*v):
            if 0 in v or any(x>1<<c[2] for x,c in zip(v,choice)):
                return True
            bits=tuple(b for c,x in zip(choice,v) for b in c[0]+digits(x-1,c[2]))
            return bool(truth>>pack(bits)&1)
        row=bank.add(scope,pred)
        assert tuple(sorted(scope))==scope
        for suffixes in product(*(range(1<<c[2]) for c in choice)):
            bits=tuple(b for c,x in zip(choice,suffixes) for b in c[0]+digits(x,c[2]))
            lookup[pack(bits)]=(row,sum((x+1)*q**i for i,x in enumerate(suffixes)))
    assert len(lookup)==1<<ell and len(set(lookup.values()))==1<<ell
    return bank,base_count,lookup

def test_table(ell,r,q,truth,coupled=False):
    bank,base,lookup=compile_table(ell,r,q,truth)
    M=1<<ell
    if coupled:
        assert bank.n<=q and len(bank.rows)<=q  # pad declarations to N=q
    for i in range(M):
        x=bank.lift(digits(i,ell))
        assert all(bank.eval(row,x) for row in bank.rows[:base])
        optional=bank.rows[base:]
        assert all(bank.eval(row,x) for row in optional)==bool(truth>>i&1)
        # The sole slot carrying this source bit.
        row,idx=lookup[i]
        scope,mask=bank.rows[row]
        assert idx==sum(x[v]*q**j for j,v in enumerate(scope))
        assert bit_test(mask,idx)==bool(truth>>i&1)
    # Toggle one source bit, check exact canonical provenance and rows.
    i=M//3
    b2,base2,l2=compile_table(ell,r,q,truth^(1<<i))
    assert base==base2 and lookup==l2
    rr,idx=lookup[i]
    assert all(a[0]==b[0] and a[1]^b[1]==((1<<idx) if j==rr else 0)
               for j,(a,b) in enumerate(zip(bank.rows,b2.rows)))
    key=json.dumps([ell,r,q,[row[0] for row in bank.rows],sorted(lookup.items())],
                   separators=(",",":")).encode()
    print("table",ell,r,q,"variables",bank.n,"rows",len(bank.rows),
          "source-pins",M,"key",sha256(key).hexdigest()[:16])
    return M

def next_prime(n):
    # Only for small finite tests, not a claim about finding huge primes.
    p=n+1
    while any(p%d==0 for d in range(2,isqrt(p)+1)):
        p+=1
    return p

def mle(table,ell,p,z):
    acc=0
    for i in range(1<<ell):
        if table>>i&1:
            w=1
            for j in range(ell):
                w=w*(z[j] if i>>j&1 else 1-z[j])%p
            acc=(acc+w)%p
    return acc

def field_test(ell,table,p):
    M=1<<ell
    assert p>M and p%2
    half=pow(2,-1,p)
    assert mle(table,ell,p,[half]*ell)*M%p==table.bit_count()
    logp=p.bit_length()-1
    t=min(ell,logp.bit_length()-1)
    B=1<<t
    assert (1<<B)<=p
    a=[1<<(1<<i) for i in range(t)]
    z=[v*pow(1+v,-1,p)%p for v in a]
    scale=1
    for v in a:
        scale=scale*(1+v)%p
    ans=0
    for high in range(1<<(ell-t)):
        v=mle(table,ell,p,z+list(digits(high,ell-t)))*scale%p
        assert v<1<<B
        ans|=v<<(high*B)
    assert ans==table
    return 1<<(ell-t)

def test_distinct_fibers():
    q,r,ell=5,3,9
    truth=0
    for i in range(1<<ell):
        b=digits(i,ell)
        if sum(pack(b[j+1:j+3]) for j in (0,3,6))%4==0:
            truth|=1<<i
    bank,base,_=compile_table(ell,r,q,truth)
    checks=0
    for scope,mask in bank.rows[base:]:
        for axis in range(r):
            fibers=[]
            for v in range(q):
                f=[]
                for others in product(range(q),repeat=r-1):
                    vals=others[:axis]+(v,)+others[axis:]
                    f.append(bit_test(mask,sum(x*q**j for j,x in enumerate(vals))))
                fibers.append(tuple(f))
            assert len(set(fibers))==q
            checks+=1
    print("all-five-value distinct row fibers",checks)

def main():
    rng=Random(20261223)
    pins=0
    for ell,r,q in [(3,3,2),(6,3,3),(7,3,5),(8,4,9),(6,3,16)]:
        pins+=test_table(ell,r,q,rng.getrandbits(1<<ell))
    pins+=test_table(6,3,24,rng.getrandbits(64),coupled=True)
    test_distinct_fibers()
    count=queries=0
    for ell in range(1,9):
        M=1<<ell
        p=next_prime(M)
        for table in [0,(1<<M)-1,1<<(M-1)]+[rng.getrandbits(M) for _ in range(5)]:
            queries+=field_test(ell,table,p)
            count+=1
    print("all source pins",pins,"field tables",count,"packed field queries",queries)

if __name__=="__main__":
    main()
