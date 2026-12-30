# Curated by Paata Ivanisvili
# S (true X_P computed on the grid for many P) against F_phi: per a, contact beta(a), B(a), and max of S-F in zone a. usage: gapw.py file Q w0 [avals]
import numpy as np, sys
from xp import load, XP
fn,Q,w0=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); n,x,g=load(fn); kap=1-1/Q
K=np.load(fn+'.full.npy'); t=K[:,0]; ph=K[:,1]; sg=K[:,2]; q=K[:,3]; c=t[-1]+ph[-1]/q[-1]
def PH(a): i=np.clip(np.searchsorted(t,a,side='right')-1,0,len(t)-1); return ph[i]-q[i]*(a-t[i]), sg[i]-q[i]**2*(a-t[i]), q[i]
def F(a,b):
    p,s,qq=PH(a)
    if a<c and b<=a+p/qq: return p*p-(b-a)*s
    r=ph/(b-t); k=np.flatnonzero(r>=r.max()*(1-1e-13)).max(); return -(sg[k]-ph[k]**2/(b-t[k]))*(b-a)
Ps=np.concatenate([np.array([0]),np.geomspace(2e-3,kap*g.max(),36)]); X=[XP(x,g,P) if P>0 else g for P in Ps]; X=np.array(X)
avals=[0.7,1.4,2.1,2.8,3.5,4.0,4.3] if len(sys.argv)<5 else [float(u) for u in sys.argv[4].split(',')]
for a in avals:
    i=int(np.argmin(abs(x-a))); a=x[i]; p,s,qq=PH(a); B=a+p/qq; bs=np.unique(np.concatenate([np.linspace(a+0.3*(B-a),B,29),np.linspace(B,B+1.2*(B-a),25)])); val=[]
    for b in bs:
        best=-9
        for j in range(n):
            bp=x[j]; G=g[i,j]
            if G<=0 or bp>b-0.03: continue
            bm=(b-w0*bp)/(1-w0)
            if bm>x[-1]: continue
            P=kap*G; k=min(max(np.searchsorted(Ps,P)-1,0),len(Ps)-2); w=(P-Ps[k])/(Ps[k+1]-Ps[k]); xv=(1-w)*np.interp(bm,x,X[k][i])+w*np.interp(bm,x,X[k+1][i]); best=max(best,w0*G+(1-w0)*xv)
        val.append(best-F(a,b))
    val=np.array(val); za=bs>=B; k=np.argmax(np.where(~za,val,-9)); print("a=%.2f B=%.3f | zone b: max(S-F)=%+.1e at b=%.3f, fraction (b-a)/(B-a)=%.2f | at B: %+.1e | max over b>B: %+.1e"%(a,B,val[k],bs[k],(bs[k]-a)/(B-a),val[np.argmax(za)],val[za].max()))
