# Curated by Paata Ivanisvili
# radial test of Lemma B3: Q_a(m) = -int int T_a dm dm  versus (1/2pi) int t_0(tau)|M^|^2 dtau, m=f(r)dv radial (P_m=0)
import numpy as np
from scipy.special import gamma, loggamma
def run(s,d,a):
    # angular average of |rw-u|^{1-s-2a} over spheres
    p=1-s-2*a; x,wx=np.polynomial.legendre.leggauss(400); th=(x+1)*np.pi/2; wt=wx*np.pi/2*np.sin(th)**(d-2); wt/=wt.sum()
    area=2*np.pi**(d/2)/gamma(d/2)
    n=1600; T=np.linspace(-3.2,3.2,n); h=T[1]-T[0]; r=np.exp(-T)
    f=np.exp(-2*(T-.7)**2)*(1+.8*np.sin(3*T))*r**(s-d)        # density (signed allowed)
    dm=f*r**d*area*h                                         # mass per t-cell
    # G averaged: g(r,rho)=avg |r w - rho w'|^p/(s-1+2a)
    lam=np.exp(np.arange(-(n-1),n)*h)                        # rho/r
    c=np.cos(th)
    avg=np.array([(wt*(1+l*l-2*l*c)**(p/2)).sum() for l in lam])/(s-1+2*a)
    idx=np.arange(n)
    # rho_j/r_i = exp(-(T_j-T_i)) = lam index (i-j)+(n-1)
    Gm=avg[(idx[:,None]-idx[None,:])+(n-1)]*(r[:,None]**p)
    Phi=Gm @ dm-(dm*r**p).sum()/(s-1+2*a)
    dPhi=-np.gradient(Phi,h)                                 # r d/dr
    Q=-(r**(-s-1)*(dPhi-(1-a)*Phi)*dm).sum()
    tau=np.linspace(-60,60,6001); dt=tau[1]-tau[0]
    Y0=area**-.5
    M=(np.exp(1j*tau[:,None]*T[None,:])*(r**(-s-a)*dm*Y0)[None,:]).sum(1)
    A=d+1-s-2*a; t=d-s
    lg=lambda z: loggamma(z+0j)
    g=np.pi**(d/2)*gamma(A/2)/((s-1+2*a)*gamma((d-A)/2))
    C=g*np.exp(lg((s+a+1j*tau)/2)-lg((t-a-1j*tau)/2)-lg((d+1-a+1j*tau)/2))*np.exp(lg((1+a-1j*tau)/2))/((-1+a-1j*tau)/2)
    S=(tau*C.imag*abs(M)**2).sum()*dt/(2*np.pi)
    return Q,S
for (s,d,a) in [(2,4,0.),(2,4,.3),(2,5,-.1),(3,6,.5),(4,15,0.),(2,4,.8)]:
    print((s,d,a),"direct %.6g spectral %.6g"%run(s,d,a))
