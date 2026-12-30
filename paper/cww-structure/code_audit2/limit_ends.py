# Curated by Paata Ivanisvili
"""Own floating point values for all zones up to i=11 (limit): criteria of Prop. 6.3 and the margins of (C6a), (C6b) with the true function B-hat."""
import numpy as np
from tree_solver import *
zs=[1.12277057391556902,.911681063291608183,.828953032168515058,.805908181495182892,.800795211585342364,.799745843177717203,.799534409937067150,.799491972413617039,.799483461237555022,.799481754521044200,.799481412289828190,.799481343665970745,.79948132990]
Gs=[.190178666010,.128879948623,.0946247860933,.0847341510139,.0825371950023,.0820864208146,.0819956032192,.0819773752022,.0819737194439,.0819729863679,.0819728393714,.0819728098958,.08197280]
LP=[.1686,.1468,.1341,.13]; LM=[.1525,.119,.0985,.0922,.0906,.0902]; zst=[.93,.71,.635,.61,.605]; ZC=[1.037,.80,.706,.677,.671,.669]
pick=lambda L,i:L[min(i,len(L)-1)]; prev=None; T=s3-1
for i in range(12):
    Z=Zone(T,Gs[i],prev,min(.5,1),zs[i]+.012,nz=12001); S=Z.S; rho=float(S.M(1.,1-2*zs[i])); 
    sel=Z.z>pick([1.03,.78,.69,.66,.655],i)       # H_{i+1} near a_{i+1}
    for nm in ("x","lam","G"): setattr(Z,nm+"_all",getattr(Z,nm))
    Z.x=Z.x[sel];Z.lam=Z.lam[sel];Z.G=Z.G[sel]; Z.lamS=CubicSpline(Z.x[::-1],Z.lam[::-1]); Z.GS=CubicSpline(Z.x[::-1],Z.G[::-1]); Z.XS=CubicSpline(Z.lam[::-1],Z.x[::-1])
    xi=np.linspace(.055,.29 if i==0 else .20,3001); Z.tree(xi,6,Gs[i]); out=[]
    for L,base,side in ((pick(LP,i),0.,0),(pick(LM,i),1.,1)):
        q=np.array([L]); ser=sum(2**n*np.interp(L,xi,Z.sol[2.**-n if side==0 else 1-2.**-n][2]) for n in range(2,7)); out.append((2*(Z.D[.5](q)-Z.D[base](q))+np.exp(-L*T**4)*ser)[0])
    from scipy.optimize import brentq
    lo_,hi_=(.06,.2) if i else (.06,.28); labs=sorted(Z.val)
    xr=max(brentq(lambda q:float(Z.D[0.](np.array([q]))[0]-Z.D[u](np.array([q]))[0]),lo_,hi_,xtol=1e-13) for u in labs if u>0)
    xq=min(brentq(lambda q:float(Z.D[u](np.array([q]))[0]-Z.D[1.](np.array([q]))[0]),lo_,hi_,xtol=1e-13) for u in labs if u<1)
    Yq=float(Z.X[1.](np.array([xq]))[0]); Yr=float(Z.X[0.](np.array([xr]))[0]); cov=0
    for u in labs[1:-1]:
        a=max(brentq(lambda q:float(Z.D[u](np.array([q]))[0]-Z.D[v](np.array([q]))[0]),lo_,hi_,xtol=1e-13) for v in labs if v>u); b=min(brentq(lambda q:float(Z.D[v](np.array([q]))[0]-Z.D[u](np.array([q]))[0]),lo_,hi_,xtol=1e-13) for v in labs if v<u)
        if b>a: cov+=float(Z.X[u](np.array([b]))[0]-Z.X[u](np.array([a]))[0])
    print("zone %2d: xi_r=%.5f xi_q=%.5f  Y(q_{i+1})=%.5f  Y(r_i)-1=%.3e  arcs of non-integer label cover %.4f%% of (r_i,q_{i+1})"%(i,xr,xq,Yq,Yr-1,100*cov/(Yr-Yq)),flush=True)
    g1=float(Z.GS(rho))/rho**5; pl=Z.next(rho,.9955,1.0012); prev=(pl[0],(lambda Y,G=pl[1],c=Gs[i+1]-g1: G(Y)+c),pl[2],pl[3]); T*=rho
