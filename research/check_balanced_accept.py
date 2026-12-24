"""All balanced splits on six vertices and all pairs of isolated four-cliques."""
from itertools import combinations
edges=list(combinations(range(6),2))
full=(1<<15)-1
def mask(s):
    return sum(1<<i for i,(a,b) in enumerate(edges) if a in s and b in s)
tests=[mask(s) for s in combinations(range(6),4)]
def yes(x):
    return any(x&t==t for t in tests)
for x in range(full+1):
    active={a for i,e in enumerate(edges) if x>>i&1 for a in e}
    accept=len(active)==4 and mask(active)==x
    assert accept==(x in tests)
    assert not accept or yes(x)
count=0
for red in range(full+1):
    if not 5<=red.bit_count()<=10:
        continue
    blue=full^red
    for x,y in combinations(tests,2):
        a=(x&red)|(y&blue)
        b=(y&red)|(x&blue)
        assert (yes(a) and yes(b))==((x&red)==(y&red) or (x&blue)==(y&blue))
        count+=1
print(count,'pair/split checks and 32768 graph checks passed')
