# Curated by Paata Ivanisvili
# sanity checks for constructor_A2.md: (1) Lemma 4 (second moment <= mass) for finite measures seen from a random point;
# (2) force-free examples: effective dimension s1 at one scale against the growth exponent k at infinity (Theorem 1(a));
# (3) entropy increments n*delta_n -> k/2 for lattices with a basis (force zero by symmetry)
import numpy as np
rng=np.random.default_rng(0); worst=9
for t in range(3000):
    d=rng.integers(1,4); N=rng.integers(2,9); x=rng.standard_normal((N,d))*rng.choice([.3,1,2,4]); p=np.exp(2*rng.standard_normal(N)); D=x[:,None]-x[None]; g=np.exp(-(D**2).sum(2)/2)*p[:,None]*p[None]
    M=np.einsum('ij,ija,ijb->ab',g,D,D)/g.sum(); worst=min(worst,1-np.linalg.eigvalsh(M)[-1])
print('(1) min of 1-lambda_max(Sigma) over 3000 random finite measures:',worst)
def theta(a,rho,n=60): k=np.arange(-n,n+1)+a; w=np.exp(-k**2/2/rho); return w.sum(),(w*k**2).sum()/rho
print('(2) midpoints of the edges of Z^D at the scale rho=1/(4z)')
for D_,z in ((300,5.),(1000,6.),(1000,5.),(1000,4.),(1000,2.),(1000,1.),(3000,7.)):
    rho=1/(4*z); T0,m0=theta(0,rho); T1,m1=theta(.5,rho); M=(D_-1)*(T1/T0)**2; q=M/(1+M)
    s1=(1-q)*D_*m0/T0+q*((D_-2)*m0/T0+2*m1/T1); print('   D=%d z=%.1f: s1=%.3f <= D'%(D_,z,s1))
print('(3) Z with spacing a at the scale 1: s1 and n*delta_n')
for a in (1.,2.,3.,4.):
    L=1200; k=np.arange(-L,L+1); w=np.exp(-(a*k)**2/2); w/=w.sum(); s1=(w*(a*k)**2).sum(); ft=np.fft.fft(np.fft.ifftshift(w)).real
    H=[]; ns=(1,2,100,101,400,401)
    for n in ns: pn=np.maximum(np.fft.ifft(ft**n).real,0); H.append(-(pn[pn>1e-300]*np.log(pn[pn>1e-300])).sum())
    print('   a=%.0f: s1=%.4f  100*delta=%.4f  400*delta=%.4f (limit 0.5)'%(a,s1,101*(H[3]-H[2]),401*(H[5]-H[4])))
