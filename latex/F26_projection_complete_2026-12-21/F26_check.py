"""Exhaustive side two and padding check. Run with python3, assertions on."""
from itertools import product, permutations
def perfect(E,n):
    for p in permutations(range(n)):
        for q in permutations(range(n)):
            if all((i,p[i],q[i]) in E for i in range(n)):
                return True
    return False
def full(E,n):
    return all(len({(e[i],e[j]) for e in E})==n*n for i,j in ((0,1),(0,2),(1,2)))
def check():
    V=list(product(range(2),repeat=3))
    W=[0,0,2,-1,-1]
    shell={e for e in product(range(5),repeat=3) if max(e)>=2 and sum(W[i] for i in e)>=0}
    no=[]
    count=0
    for x in range(256):
        E={e for i,e in enumerate(V) if (x>>i)&1}
        f=perfect(E,2)
        assert full(E|shell,5) and perfect(E|shell,5)==f
        if full(E,2):
            count+=1
            if not f: no.append(x)
            assert f==(not all(((x>>i)^(x>>(7-i)))&1 for i in range(4)))
    assert (count,no)==(35,[105,150])
    print('256 embeddings verified, 35 promised inputs, NO masks',no)
if __name__=='__main__':
    check()
