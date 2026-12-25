from fractions import Fraction as F
def rank(rows):
 d={}
 for r in rows:
  while r:
   j=r.bit_length()
   if j not in d:d[j]=r;break
   r^=d[j]
 return len(d)
for n in range(2,9):
 b=n
 for a in range(1,1<<b):
  assert rank([a<<i for i in range(n)])==n
  if n<=4:
   signed=0
   for x in range(1<<n):
    for y in range(1<<(n+b-1)):
     z=sum((((y>>j)&x).bit_count()%2)<<j for j in range(b))
     signed+=(-1)**((a&z).bit_count()%2)
   assert signed==1<<(n+b-1)
 for q in range(2*n-1):
  bound=min(F(1,2**l)+(1-F(1,2**l))*F(2)**(max(0,q-b+l)-n) for l in range(1,b+1))
  assert bound<=F(3,4)
 print(n,'ok')
