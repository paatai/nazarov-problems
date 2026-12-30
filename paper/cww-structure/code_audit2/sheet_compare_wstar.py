# Curated by Paata Ivanisvili
"""Sheet, last part: compares my own B-hat (zones 0-2, tree_solver.py, levels <= 6; resolution of the Legendre transform about 1e-8) with the lower bound W_* of paper/cww-constant (code/rf2f.npz)."""
import numpy as np
from tree_solver import *
f=np.load('/agent/repos/nazarov-problems/paper/cww-constant/code/rf2f.npz'); K=[k for k in f.files]; xi=f[K[0]]; w=f[K[1]]; sel=(xi>=1)&(xi<=1.7095); X=xi[sel]; W=w[sel]; print("nodes in [1,1.7310625]:",int(((xi>=1)&(xi<=1.7310626)).sum()),"; nodes compared:",len(X))
c=1.286112477438938998
zs=[1.12277057391556902,.911681063291608183,.828953032168515058,.805908181495182892]; Gs=[.190178666010,.128879948623,.0946247860933,.0847341510139]; ZC=[1.03,.78,.69]
prev=None;T=s3-1;B=np.full_like(X,np.nan)
for i in range(3):
    Z=Zone(T,Gs[i],prev,ZC[i],zs[i]+.012,nz=12001); S=Z.S; rho=float(S.M(1.,1-2*zs[i])); g=np.linspace(.055,.29 if i==0 else .20,20001); Z.tree(g,6,Gs[i])
    V=np.array([Z.val[u] for u in Z.val]).max(0); f0=S.lch(g); a,b=(1.,1.40763522,1.63358399)[i],(1.40763522,1.63358399,1.70951222)[i]; k=np.where((X>=a-1e-15)&(X<=b))[0]
    for j in k:
        Y=(s3-X[j])/T; t=float(S.that(Y)); G=(f0*t-V).max()
        if Z.x.min()<=Y<=Z.x.max() and float(Z.lamS(Y))<=(.15358,.12245,.10108)[i]: G=float(Z.GS(Y))      # I_{i+1}: B-hat = H_{i+1}
        B[j]=c*(Phi(X[j])-ph3*T**5*G)
    g1=float(Z.GS(rho))/rho**5; pl=Z.next(rho,.9955,1.0012); prev=(pl[0],(lambda Y,G=pl[1],c=Gs[i+1]-g1: G(Y)+c),pl[2],pl[3]); T*=rho
# points in N_{i+1} right of a_{i+1} are covered by zone i+1
d=B-W; ok=~np.isnan(d); print("B-hat minus W_*: min %.2e max %.2e at x=%.6f; nodes used %d"%(d[ok].min(),d[ok].max(),X[ok][d[ok].argmax()],ok.sum()))
# nodes of W_*: thinning to a sequence that is concave in t = Phi(x) (upper hull)
sel=(xi>=1)&(xi<=1.7310626); XX=xi[sel]; WW=w[sel]; t=Phi(XX); keep=list(range(len(XX)))
while True:
    bad=[];k=1
    while k<len(keep)-1:
        a,b,e=keep[k-1],keep[k],keep[k+1]
        if (WW[b]-WW[a])*(t[e]-t[a])*np.sign(t[e]-t[a])*np.sign(t[b]-t[a])<=0 and False: pass
        # below or on the chord from a to e
        ch=WW[a]+(WW[e]-WW[a])*(t[b]-t[a])/(t[e]-t[a])
        if WW[b]<=ch: bad.append(k); k+=2
        else: k+=1
    if not bad: break
    bs=set(bad); keep=[q for j,q in enumerate(keep) if j not in bs]
print("nodes after thinning:",len(keep)); ks=np.array(keep); m=XX[ks]<=1.7095; dd=np.interp(XX[ks][m],X,d); idx=np.searchsorted(X,XX[ks][m]); dd=d[idx]
print("on the nodes of W_*: B-hat - W_* min %.2e max %.2e at x=%.6f"%(np.nanmin(dd),np.nanmax(dd),XX[ks][m][np.nanargmax(dd)]))
