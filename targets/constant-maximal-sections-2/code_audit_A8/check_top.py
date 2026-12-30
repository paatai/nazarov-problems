# Curated by Paata Ivanisvili
# d = 3. (1) V_F(u) = lambda_L (u.zeta)^{2L} for F = (theta.zeta)^L, zeta = (1,i,0).
# (2) for random real p in O_L: ratio osc V_p / (sup|p_L|)^2 and the lower bound lambda_L (2^{-L} sup_null |p_L|)^2 <= osc V_p.
import numpy as np
from math import comb, pi
from scipy.special import sph_harm_y
rng=np.random.default_rng(1)
def frame(u):
    a=np.eye(3)[np.argmin(np.abs(u))]; v=np.cross(u,a); v/=np.linalg.norm(v); return v,np.cross(u,v)
def V_bil(grad_u):   # values of d_u phi on n equidistant points of C_u (length 2 pi)
    m=grad_u.mean(); return 2*pi*((grad_u**2).mean()-m*m)
zeta=np.array([1,1j,0])
for L in (3,5,9,15):
    a=lambda m: comb(2*m,m)/4**m
    lam=L*L*2*pi*(a(L-1)-a((L-1)//2)**2); err=0
    for _ in range(5):
        u=rng.normal(size=3); u/=np.linalg.norm(u); v,w=frame(u); t=2*pi*np.arange(4*L+8)/(4*L+8)
        th=np.outer(np.cos(t),v)+np.outer(np.sin(t),w); g=L*(u @ zeta)*(th @ zeta)**(L-1)
        err=max(err,abs(V_bil(g)-lam*(u @ zeta)**(2*L)))
    print('L=%d lambda_L=%.4f  L^1.5*sqrt(4pi)=%.4f  error %.1e'%(L,lam,L**1.5*2*pi/np.sqrt(pi),err))
# random polynomials: coefficients of Y_{k,m}
def grids(n): 
    x,wt=np.polynomial.legendre.leggauss(n); ph=2*pi*np.arange(2*n)/(2*n); return x,ph
def ev(coef,pts):
    th=np.arccos(np.clip(pts[...,2],-1,1)); ph=np.arctan2(pts[...,1],pts[...,0]); s=0
    for (k,m),c in coef.items(): s=s+(c*sph_harm_y(k,m,th,ph)).real*(1 if m==0 else 2)
    return s
def Vnum(coef,us,L,h=1e-4):
    out=[]; t=2*pi*np.arange(4*L+8)/(4*L+8)
    for u in us:
        v,w=frame(u); th=np.outer(np.cos(t),v)+np.outer(np.sin(t),w)
        p=np.cos(h)*th+np.sin(h)*u; q=np.cos(h)*th-np.sin(h)*u
        out.append(V_bil((ev(coef,p)-ev(coef,q))/(2*np.sin(h))))
    return np.array(out)
for L in (3,5,7,9):
    worst=9e9
    for trial in range(20):
        coef={}
        for k in range(3,L+1,2):
            sc=10**rng.uniform(-1,2) if k<L else 1.0
            for m in range(0,k+1): coef[(k,m)]=sc*(rng.normal()+(1j*rng.normal() if m else 0))
        top={key:c for key,c in coef.items() if key[0]==L}
        us=rng.normal(size=(400,3)); us/=np.linalg.norm(us,axis=1)[:,None]
        Vv=Vnum(coef,us,L); S=np.abs(ev(top,us)).max()
        worst=min(worst,(Vv.max()-Vv.min())/S**2)
    print('L=%d  min over 20 random p of osc V_p/(sup|p_L|)^2 = %.3f'%(L,worst))
