from math import gcd
def rank(rows):
 piv={}
 for a in rows:
  while a:
   i=a.bit_length()
   if i not in piv:piv[i]=a;break
   a ^= piv[i]
 return len(piv)
def lookup(a,i,parity):
 if len(a)==1:return a[0],0
 dif=[x^y for x,y in zip(a[::2],a[1::2])]
 bits=[(i&1)*x for x in dif[:-1]]
 bits.append((i&1)*parity^(sum(bits)%2))
 row=[x^y for x,y in zip(a[::2],bits)]
 q=len(bits)-1
 while len(row)>1:
  i>>=1
  row=[x^((i&1)*(x^y)) for x,y in zip(row[::2],row[1::2])]
  q+=len(row)
 return row[0],q
for m in [2,4,8,16,32,64]:
 for t in range(1,m):
  g=gcd(m,t)
  W=[sum(1<<((i+j)%m) for j in range(t)) for i in range(m)]
  assert rank([v^W[0] for v in W]+[(1<<m)-1])==m-g
  for x in ([x for x in range(1<<m) if x.bit_count()%2] if m<=8 else [1<<j for j in range(m)]):
   a=[(w&x).bit_count()%2 for w in W]
   for i in range(m):
    v,q=lookup(a[i%g::g],i//g,1)
    assert v==a[i] and g*q+g-1==m-g-1
 print(m,'all proper window lengths passed')
