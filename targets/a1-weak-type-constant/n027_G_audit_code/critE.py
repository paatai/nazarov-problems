# Curated by Paata Ivanisvili
# vertical criterion (E): d/dy X_P(a,y) at y = 2b-b+ against d/db F_phi(a,b), b >= B(a), P = kappa g(a,b+). usage: critE.py file Q
import numpy as np, sys
from xp import load, XP
fn,Q=sys.argv[1],float(sys.argv[2]); n,x,g=load(fn); kap=1-1/Q
K=np.load(fn+'.full.npy'); t,ph,sg,q=K[:,0],K[:,1],K[:,2],K[:,3]; c=t[-1]+ph[-1]/q[-1]
Ps=np.concatenate([np.array([0]),np.geomspace(1e-3,kap*g.max(),32)]); X=np.array([XP(x,g,P) if P>0 else g for P in Ps])
def Fb(a,b): # derivative of F_phi(a,.) at b >= B(a)
    r=ph/(b-t); k=np.flatnonzero(r>=r.max()*(1-1e-13)).max(); lam=sg[k]-ph[k]**2/(b-t[k]); return -lam-(b-a)*r.max()**2
for f in (0.15,0.3,0.45,0.6,0.75,0.85,0.92,0.96):
    i=int(np.argmin(abs(x-f*c))); a=x[i]; j0=np.clip(np.searchsorted(t,a,side='right')-1,0,len(t)-1); p=ph[j0]-q[j0]*(a-t[j0]); B=a+p/q[j0]; w=(-9,)
    rows=[]
    for fac in (1.0,1.1,1.3,1.7,2.2):
        b=a+fac*(B-a); best=(-9,)
        for j in range(n):
            G=g[i,j]; bp=x[j]
            if G<=1e-6 or bp<a*0.5: continue
            y=2*b-bp; P=kap*G; h=0.04*(B-a)+0.02
            if y+h>x[-1]:
                best=max(best,(-.5+a*(Q-P)/y**2-Fb(a,b),bp)); continue
            k=min(max(np.searchsorted(Ps,P)-1,0),len(Ps)-2); v=(P-Ps[k])/(Ps[k+1]-Ps[k]); XX=lambda yy:(1-v)*np.interp(yy,x,X[k][i])+v*np.interp(yy,x,X[k+1][i])
            d=(XX(y+h)-XX(y-h))/(2*h)-Fb(a,b); best=max(best,(d,bp))
        rows.append("%.1f:%+.3f(b+/C=%.2f)"%(fac,best[0],best[1]/c))
    print("Q=%g a/C=%.2f B(a)/C=%.3f sigma=%.3f  max over b+ of X_y - F_b at (b-a)/(B-a) ="%(Q,a/c,B/c,sg[j0]-q[j0]**2*(a-t[j0]))," ".join(rows))
