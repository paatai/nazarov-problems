# Curated by Paata Ivanisvili
# Tests for Section 4.1 (paper audit 2, N110): (4.2), v_l, s_l, and one random harmonic for d = 3.
import numpy as np
from scipy.special import gegenbauer, eval_gegenbauer, eval_legendre, gammaln
from math import gamma, pi, log
def omega(n): return pi**(n/2)/gamma(n/2+1)
def dP(l,d,t):                      # P_l' = P_l'(1) * Legendre polynomial of degree l-1 in dimension d+2
    lam=d/2; p1=l*(l+d-2)/(d-1)
    return p1*eval_gegenbauer(l-1,lam,t)/eval_gegenbauer(l-1,lam,1.0)
# check of dP by a difference quotient of P_l
for d in (3,4,6):
    lam=(d-2)/2; l=7; t=.37; e=1e-6
    P=lambda x: eval_gegenbauer(l,lam,x)/eval_gegenbauer(l,lam,1.0)
    print('d=%d: P_7\'(.37) %.6f, difference quotient %.6f'%(d,dP(l,d,t),(P(t+e)-P(t-e))/(2*e)))
print('(4.2): sup |P_l\'(cos s)| (1+l sin s)^{d/2} / l^2')
s=np.linspace(0,np.pi,6001)
for d in (3,4,5,6,8,10):
    print(' d=%d'%d,[round(float(np.max(np.abs(dP(l,d,np.cos(s)))*(1+l*np.sin(s))**(d/2))/l**2),3) for l in (3,11,51,151)])
print('v_l/l^2 and s_l/l^{(6-d)/2} (s_l^2 = double integral of P_l\'^2 minus the part of the constants)')
from numpy.polynomial.legendre import leggauss
for d in (3,4,5,6,8):
    n=d-1; S=n*omega(n); out=[]
    for l in (3,11,51,151):
        v=S*(dP(l,d,1.0)-dP(l,d,0.0)**2)
        # measure of angles on S^{d-2}: |S^{d-3}| sin^{d-3}
        x,w=leggauss(400); th=(x+1)*pi/2; w=w*pi/2
        Sd3=2.0 if d==3 else (d-2)*omega(d-2)
        k=dP(l,d,np.cos(th)); m2=S*Sd3*np.sum(w*k**2*np.sin(th)**(d-3)); m1=Sd3*np.sum(w*k*np.sin(th)**(d-3))
        # m1 = eigenvalue of the constants
        out.append((round(v/l**2,3),round(np.sqrt(max(m2-m1**2,0))/l**((6-d)/2),3),round(m1-S*dP(l,d,0.0)**2,6)))
    print(' d=%d'%d,out)
print('(third number: eigenvalue of the constant functions minus |Sigma| P_l\'(0)^2, must be 0)')
# one isotropic Gaussian harmonic for d=3
rng=np.random.default_rng(3)
def sample(l,nu=500):
    x,w=leggauss(l+1); ph=2*pi*np.arange(2*l+1)/(2*l+1)
    Y=np.array([[np.sqrt(1-a*a)*np.cos(p),np.sqrt(1-a*a)*np.sin(p),a] for a in x for p in ph]); W=np.repeat(w/2,2*l+1)/(2*l+1)
    c=np.sqrt(W)*rng.normal(size=len(W))*np.sqrt(2*l+1)       # covariance P_l(<x,y>)
    U=rng.normal(size=(nu,3)); U/=np.linalg.norm(U,axis=1)[:,None]; M=4*l+4; t=2*pi*np.arange(M)/M; V=[]
    for u in U:
        a=np.cross(u,[1,0,0]) if abs(u[0])<.9 else np.cross(u,[0,1,0]); a/=np.linalg.norm(a); b=np.cross(u,a)
        T=np.outer(np.cos(t),a)+np.outer(np.sin(t),b); D=dP(l,3,T @ Y.T) @ (c*(Y @ u))
        V.append(2*pi*np.var(D))
    return np.array(V)
for l in (3,9,21,35):
    v=2*pi*(dP(l,3,1.0)-dP(l,3,0.0)**2); r=[]
    for k in range(5 if l<20 else 3 if l<30 else 1):
        V=sample(l,150 if l<20 else 80); r.append((V.mean()/v,(V.max()-V.min())/v))
    r=np.array(r); print('l=%d: mean of V/v_l over the samples %.3f; (max V - min V)/v_l: %s; l^{-1/2}=%.3f'%(l,r[:,0].mean(),np.round(r[:,1],2),l**-.5))
