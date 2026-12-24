from itertools import combinations
from random import Random
for b in (8,10,12):
 for seed in range(10):
  R=Random(seed)
  C=set(range(2*b+1));B=list(range(len(C),len(C)+b));A=set(range(3*b+1,5*b+2));H={i:set() for i in range(5*b+2)}
  def edge(i,j):
   H[i].add(j);H[j].add(i)
  for i,j in combinations(sorted(C),2):
   if j>=b or R.random()<seed/9:edge(i,j)
  L=[[i] for i in B]+[[v,B[(i+1)%b]] for i,v in enumerate(B)]
  for T,S in [(A,L+[B[0:3:2]]),(C,L+[B[:3]])]:
   for x,Y in zip(sorted(T),S):
    for y in Y:edge(x,y)
  match={}
  def aug(i,seen):
   for j in H[i]:
    if j in seen:continue
    seen.add(j)
    if j not in match or aug(match[j],seen):
     match[j]=i;return True
   return False
  assert len(H)-sum(aug(i,set()) for i in H)==b+1
  for i,j in combinations(H,2):
   M={i,j}
   while len(M)<len(H):
    Z={v for v in H if v not in M and 0<len(H[v]&M)<len(M)}
    assert Z
    M.update(Z)
 print(b,'passed')
