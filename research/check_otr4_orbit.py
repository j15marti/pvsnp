from itertools import product
from random import Random
from math import log2,isqrt
def span(rows):
 S={0}
 for r in rows:S |= {r^x for x in S}
 return S
def outer(u,v,n):
 return sum(v<<(i*n) for i in range(n) if u>>i&1)
def mat(x,v,n):
 return sum(((x>>i*n & v).bit_count()%2)<<i for i in range(n))
rng=Random(42)
n=3
for _ in range(200):
 H=span(rng.sample(range(512),rng.randrange(7)))
 S=span(rng.sample(range(8),rng.randrange(3)))
 K={x^y for x in H for y in span(outer(1<<i,v,n) for i in range(n) for v in S)}
 D=[x for x in range(512) if all((x&y).bit_count()%2==0 for y in K)]
 c=[]
 for v in range(8):
  mult=sum(outer(u,v,n) in K for u in range(8))
  assert len({mat(x,v,n) for x in D})*mult==8
  c.append(int(log2(mult)))
 for d in range(1,4):
  assert len(span(v for v in range(8) if c[v]>=d))<=len(S)*2**(int(log2(len(H)))//d)
print('200 quotient and conditional image tests passed')
for n in (1024,4096,65536,1048576):
 h=32*(n-1).bit_length(); L=isqrt(n); d=n-h+1; Q=d*(n-L-h+1)
 assert (n*n)*(log2(2*n*n)-h/2)+3*n*n+2*n <0
 print(n,h,L,Q,Q/n**2)
