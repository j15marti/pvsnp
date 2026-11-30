"""Optimize the checkpoint exponent rules, not the complexity of QSAT itself."""
import math,csv
from pathlib import Path
from scipy.optimize import linprog
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parent
# Variables a (outer interval), b (inner branching), z (alternating time).
def optimize(k,t,s,m):
    if k==2:
        # b unused; z >= mu-a, a
        A=[[-1,0,-1],[1,0,-1]]; rhs=[-m,0]
        bounds=[(0,t),(0,0),(0,None)]
    else:
        A=[[-1,0,-1],[0,1,-1],[1,-(k-2),-1],[0,0,-1],[ -1,k-2,0]]
        rhs=[-m,-s,0,-s,0]
        bounds=[(0,t),(0,None),(0,None)]
    out=linprog([0,0,1],A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
    assert out.success,out.message
    return out.x
p=6.75; delta=.25; v=.51
rows=[]
for k in range(2,31):
    t=p+(k-1)*delta;s=v/k;m=t+s
    a,b,z=optimize(k,t,s,m)
    expected=max(s,(m+(k-2)*s)/k) if k>2 else m/2
    assert abs(z-expected)<1e-8,(k,z,expected)
    rows.append((k,t,s,m,a,b,z,1-z))
with open(ROOT/'optimized.csv','w') as f:
    w=csv.writer(f);w.writerow(['k','tau','sigma','mu','outer_a','inner_b','alt_z','diagonal_margin']);w.writerows(rows)
# test broad parameter grid within unit-growth envelope
count=0
for k in range(2,21):
 for t in (1,1.5,3,8,15):
  for s in (0,.05,.25,.5,1):
   if s>t: continue
   for f in (0,.25,.5,.75,1):
    m=max(t,2*s)+f*(t+s-max(t,2*s))
    z=optimize(k,t,s,m)[2]
    ex=m/2 if k==2 else max(s,(m+(k-2)*s)/k)
    assert abs(z-ex)<1e-7,(k,t,s,m,z,ex)
    count+=1
print('LP grid checks:',count,'; first crossing:',next(r for r in rows if r[-1]>0))
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':160,'axes.grid':True,'grid.alpha':.18,'font.family':'DejaVu Sans'})
def save(name):
 plt.tight_layout();plt.savefig(ROOT/name,bbox_inches='tight');plt.close()
k=np.arange(2,21);s=v/k;t=p+(k-1)*delta
plt.figure(figsize=(7,3.7));plt.plot(k,k-(k-1)*s,label='Published time threshold',lw=2);plt.plot(k,k-(k-2)*s,label='Scoped CM threshold',ls='--',lw=2);plt.plot(k,t,label='Hypothetical time upper',lw=2);plt.plot(k,t+s,label='Hypothetical CM upper',ls=':',lw=2);plt.plot(k,np.ones_like(k),label='Static probe floor (exponent)',ls='-.');plt.plot(k,s,label='Assumed RAM cap',ls='--');plt.axvline(10,color='gray',ls=':',alpha=.8);plt.xlabel('Quantifier blocks $k$');plt.ylabel('Exponent relative to input length');plt.legend(ncol=2,fontsize=8);save('hierarchy.pdf')
plt.figure(figsize=(7,3.6));plt.plot(k,(t+(k-1)*s)/k,label='Full residency: classical and hybrid',lw=2);plt.plot(k,(t+(k-2)*s)/k,label='Hybrid: average space exponent 0',lw=2);plt.axhline(1,color='black',ls='--',label='Diagonalization boundary');plt.fill_between(k,0,1,alpha=.07);plt.ylim(.5,2.2);plt.xlabel('Quantifier blocks $k$');plt.ylabel('Optimized alternating exponent $z$');plt.legend(fontsize=8);save('optimized.pdf')
plt.figure(figsize=(7,3.6));x=np.linspace(0,.99,200)
for kk in (2,3,5,10): plt.plot(x,kk-(kk-1)*x,label=f'k={kk}')
plt.xlabel('Peak space exponent');plt.ylabel('Excluded time threshold (strictly below)');plt.legend();save('space.pdf')
plt.figure(figsize=(7,3.6));x=np.linspace(1,2,250);plt.plot(x,x*x/2,label='One speedup, one slowdown');plt.axhline(1,color='black',ls='--',label='Contradiction boundary');plt.axvline(math.sqrt(2),color='gray',ls=':');plt.axvline(2*math.cos(math.pi/7),color='gray',ls='-.',label='Classical proof-system ceiling');plt.xlabel('Assumed SAT time exponent (subpolynomial space)');plt.ylabel('Final conondeterministic exponent');plt.legend(fontsize=8);save('trading.pdf')
plt.figure(figsize=(7,3.6));x=np.linspace(0,1,201);h=lambda a: -a*np.log2(np.maximum(a,1e-300))-(1-a)*np.log2(np.maximum(1-a,1e-300));y=np.maximum(0,1-h(x)-x);plt.plot(x[:101],y[:101],lw=2);plt.fill_between(x[:101],0,y[:101],alpha=.15);plt.xlabel('Fraction of source bits probed');plt.ylabel('Necessary retained fraction');plt.title('Online parity recovery: forbidden region below curve');save('entropy.pdf')
