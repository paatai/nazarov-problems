# Curated by Paata Ivanisvili
import numpy as np
from tree_solver import *
T0=s3-1; zs=[1.122770573915569,.911681063291608,.828953032168515,.805908181495183,.800795211585342,.799745843177717]
Gs=[.190178666010,.128879948623,.0946247860933,.0847341510139,.0825371950023,.0820864208146]
LP=[.1686,.1468,.1341,.13,.13]; LM=[.1525,.119,.0985,.0922,.0906]; zcs=[1.03,.78,.69,.66,.655]
prev=None; T=T0
for i in range(5):
    Z=Zone(T,Gs[i],prev,zcs[i],zs[i]+.012); rho=float(Sc(T).M(1.,1-2*zs[i])); xi=np.linspace(.055,.29 if i==0 else .20,4001)
    Z.tree(xi,6,Gs[i]); S=Z.S; labs=sorted(Z.val); V=np.array([Z.val[u] for u in labs]); best=V.max(0)
    def arc(u):   # interval of xi where label u is optimal (against its two neighbours of the last level and all others), by bisection on splines
        from scipy.optimize import brentq
        j=labs.index(u); lo,hi=None,None
        f=lambda q,v: float(Z.D[u](np.array([q]))[0]-Z.D[v](np.array([q]))[0]); a0,a1=.06,.2 if i else .28
        up=[brentq(f,a0,a1,args=(v,),xtol=1e-14) for v in labs if v<u and f(a0,v)*f(a1,v)<0]; dn=[brentq(f,a0,a1,args=(v,),xtol=1e-14) for v in labs if v>u and f(a0,v)*f(a1,v)<0]
        return (max(dn) if dn else None),(min(up) if up else None)
    print("zone",i,"T=%.10f rho=%.10f"%(T,rho))
    for u in (0.,.25,.5,.75,1.):
        lo,hi=arc(u); f=lambda q: None if q is None else s3-T*float(Z.X[u](np.array([q]))[0])
        print("  s=%.2f  q_s=%s r_s=%s   lambda(q)=%s lambda(r)=%s"%(i+u,None if hi is None else "%.8f"%f(hi),None if lo is None else "%.8f"%f(lo),None if hi is None else "%.8g"%(hi*T**4),None if lo is None else "%.8g"%(lo*T**4)))
    # criteria of Lemma 6.2 at Lambda^+-
    for nm,L,base,side in (("(b)",LP[i],0.,0),("(c)",LM[i],1.,1)):
        q=np.array([L]); ser=0
        for n in range(2,7):
            u=2.**-n if side==0 else 1-2.**-n; ser+=2**n*np.interp(L,xi,Z.sol[u][2])
        v=2*(Z.D[.5](q)-Z.D[base](q))+np.exp(-L*T**4)*ser; print("  criterion",nm,"at",L,": %.6f (true value, levels<=6)"%v[0])
    # (a): D_{1/2}-D_1 at lambda(x_c)
    g1=float(Z.GS(rho))/rho**5; pl=Z.next(rho,.9955,1.0012); prev=(pl[0],(lambda Y,G=pl[1],c=Gs[i+1]-g1: G(Y)+c),pl[2],pl[3]); T*=rho; print('  re-anchoring G by %.2e, lambda(1)=%.9f'%(Gs[i+1]-g1,float(pl[0](1.))))
