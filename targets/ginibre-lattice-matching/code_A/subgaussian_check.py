# Curated by Paata Ivanisvili
# Section 14: comparison of (2.1) with exact moment determinants (N=70, non-radial psi).
# numeric check of Lemma 2.2 / Prop 2.4 for non-radial psi via Fredholm-type determinant for finite N (exact moment matrix)
# E exp(t X_psi) = det( <(e^{t psi}) phi_j, phi_k> ), phi_j = z^j/sqrt(pi j!) e^{-|z|^2/2}
import numpy as np
from scipy.special import gammaln
N=70
def chi0(r):
    x=np.clip(2-r,0,1)
    f=lambda u: np.where(u>0,np.exp(-1/np.maximum(u,1e-12)),0.)
    return f(x)/(f(x)+f(1-x))
R=11.; n=700
x=np.linspace(-R,R,n); dx=x[1]-x[0]
X,Y=np.meshgrid(x,x); Z=X+1j*Y
def basis():
    out=[]
    lr=np.log(np.abs(Z)+1e-300); th=np.angle(Z)
    for j in range(N):
        out.append(np.exp(j*lr-abs(Z)**2/2-0.5*gammaln(j+1)-0.5*np.log(np.pi)+1j*j*th).ravel()*dx)
    return np.array(out)
B=basis()
print('gram err',np.abs(B@B.conj().T-np.eye(N)).max())
def logE(psi,t):
    w=np.exp(t*psi.ravel())
    M=(B*w)@B.conj().T
    s,l=np.linalg.slogdet(M); return l
for ell in [1.,2.]:
    r=np.abs(Z-(0.7+0.4j))/ell
    c=chi0(r)                       # nonneg
    ang=np.cos(3*X/ell+1.0)
    psi1=c*(1+ang)/2                # nonneg, nonradial, scale 2ell
    lap=(np.roll(psi1,1,0)+np.roll(psi1,-1,0)+np.roll(psi1,1,1)+np.roll(psi1,-1,1)-4*psi1)/dx**2
    Mx=np.maximum(-lap,0).max(); I=psi1.sum()*dx*dx
    for t in [0.3,1,3,10,20]:
        L=logE(psi1,t)-t*I/np.pi
        Lm=logE(psi1,-t)+t*I/np.pi
        print('ell',ell,'t',t,'logE-c %.4f'%L,'bound(2.1) %.4f'%(Mx*I*t*t/8/np.pi),' lower side /t^2 %.4f'%(Lm/t/t))
