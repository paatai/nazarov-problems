# Curated by Paata Ivanisvili
# near-cube densities with product bumps of width eps:  signs of R, R', Ro = E log(f h^4) - E log(g k^3 h_{Pi^2 L})
import sys
from sph import *
lg=lambda x: np.log(np.maximum(x,1e-300))
def allR(S,f):
    ka=S.C(f); k=S.val(ka); g=S.det(ka); ha=S.C(g); h=S.val(ha); f2=S.det(ha); w=S.val(S.C(f2)); Z=S.av(f*h); m=f*h/Z; mp=g*k/Z
    a=S.av(m*(lg(f)+4*lg(h))); b=S.av(mp*(lg(g)+4*lg(k)))
    return a-b-np.log(S.av(h*f2)/Z), a-b-S.av(mp*lg(w/k)), a-b+S.av(m*(lg(f)-lg(f2))), np.log(S.av(h*f2)/Z**2), g.min(), f2.min()
for L,eps in ((60,.35),(60,.25),(90,.18),(120,.13),(150,.1)):
    S=Sph(L,Nt=int(1.7*L),Np=int(3.2*L)//2*2); v=S.vec
    # rotate the axes away from the pole
    q,_=np.linalg.qr(np.array([[1.,.4,.3],[.2,1.,-.5],[-.3,.6,1.]])); y=np.tensordot(q.T,v,1)
    for name,sh in (('gauss iso',[(1,1),(1,1),(1,1)]),('gauss aniso',[(1,.6),(.8,1.2),(1.1,.7)])):
        for c0 in (0.,1e-3):
            f=c0*np.ones(v.shape[1:])
            for i in range(3):
                a,b=[j for j in range(3) if j!=i]; n=y[i]**2+1e-9
                f=f+np.exp(-np.minimum((y[a]**2/sh[i][0]**2+y[b]**2/sh[i][1]**2)/n/(2*eps**2),600))*(np.abs(y[i])>.05)/np.maximum(np.abs(y[i]),.05)**4/(sh[i][0]*sh[i][1])
            r=allR(S,f); print('L %d eps %.2f %-11s c0 %.0e: R %.5f Ro %.5f Rprime %.5f logP %.5f | gmin %.1e f2min %.1e'%((L,eps,name,c0)+r),flush=True)
