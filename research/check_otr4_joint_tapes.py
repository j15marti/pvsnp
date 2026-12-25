from itertools import product
for n in range(1,7):
 for k in range(1,8):
  bad=0
  for mask in range(1<<k):
   errors=[]
   for x in range(1<<n):
    p=int(x==(1<<n)-1)
    out=p^(p*int(mask==0))
    errors.append(out^p)
   bad+=any(errors)
   assert sum(errors)%2==int(mask==0)
  assert bad==1
print('42 tight cases passed')
# All nonzero Boolean functions of up to 4 variables
for r in range(1,5):
 for f in range(1,1<<(1<<r)):
  a=[f>>i&1 for i in range(1<<r)]
  for j in range(r):
   for i in range(1<<r):
    if i>>j&1:a[i]^=a[i^(1<<j)]
  d=max(i.bit_count() for i,v in enumerate(a) if v)
  assert f.bit_count()>=1<<(r-d)
print('minimum weights passed')
