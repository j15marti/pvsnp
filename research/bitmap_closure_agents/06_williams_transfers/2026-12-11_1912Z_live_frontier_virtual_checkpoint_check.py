from itertools import product
from fractions import Fraction as F
import random
r=random.Random(20261211)
# State = head, visited lo/hi, flag, known map. Omitted visited cells unknown.
def init():return (0,0,0,0,{0:0})
def step(s,table,u):
 h,lo,hi,f,a=s
 if h not in a:return None
 w,move,g=table[f,a[h],u]
 a=dict(a);a[h]=w; h+=move
 if h<lo or h>hi:a[h]=0
 return h,min(lo,h),max(hi,h),g,a
def replay(s,tables,choices):
 for tab,u in zip(tables,choices):
  s=step(s,tab,u)
  if s is None:return None
 return s
def matches(s,p):
 return s is not None and s[:4]==p[:4] and all(s[4].get(k)==v for k,v in p[4].items())
def make_tables(n):
 return [{k:(r.randrange(2),r.randrange(-1,2),r.randrange(2)) for k in product(range(2),repeat=3)} for _ in range(n)]
controls=0;honest=0;glue=0;fake=0;unsat=0;local=0
for _ in range(200):
 n=r.randrange(1,8);tabs=make_tables(n)
 for bits in product(range(2),repeat=n):
  states=[init()]
  for tab,u in zip(tabs,bits):states.append(step(states[-1],tab,u))
  live=[{i:v for i,v in s[4].items() if i in {z[0] for z in states[t:n]}} for t,s in enumerate(states)]
  M=sum(1+len(live[t]) for t in range(n))
  for q in range(1,n+2):
   sums=[]
   for offset in range(q):
    ts=[0]+[t for t in range(1,n) if t%q==offset]+[n]
    snaps=[init()]+[(*states[t][:4],live[t]) for t in ts[1:-1]]
    sums.append(sum(1+len(live[t]) for t in ts[1:-1]))
    for j,(a,b) in enumerate(zip(ts,ts[1:])):
     s=replay(snaps[j],tabs[a:b],bits[a:b]); assert s is not None
     if b<n: assert matches(s,snaps[j+1])
     else: assert s[:4]==states[-1][:4]
     assert all(abs(k-snaps[j][0])<=b-a for k in s[4] if k not in snaps[j][4] or s[4][k]!=snaps[j][4][k]); local+=1
    honest+=1
   assert min(sums)*q<=M; controls+=1
for _ in range(1000):
 tabs=make_tables(3);starts=[replay(init(),tabs[:1],(u,)) for u in range(2)]
 expected=any(replay(init(),tabs,b)[3] for b in product(range(2),repeat=3));unsat+=not expected
 for h,lo,hi,f,_ in starts:
  for vs in product((-1,0,1),repeat=hi-lo+1):
   p=(h,lo,hi,f,{i:v for i,v in zip(range(lo,hi+1),vs) if v!=-1})
   left=any(matches(s,p) for s in starts)
   right=any((s:=replay(p,tabs[1:],b)) is not None and s[3] for b in product(range(2),repeat=2))
   if left and right: assert expected;glue+=1
   if not left: fake+=1
c=F(623,500);e=F(623,1000);A=(F(1),c+e-1,1)
def R(t):return c*(c+t[2]*e)*t[1]/(c+e)
def B(x,y):return max(x[0],R(x)*y[0]),1/(1/((c+e)*x[0])+1/(R(x)*y[1])),y[2]+1
X=B(A,A);Y=B(B(X,X),B(X,A));Z=B(Y,Y);t=B(Z,Z)
assert F(989,1000)<R(t)<F(990,1000) and F(893,1000)<c*e*t[0]<F(894,1000)
print(dict(averaging=controls,honest=honest,local_segments=local,glued_accepts=glue,forged_unreachable=fake,nonaccepting_sources=unsat,R=float(R(t)),space_test=float(c*e*t[0])))
