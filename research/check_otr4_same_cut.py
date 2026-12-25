from itertools import product
def rank(A):
 b={}
 for x in A:
  while x:
   j=x.bit_length()
   if j not in b:b[j]=x;break
   x^=b[j]
 return len(b)
for n in (8,12,16):
 m=n//2
 mask=(1<<n)-1
 for t in range(1,1<<(n+m-1)):
  T=[(t>>i)&mask for i in range(m)]
  if all(min(z.bit_count(),n-z.bit_count())>n//4 for z in T+[a^b for i,a in enumerate(T) for b in T[:i]]):break
 else:raise ValueError
 from itertools import combinations
 count=0
 for p in combinations(range(n),n//4):
  for i,j in combinations(range(m),2):
   assert rank([1<<r for r in p]+[mask,T[i],T[j]])==len(p)+3
   count+=1
 print(n,t,count)
