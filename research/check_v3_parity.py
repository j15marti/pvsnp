"""Run beside check_otr_v3_cube.py."""
from itertools import product
from check_otr_v3_cube import compile_cube,frame,rails,failed

def shifted(z):
    # Base circuit accepts only 11. Insert two switching records.
    p,r,C=compile_cube(2,[('not',0,0),('not',1,1),('and',2,3)])
    d=p+r
    for i,bit in enumerate(z):
        j=2+i
        mode=2*(p+j%r)+1
        off=mode+bit
        C[-p+j]=('11100' if bit else '10011',
                  (2*(2*d+j)+1,off,off,2*i+1,2*i+1,mode,mode))
    return p,r,C

frames=[]
for z in product(range(2),repeat=2):
    p,r,C=shifted(z)
    d=p+r
    frames.append(int(frame(d,C),2))
    assert list(failed(rails([0]*(3*d)),C))==['01111']
    hits=[x for x in product(range(2),repeat=d) if not any(failed(rails(x*3),C))]
    assert len(hits)==1 and hits[0][:2]==tuple(1-b for b in z)
assert frames[0]^frames[1]^frames[2]^frames[3]==0
print('four affine frames and all full-consistency candidates passed')

for u in range(1,7):
    w=(1<<u)//3
    for q in range(u+1):
        total=0
        for z in range(1<<u):
            x=z^w
            total+=abs(sum((-1)**((a&x&~((1<<q)-1)).bit_count()) for a in range(1<<u)))
        assert total==1<<(u+q)
print('all 27 tight bias cases passed')
