from fractions import Fraction as F
import csv
import numpy as np
import matplotlib.pyplot as plt
p,d,v=F(27,4),F(1,4),F(51,100)
def eps(k): return 1-d-(p-d+v)/k+v/(k*k)
def dmax(k): return (k-p)/(k-1)-v/k
with open('epsilon_ranges.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['k','epsilon_max','delta_max_strict','epsilon_CM_zero_average','positive'])
    for k in range(2,201): w.writerow([k,float(eps(k)),float(dmax(k)),float(eps(k)+v/k**2),eps(k)>0])
ks=np.arange(2,151); es=np.array([float(eps(int(k))) for k in ks]); ds=np.array([float(dmax(int(k))) for k in ks]);
fig,ax=plt.subplots(figsize=(7.1,3.15),layout='constrained'); ax.plot(ks,es,label=r'$\epsilon_{\max}$',lw=2.2); ax.plot(ks,ds,label=r'$\delta_{\max}$ (strict)',lw=1.7,ls='--'); ax.axhline(0,color='0.35',lw=.8); ax.axhline(.75,color='0.5',ls=':',label=r'$1-\delta=0.75$'); ax.scatter([10],[float(eps(10))],zorder=3); ax.annotate(r'$k=10,\ \epsilon=0.0541$',(10,float(eps(10))),xytext=(23,-.35),arrowprops={'arrowstyle':'->','color':'0.3'}); ax.set(xlabel='Fixed quantifier blocks $k$',ylabel='Exponent margin / allowable slope',ylim=(-.6,1),xlim=(2,150)); ax.legend(loc='lower right',fontsize=8); ax.grid(alpha=.18); fig.savefig('epsilon.pdf'); plt.close(fig)
fig,ax=plt.subplots(figsize=(7.1,3.1),layout='constrained'); k=10; delta=np.linspace(0,.7,250); space=np.linspace(0,.4,250); X,Y=np.meshgrid(delta,space); E=1-(float(p)+(k-1)*(X+Y))/k; cs=ax.contourf(X,Y,E,levels=[-1,-.2,-.1,0,.05,.1,.2,.4],cmap='RdBu',extend='both'); ax.contour(X,Y,E,levels=[0],colors='black',linewidths=1.5); ax.scatter([float(d)],[float(v/k)],c='black',s=25); ax.annotate('Illustrative point',(.25,.051),xytext=(.34,.10),arrowprops={'arrowstyle':'->'}); ax.set(xlabel=r'Marginal time exponent $\delta$',ylabel=r'Peak space exponent $\sigma$',title=r'$k=10$, $p=6.75$: conditional margin'); fig.colorbar(cs,ax=ax,label=r'$\epsilon_{\max}$'); fig.savefig('epsilon_region.pdf'); plt.close(fig)
for k in [5,8,9,10,11,12,15,20,50,100]: print(k, f'{float(eps(k)):.6f}',f'{float(dmax(k)):.6f}')
for e in [F(1,100),F(5,100),F(1,10),F(1,4),F(1,2),F(7,10)]: print('target',float(e),'first strict',next(k for k in range(2,1000) if eps(k)>e))
