"""Tiny exhaustive check of translation signatures and recovery over the full domain."""
from collections import Counter
def recover(n,f):
    def sig(x):
        return tuple(f[x^s]^f[x] for s in range(1<<n))
    reps={sig(0):0}
    basis=[]
    for i in range(n):
        x=1<<i
        if sig(x) in reps:continue
        basis.append(x)
        new={sig(y^x):y^x for y in reps.values()}
        assert not (new.keys()&reps.keys())
        reps.update(new)
    p=[(1<<i)^reps[sig(1<<i)] for i in range(n)]
    assert all(f[x]==(f[reps[sig(x)]]^(sum(f[v]^f[0] for i,v in enumerate(p) if x>>i&1)%2)) for x in range(1<<n))
    return len(basis)
for n in (1,2,3,4):
    print(n,Counter(recover(n,[(mask>>i)&1 for i in range(1<<n)]) for mask in range(1<<(1<<n))))
