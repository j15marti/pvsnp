from itertools import product
# All affine forms on four bits and all single-AND outputs modulo affine forms
points=[(x,y) for x in (0,1,2) for y in range(4)]
def table(f):
    return sum(f(x,y)<<i for i,(x,y) in enumerate(points))
aff={table(lambda x,y: ((a&x).bit_count()+(b&y).bit_count()+c)%2)
     for a,b,c in product(range(4),range(4),range(2))}
one={a^(b&c) for a,b,c in product(aff,repeat=3)}
target=table(lambda x,y:(x&y).bit_count()%2)
for j in (1,2):
    mask=table(lambda x,y:int(x in (0,j)))
    assert all((v^target)&mask for v in aff)
    assert any(not ((v^target)&mask) for v in one)
assert target not in one
assert min((v^target).bit_count() for v in one)==2
assert target==table(lambda x,y: (x&y&1)^((x&y)>>1))
print(len(points),len(aff),len(one),'minimum errors 2')
