from itertools import product
def step(x,F):
 return tuple(b^f[sum(a<<i for i,a in enumerate(x[:j]))] for j,(b,f) in enumerate(zip(x,F)))
for d in range(2,5):
 M=1<<(d-1)
 F=[[1]+[0]*((1<<j)-1) for j in range(d-1)]
 u=(0,)*(d-1);orbit=[]
 for _ in range(M):
  orbit.append(u);u=step(u,F)
 assert len(set(orbit))==M and u==orbit[0]
 for t in range(1,min(M,4)+1):
  for rule in range(1<<(t-1)):
   codes=set()
   for f in product(range(2),repeat=M):
    err=[]
    for i in range(M-t+1):
     v=0;guess=i%2
     for j in range(t-1):
      v^=f[i+j];guess^=v*((rule>>j)&1)
     err.append(guess^v^f[i+t-1])
    codes.add(f[:t-1]+tuple(err))
   assert len(codes)==2**M
 print('history codes',d,'passed')
