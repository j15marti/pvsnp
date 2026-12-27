"""Local opcode and affine-coverage sanity checks, Python 3."""
from itertools import product
from fractions import Fraction
def op(word,u,v):
    return int(word[2*u+v])
for x,y,u,v in product(range(2),repeat=4):
    a=op(('01100','10010')[x],u,v)
    t=op(('00000','00110')[y],a,0)
    assert a==x^u^v and t==y*(x^u^v)
# Every linear system of one or two independent equations in two products,
# with arbitrary affine predictions. Each product occurs on separate bits.
def rankcheck(masks):
    vals=[]
    for z in range(16):
        v=(z&1)*((z>>1)&1)+2*((z>>2)&1)*((z>>3)&1)
        vals.append([((v&a).bit_count()&1) for a in masks])
    best=0
    for coeff in product(range(32),repeat=len(masks)):
        hits=sum(all(((c&(16+z)).bit_count()&1)==v
                     for c,v in zip(coeff,row)) for z,row in enumerate(vals))
        best=max(best,hits)
    assert best<=16*Fraction(3,4)**len(masks)
    return best
print([rankcheck(m) for m in [(1,),(2,),(3,),(1,2),(1,3),(2,3)]])
print('16 opcode cases passed')
