"""Small deterministic portfolio search and padding checks, Python 3.10+.
Programs are ordinary callables taking a flattened adjacency tuple and
returning a membership vector. Use externally clocked wrappers for untrusted
programs. An exhausted search returns None, not a separation claim.
"""
from itertools import combinations,product
from random import Random

def edges(n):
    return list(combinations(range(n),2))

def valid(x,y,b):
    return len(y)==3*b and set(y)<={0,1} and sum(y)>=2*b and all(
        a or not(y[i] and y[j]) for a,(i,j) in zip(x,edges(3*b)))

def paired(b,choices):
    assert b>=2 and len(choices)==b
    bad=set()
    witness=[1]*b
    for i,value in enumerate(choices):
        side,row=divmod(value,3)
        witness.extend([side,1-side])
        u=b+2*i
        bad.add((u,u+1))
        for j in range(2):
            if (row+1)>>j&1: bad.add((j,u+side))
    return tuple(int(e not in bad) for e in edges(3*b)),witness

def search(b,programs,budgets):
    assert len(programs)==len(budgets)
    cost=sum(1<<v for v in budgets)
    m=0
    while 6**m<=5**m*cost and m<b: m+=1
    for pattern in product(range(6),repeat=m):
        x,w=paired(b,pattern+(0,)*(b-m))
        if not any(valid(x,f(x),b) for f in programs):
            assert valid(x,w,b)
            return x,w
    return None

def pad(x,l,L,z):
    a=3*l
    end=a+2*(L-l)
    base=dict(zip(edges(a),x))
    spare=iter(z)
    return tuple(base[i,j] if j<a else 1 if j<end else
                 0 if i<end else next(spare) for i,j in edges(3*L))

def find_at_length(l,k,simulate):
    """Exact finite search, exponential in input length. Supply a total
    universal interpreter simulate(program_bits, adjacency, step_limit)
    returning a membership vector, or [] on timeout or invalid code.
    None certifies coverage for this length and this interpreter only.
    """
    n=len(edges(3*l))
    for x in product(range(2),repeat=n):
        for subset in combinations(range(3*l),2*l):
            w=[int(i in subset) for i in range(3*l)]
            if valid(x,w,l): break
        else: continue
        if not any(valid(x,simulate(p,x,n**k),l) for size in range(n.bit_length())
                   for p in product(range(2),repeat=size)):
            return x,w
    return None

def check():
    assert find_at_length(1,2,lambda p,x,limit: [])
    def triangle_machine(p,x,limit):
        for b in product(range(2),repeat=3):
            if valid(x,b,1): return b
        return []
    assert find_at_length(1,2,triangle_machine) is None
    rng=Random(19)
    for b in range(2,5):
        trials=[paired(b,p) for p in product(range(6),repeat=b)]
        assert all(valid(x,w,b) for x,w in trials)
        codes=[(1+sum(v<<(i+1) for i,v in enumerate(x)),w[b::2]) for x,w in trials]
        for _ in range(100):
            masks=[rng.getrandbits(len(trials[0][0])+1) for _ in range(b)]
            count=sum(all((m&x).bit_count()%2==bit for m,bit in zip(masks,y))
                      for x,y in codes)
            assert count<=5**b
    b=4
    programs=[lambda x:[1]*4+[0,1]*4,lambda x:[1]*4+[1,0]*4]
    assert search(b,programs,[0,0])
    # Exhaust masks of size at least the padded threshold.
    for l,L in [(1,2),(1,3),(2,4)]:
        for _ in range(12):
            x=[rng.randrange(2) for _ in edges(3*l)]
            z=[rng.randrange(2) for _ in edges(L-l)]
            y=pad(x,l,L,z)
            base_yes=any(valid(x,w,l) for w in product(range(2),repeat=3*l))
            found=False
            for size in range(2*L,3*L+1):
                for subset in combinations(range(3*L),size):
                    w=[int(i in subset) for i in range(3*L)]
                    if valid(y,w,L):
                        found=True
                        assert valid(x,w[:3*l],l)
            assert found==base_yes
    print("Passed 1548 paired graphs, 300 affine maps, joint failure and 36 padding cases")

if __name__=="__main__": check()
