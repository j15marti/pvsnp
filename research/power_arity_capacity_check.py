from itertools import product, combinations
from math import comb
from fractions import Fraction
from random import Random
from hashlib import sha256
import json

def nand_square(values):
    r = len(values)
    return (1 + sum(values))**2 <= (r-1)**2

def sign(b):
    return 1 if b else -1

def power_sign(x):
    return (-1)**x if x >= 0 else Fraction(1, (-1)**(-x))

def literal(bits, i):
    return bits[abs(i)-1] == (i > 0)

def eval_row(bits, row):
    return nand_square([sign(literal(bits, i)) for i in row])

def clause(*lits):
    return tuple(sorted(-i for i in lits))

def and_rows(out, a, b):
    return [clause(-out,a), clause(-out,b), clause(out,-a,-b)]

def compile_template(n, d, r):
    assert d >= 1 and r >= 3 and r*d <= n
    keys={(i,):-i for i in range(1,n+1)}
    gates=[]
    base=[]
    for size in range(2,d+1):
        for u in combinations(range(1,n+1),size):
            i=n+len(gates)+1
            a,b=keys[u[:-1]],-u[-1]
            keys[u]=i
            gates.append((i,a,b))
            base.extend(and_rows(i,a,b))
    choices=list(combinations(range(1,n+1),r*d))
    rows=[tuple(sorted(keys[u[j:j+d]] for j in range(0,r*d,d))) for u in choices]
    return gates,base,choices,rows

def extend(x,gates):
    v=list(x)
    for i,a,b in gates:
        assert i==len(v)+1
        v.append(literal(v,a) and literal(v,b))
    return v

def check_mono(n,d,r,masks):
    gates,base,choices,rows=compile_template(n,d,r)
    data=[]
    for x in product((False,True),repeat=n):
        v=extend(x,gates)
        assert all(eval_row(v,row) for row in base)
        failures=[not any(x[i-1] for i in u) for u in choices]
        assert [not eval_row(v,row) for row in rows]==failures
        data.append(sum(1<<j for j,z in enumerate(failures) if z))
    tests=0
    for mask in masks:
        obs=[not (mask&bad) for bad in data]
        assert any(obs)
        assert any(not val for val in obs)==bool(mask)
        for j,u in enumerate(choices):
            # Exactly these k variables are false; reads just the one source bit.
            index=0
            for i in range(1,n+1):
                index=2*index+(i not in u)
            assert obs[index]==(not (mask>>j&1))
            tests+=1
    payload=json.dumps([n,d,r,gates,choices,rows],separators=(',',':')).encode()
    print("monotone",n,d,r,"variables",n+len(gates),"optional rows",len(rows),
          "pin tests",tests,"template_sha256",sha256(payload).hexdigest())

def check_truth_table(n,r,tables):
    blocks=[tuple(range(j*n//r+1,(j+1)*n//r+1)) for j in range(r)]
    gates=[]
    base=[]
    key={}
    for block in blocks:
        for i in range(1,len(block)+1):
            for w in product((False,True),repeat=i):
                lit=block[i-1] if w[-1] else -block[i-1]
                if i==1:
                    key[(block,w)]=lit
                else:
                    out=n+len(gates)+1
                    a=key[(block,w[:-1])]
                    key[(block,w)]=out
                    gates.append((out,a,lit))
                    base.extend(and_rows(out,a,lit))
    X=list(product((False,True),repeat=n))
    rows=[]
    for x in X:
        rows.append(tuple(key[(block,tuple(x[i-1] for i in block))] for block in blocks))
    data=[]
    for x in X:
        v=extend(x,gates)
        assert all(eval_row(v,row) for row in base)
        fail=[not eval_row(v,row) for row in rows]
        assert sum(fail)==1 and fail[X.index(x)]
        data.append(sum(1<<i for i,f in enumerate(fail) if f))
    tests=0
    for tab in tables:
        # tab encodes the set of FALSE assignments.
        for i,bad in enumerate(data):
            assert (not (tab&bad))== (not (tab>>i&1))
            tests+=1
    print("truth tables",n,r,"variables",n+len(gates),"checks",tests)

def main():
    tests=0
    for r in range(1,7):
        for a in product((-1,1),repeat=r):
            assert nand_square(a)==(not all(x==1 for x in a))
            tests+=1
    for a in product(range(-5,6),repeat=3):
        assert nand_square([power_sign(x) for x in a])==any(x%2 for x in a)
        tests+=1
    for a,b,y in product((False,True),repeat=3):
        assert all(eval_row([a,b,y],row) for row in and_rows(3,1,2))==(y==(a and b))
        tests+=1
    print("local arithmetic and unique-gate checks",tests)
    check_mono(7,2,3,range(1<<comb(7,6)))
    rng=Random(20261222)
    for n,d,r in [(8,2,3),(10,3,3),(8,2,4)]:
        m=comb(n,d*r)
        check_mono(n,d,r,[0,(1<<m)-1]+[rng.getrandbits(m) for _ in range(20)])
    check_truth_table(3,3,range(256))
    check_truth_table(5,3,[rng.getrandbits(32) for _ in range(32)])

if __name__=="__main__":
    main()
