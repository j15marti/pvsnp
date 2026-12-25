from itertools import product
from math import comb
# check switched instructions with direct operands
def f(q,u,v,z):
 return 1^u*v if q==0 else ((q&1)*u*v)^(((q>>1)&1)*u*z)^(((q>>2)&1)*v*z)^(((q>>3)&1)*u*v*z)
for a,b in product(range(2),repeat=2):
 assert f(1,a,b,0)==a*b
 assert f(7,1,a,b)==(a|b)
 assert f(7+8*b,1,1,a)==1-a*b
for l in range(1,5):
 m=2**l
 for root in (0,1):
  seen=set()
  for mask in range(1<<(m-1)):
   layer=[root]; i=weight=bits=0
   for depth in range(l):
    nxt=[]
    for p in layer:
     r=(mask>>i)&1;i+=1
     if r!=p*r:break
     nxt.extend([p^r,r])
    else:
     layer=nxt
     weight+=sum(layer)
     row=layer[1::2]
     while len(row)>1:
      row=[a|b for a,b in zip(row[::2],row[1::2])]
      weight+=sum(row)
     bits=bits*2+row[0]
     continue
    break
   else:
    assert sum(layer)==root and layer[bits]==root
    assert weight<=l+l*(l-1)//2
    assert bits not in seen
    seen.add(bits)
  assert len(seen)==(m if root else 1)
 print(m,'paths verified')
for r in range(1,5):
 for h in range(4):
  assert sum(comb(2*h+1,i) for i in range(h+1))==2**(2*h)
print('majority controls passed')
