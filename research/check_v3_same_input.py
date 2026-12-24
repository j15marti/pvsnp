"""Run beside check_otr_v3_cube.py. No external packages."""
from itertools import product
from check_otr_v3_cube import compile_cube, failed, frame, rails

def build(bits):
    # Wires a,b,c,ab,bc,ac,abc,accept,t,s
    p,r,C=compile_cube(3,[('and',0,1),('and',1,2),('and',0,2),
                           ('and',3,2),('and',0,0)])
    d=p+r
    for j,bit in list(enumerate(bits))+[(7,1)]:
        i=2*(2*d+j)+1
        mode=2*(p+j%r)+1
        root=2*p+1
        C[-p+j]=('1000'+str(bit),(i,mode,mode,root,root,mode,mode))
    return p,r,C

def rank(cols):
    piv={}
    for a in cols:
        while a:
            j=a.bit_length()
            if j not in piv:
                piv[j]=a
                break
            a^=piv[j]
    return len(piv)

if __name__=='__main__':
    rows=[]
    frames=[]
    for a,b,c in product(range(2),repeat=3):
        p,r,C=build((a,b,c))
        d=p+r
        frames.append(int(frame(d,C),2))
        assert list(failed(rails([0]*(3*d)),C))==['01111']
        targets=(a*b,b*c,a*c,a*b*c)
        rows.append((1,a,b,c)+targets)
        for guess in product(range(2),repeat=4):
            x=(a,b,c)+guess+(1,0,0)+(1,)*r
            ok=not any(failed(rails(x*3),C))
            assert ok==(guess==targets)
        assert sum(targets[-1]==coin for coin in [0,1])==1
    for i,v in enumerate(frames):
        diff=0
        for j in (1,2,4):
            if i&j: diff^=frames[0]^frames[j]
        assert v==frames[0]^diff
    cols=[sum(x<<i for i,x in enumerate(c)) for c in zip(*rows)]
    assert rank(cols[:4])==4 and rank(cols[:7])==7 and rank(cols)==8
    assert rank(cols+[cols[-1]])==8
    print("8 frames, 128 proposed masks, ranks 4/7/8/8 passed")
