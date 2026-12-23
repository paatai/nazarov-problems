# Curated by Paata Ivanisvili
# The variation formula of the section volume at a FIXED plane; the only visible deviation in geometry.txt is an error of the quadrature with 80 nodes.
import numpy as np, geometry as G
G.n=80001; G.x=np.linspace(-1,1,G.n); G.dx=G.x[1]-G.x[0]; G.mid=G.n//2
for d in (3,4,5,6):
    for NQ in (80,320,1000):
        G.NQ=NQ; S,eps,lam=.85,.02,1e-3; K=G.Body(d,eps,G.g0); M,tau=K.M(S); K2=G.Body(d,eps,lambda s: G.g0(s)+lam*G.f0(s)); K1=G.Body(d,eps,lambda s: G.g0(s)-lam*G.f0(s)); dh=(K2.h-K1.h)/(2*lam)
        print("d=%d nodes=%4d: dA/dlambda = %.6e, formula = %.6e"%(d,NQ,(K2.A(S,tau)-K1.A(S,tau))/(2*lam),K.A(S,tau,dh)),flush=True)
