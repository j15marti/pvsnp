from itertools import permutations
def add(B,v):
 while v:
  i=v.bit_length()-1
  if i not in B:B[i]=v;return
  v ^= B[i]
for l in range(1,4):
 m=1<<l
 A={};B={};count=0
 for p in permutations(range(m)):
  t=[v^(p[i-1] if i else 0) for i,v in enumerate(p)]
  add(A,1+sum(v<<(1+i*l) for i,v in enumerate(t)))
  add(B,1+sum(1<<(1+i*m+v) for i,v in enumerate(p)))
  y=[];g=0
  for v in p[:-1]:
   a=[1]
   for j in range(l):
    bit=(v>>j)&1
    right=[u*bit for u in a[:-1]]
    g+=len(right)
    right.append(bit^(sum(right)%2))
    a=[u^w for u,w in zip(a,right)]+right
   y.append(a)
  y.append([1^(sum(col)%2) for col in zip(*y)])
  assert all(sum(a)==1 and a[v] for a,v in zip(y,p))
  assert g==(m-1)*(m-1-l)
  count+=1
 assert len(B)==1+(m-1)**2 and len(A)==1+(m-1)*l
 print(m,count,len(A),len(B),g)
