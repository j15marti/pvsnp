from itertools import permutations,product
def mul(a,b):return tuple(a[i] for i in b)
def inv(a):return tuple(a.index(i) for i in range(len(a)))
def vec(p):return sum(1<<(i*len(p)+j) for i,j in enumerate(p))
def add(H,v):
 while v:
  i=v.bit_length()-1
  if i not in H:H[i]=v;return
  v^=H[i]
def pack(*args):
 v=1
 for p in args:v=(v<<(len(p)**2))|vec(p)
 return v
for m in (3,5):
 S=list(permutations(range(m)))
 H={};J={};G=[]
 for p in S:
  n=len(H);add(H,pack(p))
  if len(H)>n:G.append(p)
 for a,b,c in product(G,repeat=3):
  r=mul(c,inv(a));q=mul(b,inv(r));p=mul(a,inv(q))
  assert (mul(p,q),mul(q,r),mul(r,mul(p,q)))==(a,b,c)
  add(J,pack(a,b,c,p,q,r))
 assert len(J)==1+6*(m-1)**2
 print(m,len(G),len(J),len(G)**3)
 if m==3:
  for mask in range(1,1<<4):
   K={}
   def bit(p):return sum(((mask>>(2*i+p[i]))&1) for i in range(2) if p[i]<2)%2
   for b in S:
    add(K,sum(bit(mul(c,inv(b)))<<j for j,c in enumerate(S)))
   assert len(K)>=m-1
  print('all 15 scalar ranks passed')
