"""All distinct nonzero column families on four rows."""
from functools import lru_cache
for family in range(1 << 15):
    cols = [i for i in range(1, 16) if family >> (i-1) & 1]
    span = {0}
    for c in cols:
        span |= {x ^ c for x in span}
    rank = len(span).bit_length()-1
    @lru_cache(None)
    def costs(u):
        out = {0: 0}
        for c in cols:
            v = u | c
            if v == u:
                continue
            flip = (v.bit_count()-u.bit_count()) % 2
            for k, length in costs(v).items():
                out[k+flip] = min(out.get(k+flip, 99), 1+length)
        return out
    a = max(costs(0))
    union = 0
    for c in cols:
        union |= c
    assert a % 2 == union.bit_count()%2
    for k in range(1, a+1):
        assert costs(0)[k] <= min(rank, (5**k).bit_length()-1)
print('32768 families passed')
