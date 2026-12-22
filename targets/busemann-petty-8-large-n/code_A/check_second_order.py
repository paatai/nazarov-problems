# Curated by Paata Ivanisvili
"""Second order at the ball of E_b[h]/vr - 1 (NOTE.md, Section 2): h = 1+e*G, G a zonal harmonic of degree k. Formula ((k-1)(n+k-1)/2+(n^2-1)lambda_k)*|G|^2 e^2 against a direct computation
of volume and central sections of the body of revolution (quadrature, no linearization)."""
import numpy as np
def lam(n,k):
    t=1.
    for j in range(0,k,2): t*=-(j+1)/(n-1+j)
    return t
for n in (3,4,5,6,8,12,30): print(n,['k=%d: V %.3f  Ury %.3f  cov %+.3f'%(k,.5*(k-1)*(n+k-1)+(n*n-1)*lam(n,k),.5*(k-1)*(n+k-1),(n*n-1)*lam(n,k)) for k in (2,4,6,8)])
# finite difference test of the coefficient for a zonal perturbation, n=3,5: K with h=1+e*G_k(t), body of revolution: volume, A_K, by quadrature
from scipy.special import eval_gegenbauer as geg, gammaln
from scipy.integrate import quad
def test(n,k,e):
    l=(n-2)/2; G=lambda t:geg(k,l,t)/geg(k,l,1.); th=np.linspace(0,np.pi,20001); c=np.cos(th); f=1+e*G(c); d=np.gradient(f,th,edge_order=2); d[0]=d[-1]=0.; dd=np.gradient(d,th,edge_order=2)
    w=np.sin(th)**(n-2); w/=np.trapezoid(w,th); cot=np.where(np.sin(th)>1e-9,c/np.maximum(np.sin(th),1e-9),0); vol=np.trapezoid(f*(dd+f)*(d*cot+f)**(n-2)*w,th)     # |K|/kappa_n = E h det
    x=f*c-d*np.sin(th); y=f*np.sin(th)+d*c; r=np.hypot(x,y); ang=np.arctan2(np.maximum(y,0),x); assert np.all(np.diff(ang)>0); rho=lambda a: np.interp(a,ang,r)
    # a(u)= mean of rho^{n-1} over S cap u^perp: polar angle of w: cos = sin(th_u)*s , s distributed on [-1,1] with (1-s^2)^{(n-4)/2} (n>3), arcsine (n=3)
    ph=(np.arange(4000)+.5)*np.pi/4000; ws=np.sin(ph)**(n-3); ws/=ws.sum(); tu=th[::50]; a=np.array([(rho(np.arccos(np.clip(np.sin(t)*np.cos(ph),-1,1)))**(n-1)*ws).sum() for t in tu]); a=np.interp(th,tu,a)
    b=a**(n+1); b/=np.trapezoid(b*w,th); m2=np.trapezoid(G(c)**2*w,th)*e*e; return (np.trapezoid(b*f*w,th)/vol**(1/n)-1)/m2
for n,k,e in ((3,4,.004),(3,6,.002),(4,4,.004),(5,4,.004),(5,6,.002),(5,2,.004),(8,4,.003)): print('n %d k %d: finite difference %.3f, formula %.3f'%(n,k,test(n,k,e),.5*(k-1)*(n+k-1)+(n*n-1)*lam(n,k)))
