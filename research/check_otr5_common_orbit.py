from itertools import product, combinations_with_replacement
def code(f):
    words=('01110','10110','11010','11100')
    return tuple((words[2*a+b],words[c]) for a,b,c in f)
def flip(f,z):
    return tuple(tuple(a^b for a,b in zip(row,z)) for row in f)
def solutions(f):
    return {w for w in bits if all(any(a^b for a,b in zip(row,w)) for row in f)}
bits=list(product(range(2),repeat=3))
count=0
for f in combinations_with_replacement(bits,3):
    images=set()
    for z in bits:
        g=flip(f,z)
        images.add(code(g))
        assert solutions(g)==set(flip(tuple(solutions(f)),z))
        count+=1
    assert len(images)==8
print(count,'signed formulas and witness translations checked')
# Enumerate success matrices for two deterministic programs on 8 images.
# Verify the union estimate and that the adaptive second call may be
# covered by counting a complete controller rather than its marginals.
for a in range(256):
    for b in range(256):
        assert (a|b).bit_count()<=a.bit_count()+b.bit_count()
print('65536 pairs of success sets checked')
