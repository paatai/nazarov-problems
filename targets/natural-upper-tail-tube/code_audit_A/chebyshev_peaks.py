"""Curated by Paata Ivanisvili.
Evidence only, for Lemma 4.5 of constructor_A.md (d=2): the adversarial example u(x,y) = T_D(x/sc) T_D(y/sc) has (D-1)^2 peaks with |u| = 1 in a
square of side 2 sc, all in different nodal domains, and grows as slowly as possible in the complex directions.  G = log(M/|u|) with M the
supremum over the complex R_0-neighbourhood (computed on a grid of splittings of the radius).  Printed: the minimum over all dyadic scales rho of
G/(n^(1/2) log(R_0/rho)); the lemma claims at least 1/20 for half of the points.
"""
import numpy as np
R0=1.0; h=1/np.ceil(16*np.sqrt(2)/R0); rho0=R0/16
def test(D,sc):
    k=np.arange(1,D); e=sc*np.cos(np.pi*k/D)
    X,Y=np.meshgrid(e,e); P=np.stack([X.ravel(),Y.ravel()],1)      # |u|=1 there
    # M = max over |Re|<=h, complex radius R0 of |T_D(z/sc)|^2 <= attained near z = h + zeta, |zeta|=R0 (split between coordinates)
    th=np.linspace(0,2*np.pi,721)
    best=0
    for a in np.linspace(0,1,41):
        r1,r2=R0*np.sqrt(a),R0*np.sqrt(1-a)
        f=lambda r: np.max(np.real(D*np.log(np.abs((h+r*np.exp(1j*th))/sc+np.sqrt(((h+r*np.exp(1j*th))/sc)**2-1+0j))+1e-300)))-np.log(2)
        best=max(best,f(r1)+f(r2))
    G=best                                                   # log M - log|u| with |u|=1
    worst=9e9
    Dm=np.sqrt(((P[:,None]-P[None])**2).sum(-1))
    for t in range(0,40):
        rho=rho0*2.0**-t
        n=(Dm<=rho).sum(1); n=n[n>=2]
        if len(n)==0: break
        worst=min(worst,G/(np.sqrt(n.max())*np.log(R0/rho)))
    return G,worst
for D in (4,8,16,24):
    for sc in (h/2*0.99,1e-2,1e-4,1e-8):
        print(D,"%.0e"%sc,"G=%.1f  min G/(n^(1/2) log(R0/rho)) = %.3f (lemma: >= 0.05)"%test(D,sc))
