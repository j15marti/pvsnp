"""Test all ordered two-clause formulas on two variables against the complete padding."""
from itertools import product,combinations
from random import Random
from check_list_clique import slopes,reserve,joint_failure
def solve(ad,k,mask):
    if not k: return []
    while mask.bit_count()>=k:
        # A proper coloring yields an upper bound on achievable clique size.
        live=mask
        for _ in range(k-1):
            pool=live
            while pool:
                bit=pool&-pool
                live^=bit
                pool=(pool^bit)&~ad[bit.bit_length()-1]
            if live==0:return None
        v=(mask&-mask).bit_length()-1
        mask^=1<<v
        found=solve(ad,k-1,mask&ad[v])
        if found is not None: return [v]+found
    return None

def instance(phi,b,r,x):
    literals=sum(phi,())
    c=len(phi)
    K=2*c+b+r
    ad=[0]*(6*K)
    def join(i,j):
        ad[i]|=1<<j
        ad[j]|=1<<i
    for i,j in combinations(range(4*c),2):
        if j>=3*c or (i//3!=j//3 and literals[i]!=-literals[j]):join(i,j)
    for i in range(4*c):
        for j in range(4*c,2*K):join(i,j)
    for i,j in combinations(range(2*b+r),2):
        if j<r or (i>=r and (i-r)//2!=(j-r)//2) or (i<r<=j and not x>>(r*(j-r)+i)&1):join(i+4*c,j+4*c)
    for i in range(2*K):
        a=2*K+2*i
        for j in range(2*K):
            join(a,j)
            if i>=2:join(a+1,j)
    for i,j in combinations(range(2*K,6*K),2):
        p,q=(i-2*K)//2,(j-2*K)//2
        if i%2==j%2:
            if (i%2==0 or (p,q)!=(0,1)):join(i,j)
        else:
            a,b0=(p,q) if i%2==0 else (q,p)
            if (b0-a)%(2*K) not in (0,1):join(i,j)
    return ad,3*K
rng=Random(1341)
sums=[0,0]
for x0,y in product(product((-1,1,-2,2),repeat=3),repeat=2):
    phi=[x0,y]
    b,r=4,2
    out=[[rng.getrandbits(17) for _ in range(4)] for _ in range(2)]
    _,free=reserve([],b,r)
    x=joint_failure([],out,b,r,0,0,free)
    ad,k=instance(phi,b,r,x)
    answer=solve(ad,k,(1<<len(ad))-1)
    sat=any(all(any(bits[abs(l)-1]==int(l>0) for l in clause) for clause in phi) for bits in product((0,1),repeat=2))
    assert (answer is not None)==sat
    if answer:
        assert all(i%2==0 for i in answer if i>=2*(k//3))
        assert all(any((((1|(x<<1))&row).bit_count()%2)!=int(10+2*j in answer) for j,row in enumerate(v)) for v in out)
    sums[int(sat)]+=1
print('UNSAT and SAT cases',sums)
