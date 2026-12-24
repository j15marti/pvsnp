from itertools import product
from math import comb
def check(x,a,b):
    # pin 1, data, then real addressed ANDs; pins for selectors can be last
    vals=[1]+list(x)
    xlen=len(vals)
    records=[]
    acc=0
    for i,(u,v) in enumerate(zip(x,a)):
        base=0 if i%b==0 else len(vals)-1
        records.append((len(vals),0,base,i+1,base,i))
        vals.append(vals[base]*(u if v else 1))
    last=0
    for j in range(0,len(x),b):
        t=xlen+min(j+b,len(x))-1
        records.append((len(vals),last,t,last,t,0))
        vals.append(vals[last]*vals[t])
        last=len(vals)-1
    vals.extend(a)
    start=len(vals)-len(a)
    w=vals+[1-v for v in vals]
    assert sum(w)==len(vals)
    for i,A,B,C,D,k in records:
        assert w[i]==w[C if w[start+k] else A]*w[D if w[start+k] else B]
    assert w[last]==int(all(u or not v for u,v in zip(x,a)))
for d in range(2,8):
    for x in product(range(2),repeat=d):
        for a in product(range(2),repeat=d):
            check(x,a,d.bit_length()-1)
for d in [64,256,1024,4096]:
    m=d+d*d
    z=1
    j=0
    while z<1<<d:
        j+=1
        z+=comb(m,j)
    print(d,j-1,(d+d.bit_length()-2)//(d.bit_length()-1)-1)
