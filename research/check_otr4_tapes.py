from itertools import combinations
def sign(x): return (-1)**(x.bit_count()%2)
for m,L,k in [(1,2,1),(2,3,1),(2,4,2),(3,4,1)]:
 R=2*L+2*m-1
 outputs=[]
 for t in range(1<<R):
  x=t%2**L
  y=t>>L
  z=t>>(2*L+m-1)
  outputs.append(z^sum(((x&(y>>j)).bit_count()%2)<<j for j in range(m)))
 rows=[]
 for b in range(1<<m):
  w=[sign(b&v) for v in outputs]
  s=1
  while s<len(w):
   for i in range(0,len(w),2*s):
    for j in range(i,i+s):w[j],w[j+s]=w[j]+w[j+s],w[j]-w[j+s]
   s*=2
  if b:assert max(map(abs,w))==1<<(R-L)
  rows.append(w)
 counts=[[sum(sign(b&v)*rows[b][a] for b in range(1<<m))//2**m for a in range(1<<R)] for v in range(1<<m)]
 minimum=1<<R
 for c in counts:
  for a in range(1,1<<R):
   if k==1:minimum=min(minimum,(c[0]-abs(c[a]))//2)
   else:
    for b in range(a+1,1<<R):
     if b<a^b:
      for u in [-1,1]:minimum=min(minimum,(c[0]+u*c[a]-abs(c[b]+u*c[a^b]))//4)
 assert minimum>0
 print(m,L,k,minimum,1<<(R-k))
