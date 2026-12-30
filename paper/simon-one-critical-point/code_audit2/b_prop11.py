# Curated by Paata Ivanisvili
# Second paper audit N149 (paper III): checks of Proposition 11.1 (third wave) and Proposition 11.2 (one end point).
import numpy as np
from scipy.linalg import eigh_tridiagonal
def bump(x): 
    r=np.zeros_like(x); m=np.abs(x)<1; r[m]=np.exp(1-1/(1-x[m]**2)); return r
phi1=lambda x: bump(x)
phi2=lambda x: 0.7*bump((x-0.2)/0.9)
def b_abs(alpha,ns,z):
    b,a=0j,1+0j
    for n,al in zip(ns[::-1],alpha[::-1]):
        r=1/np.sqrt(1-abs(al)**2)
        b,a=r*(z*b+al*a),r*(np.conj(al)*z*b+a)
    return abs(b)
xx=np.linspace(-1.2,1.2,200001); dx=xx[1]-xx[0]
print('Prop 11.1: |b(e^{i(w*+eps lam)})|/eps^2 against |int beta e^{i lam x}dx| (paper, Step 2)')
for name,w1,w2 in (('{0,pi/2}',0.0,np.pi/2),('{0,1}',0.0,1.0),('{0,2pi/3}',0.0,2*np.pi/3),('{0,2.6}',0.0,2.6)):
    D=w1-w2; ws=2*w1-w2
    beta=phi1(xx)**2*phi2(xx)
    if abs(np.exp(3j*D)-1)<1e-9: beta=beta+phi1(xx)*phi2(xx)**2
    beta=beta/abs(1-np.exp(1j*D))**2
    for lam in (0.0,0.7):
        pred=abs(np.sum(beta*np.exp(1j*lam*xx))*dx)
        row=[]
        for eps in (0.02,0.01,0.005,0.0025):
            ns=np.arange(int(-1.2/eps),int(1.2/eps)+1)
            al=eps*(phi1(eps*ns)*np.exp(-1j*w1*ns)+phi2(eps*ns)*np.exp(-1j*w2*ns))
            row.append(b_abs(al,ns,np.exp(1j*(ws+eps*lam)))/eps**2)
        print(f'  Omega={name:9s} lam={lam:3.1f} predicted {pred:.5f}   computed',' '.join(f'{r:.5f}' for r in row))
print('Prop 11.2: x_j = eta cos(mu j), 0<=j<2 Lam: spectrum of J_x below -2')
print('   mu     eta    eta^2 mu^2/32   lowest: (-2-E_min)/(eta^2 mu^2/32)   #{E<-2-delta/3}/(Lam eta mu)')
for mu,eta in ((0.2,0.2),(0.2,0.1),(0.1,0.1),(0.1,0.05),(0.05,0.05)):
    Lam=int(60/(eta*mu))
    j=np.arange(0,2*Lam); x=eta*np.cos(mu*j)
    pad=2000
    q=np.concatenate([np.zeros(pad),x[1::2],np.zeros(pad)])
    p=np.concatenate([np.ones(pad),1+0.5*x[0::2],np.ones(pad)])   # p_n joins n-1 and n
    th=1-np.cos(mu); delta=eta**2*th**2/(8*mu**2)
    ev=eigh_tridiagonal(q,p[1:],eigvals_only=True,select='v',select_range=(-3,-2-delta/3))
    print(f'  {mu:5.3f} {eta:5.3f}  {eta**2*mu**2/32:.3e}   {(-2-ev.min())/(eta**2*mu**2/32):8.4f}   {len(ev)/(Lam*eta*mu):8.4f}   (delta/(eta^2mu^2/32)={delta/(eta**2*mu**2/32):.4f}, count {len(ev)})')
