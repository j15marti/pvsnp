"""Exact finite macrostate and selected relay audit; no native timing claims."""
import random
from functools import reduce
from operator import xor
rng=random.Random(1800)
def parity(seq): return reduce(xor,seq,0)
def prefix(h,rows,t):
    if t<=len(h): return parity(h[:t])
    w=len(rows[0]); k,r=divmod(t-len(h),2*w)
    if not r: return parity(h)
    row=rows[k]
    return parity(h)^((parity(row) if r>=w else 0))^parity(row[:r%w])
def actual(h,rows): return h+sum((r+r for r in rows),[])
num=0; traces=0; windows=0; relay=0
for w in range(1,5):
  for k in range(1,4):
    for _ in range(50):
      h=[rng.randrange(2) for _ in range(rng.randrange(0,7))]; rows=[[rng.randrange(2) for _ in range(w)] for j in range(k)]; f=actual(h,rows)
      for a in range(len(f)+1):
        for b in range(a,len(f)+1):
          assert prefix(h,rows,b)^prefix(h,rows,a)==parity(f[a:b]);num+=1
      n=len(f); U=1<<(n-1).bit_length(); f=f+[0]*(U-n)
      def rp(a,b): return prefix(h,rows,min(n,a))^prefix(h,rows,min(n,b))
      for m in (1<<j for j in range(U.bit_length())):
        b=U//m; state=[None]*m; acc=0; history=[]; written=[]; reads=[]
        for i in range(U+17*m+1):
          if i<U:
            j,r=divmod(i,b); pred=[rp(t*b,(t+1)*b) if t<j else None for t in range(m)]; pa=rp(j*b,i)
          elif i<U+16*m:
            q,r=divmod(i-U,m); pred=[rp(t*b,(t+1)*b) for t in range(m)]; pa=(q%2)*rp(0,U)^rp(0,r*b)
          else:
            c=i-U-16*m; pred=[None if t<c else rp(t*b,(t+1)*b) for t in range(m)]; pa=0
          assert pred==state and pa==acc;traces+=1;history.append(tuple(state))
          if i==U+17*m: break
          wr=set(); rd=set()
          if i<U:
            acc^=f[i]
            if (i+1)%b==0: state[i//b]=acc;acc=0;wr.add(i//b)
          elif i<U+16*m:
            j=(i-U)%m;acc^=state[j];rd.add(j)
          else:
            j=i-U-16*m;state[j]=None;wr.add(j)
          written.append(wr);reads.append(rd)
        H=len(history)-1
        for L in {1, max(1,m-1),m,m+1, max(1,H//3)}:
          for r in range(min(L,4)):
            cuts=sorted({0,H}|set(range(r,H,L)))
            for a,c in zip(cuts,cuts[1:]):
              ws=set()
              for t in range(a,c):
                for j in reads[t]-ws: assert history[a][j] is not None
                ws|=written[t]
              for j in range(m):
                if j not in ws: assert history[a][j]==history[c][j];relay+=1
              windows+=1
print(dict(range_checks=num,macrostate_checks=traces,replay_windows=windows,unchanged_relays=relay))
