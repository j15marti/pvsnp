from itertools import product
from functools import lru_cache
# Exact 3DM reduction, including linearization and row completion.
def build(clauses,n):
    occ=[[] for _ in range(n)]
    for j,C in enumerate(clauses):
        for a in C: occ[abs(a)-1].append((j,a>0))
    for i,U in enumerate(occ):
        if not U: U.append((-1,True))
    k=sum(map(len,occ)); E=[]; marks=[]; t=0
    for U in occ:
        marks.append(len(E)+1)
        for h,(j,pos) in enumerate(U):
            i=t+h
            for b in (0,1):
                E.append((i,t+(h+b)%len(U),2*i+b))
            if j>=0: E.append((k+j,k+j,2*i+1-int(pos)))
        t+=len(U)
    for i in range(k+len(clauses),2*k):
        E.extend((i,i,z) for z in range(2*k))
    F=[]; N=2*k+3*len(E)
    for l,(a,b,c) in enumerate(E):
        u=2*k+3*l; v=u+1; w=u+2
        F.extend([(u,u,u),(a,v,v),(v,b,w),(w,w,c),(u,v,w),(v,w,u),(w,u,v)])
    for i in range(3):
        assert len({(e[i],e[(i+1)%3]) for e in F})==len(F)
    for i in range(N):
        row={b:c for a,b,c in F if a==i}
        row.update(zip(sorted(set(range(N))-set(row)),sorted(set(range(N))-set(row.values()))))
        assert len(set(row.values()))==N
    return E,marks,F

def universe(E):
    U=frozenset((j,v) for e in E for j,v in enumerate(e))
    return U

def match(E,U):
    R={p:[] for p in U}
    for e in E:
        f=frozenset(enumerate(e))
        for p in f: R[p].append(f)
    @lru_cache(None)
    def rec(S):
        if not S:return True
        opts=min(([f for f in R[p] if f<=S] for p in S),key=len)
        return any(rec(S-f) for f in opts)
    return rec(U)

for C in [[(1,2),(-1,-2)],[(1,2)],[(1,-2),(-1,2),(-1,-2)],[(1,2),(1,-2)]]:
    E,m,F=build(C,2)
    for bits in product((0,1),repeat=2):
        removed={m[i] for i,b in enumerate(bits) if b}
        want=any(all(not a[i] or not bits[i] for i in range(2)) and
                 all(any(a[abs(x)-1]==(x>0) for x in c) for c in C)
                 for a in product((0,1),repeat=2))
        for X,d in [(E,1),(F,7)]:
            assert match([x for j,x in enumerate(X) if j not in {d*i for i in removed}],universe(X))==want
print("16 deletion masks across four formulas, both matching representations passed")
