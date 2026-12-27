"""Exhaustive small controls for overlapping subset products."""
from itertools import product
from math import comb
def check():
    n,b,k=2,2,2
    rows=[]
    for x,y,z in product(range(4),range(4),range(8)):
        out=sum((((a & (z>>j)).bit_count()&1)<<(2*i+j))
                for i,a in enumerate((x,y,x&y)) for j in range(k))
        rows.append((x|(y<<2)|(z<<4),out))
    for mask in range(1,64):
        t=2 if mask>>4 else 1
        vals=[1-2*((out&mask).bit_count()%2) for _,out in rows]
        for i in range(7):
            for j in range(128):
                if not j&(1<<i):
                    l=j|(1<<i)
                    vals[j],vals[l]=vals[j]+vals[l],vals[j]-vals[l]
        assert (max(map(abs,vals))/128)**(2**t) <= (1-2**(-t))**n
    print('63 masks, 128 linear characters each passed')
    for n in [256,1024,4096,65536]:
        b=n.bit_length()-1
        d=b//4
        m=n*sum(comb(b,i) for i in range(1,d+1))
        print(n,b,d,n*b+2*n-1,m,m-7)
if __name__=='__main__': check()
