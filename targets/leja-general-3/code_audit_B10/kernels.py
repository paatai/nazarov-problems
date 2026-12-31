# Curated by Paata Ivanisvili
# Kernels rho, pi_s of constructor_B10: positivity, masses, and formulas (1.5), (1.6) tested on V(z)=log|prod_{l in sigma}(e^{z/n}-omega_l)| (class V, kappa_+=|sigma|/n, kappa_-=0).
import numpy as np
from scipy.special import digamma
n0=2**20; x=np.arange(1,n0)/n0; Phi=-np.euler_gamma-(digamma(x)+digamma(1-x))/2; f=np.concatenate([[0],1/Phi]); F=np.fft.rfft(f).real/n0
# trapezoidal rule for a function with a kink at 0: correct the j^{-2} term by the Euler-Maclaurin sum (f'(0)=2=-f'(1))
def corr(F,jump): j=np.arange(len(F)); c=F.copy(); w=np.pi*j[1:]/n0; c[1:]=F[1:]-jump/(4*n0**2)*(1/w**2-1/np.sin(w)**2)*(-1); return c
Lam=F[0]; J=np.arange(0,60001)
def coef(g0,d0):                                                      # int_0^1 g cos(2 pi j x) dx for even g with g'(0+)=d0, by subtraction of d0*x(1-x)
    h=g0-d0*np.concatenate([[0],x*(1-x)]); H=np.fft.rfft(h).real/n0; j=np.arange(1,len(H)); H[1:]+=d0*(-1/(2*np.pi**2*j**2)); H[0]+=d0/6; return H
Ff=coef(f,2.0); Lam=Ff[0]; rho=-Ff/Lam; rho[0]=0
print("Lambda=%.10f  min_j j^2 rho(j)=%.5f max=%.5f (limit 1/(pi^2 Lambda)=%.5f)  mass=%.8f"%(Lam,(J[1:]**2*rho[1:60001]).min(),(J[1:]**2*rho[1:60001]).max(),1/(np.pi**2*Lam),2*rho[1:].sum()+2/(np.pi**2*Lam)/len(rho)))
def pis(s):
    Ps=np.zeros(n0-1)
    for i in range(int(50/s)+3): Ps+=np.exp(-s*(i+x))/(i+x)+np.exp(-s*(i+1-x))/(i+1-x)
    r=np.concatenate([[1],Ps/2/(Phi-np.log1p(-np.exp(-s)))]); return coef(r,-s)
S=[0.3,1.0,2.0,3.7,10.0,40.0]; P={s:pis(s) for s in S}
for s in S: print("s=%.1f: min_j (s^2+j^2) pi_s(j)/s = %.4f, mass %.8f"%(s,((s*s+J**2)*P[s][:60001]/s).min(),P[s][0]+2*P[s][1:].sum()+s/np.pi**2/len(P[s])))
rng=np.random.default_rng(2)
def periodize(k,n,c2):                                                # sum_q k(j+qn), tail k ~ c2/j^2
    L=(len(k)-1)//n*n; a=k[:L]; full=np.zeros(n); idx=np.arange(1,L); np.add.at(full,idx%n,a[1:]); np.add.at(full,(-idx)%n,a[1:]); full[0]+=a[0]; return full+2*c2/(L*n)
worst=0
for n in [2,3,5,8,13,40]:
    for _ in range(4):
        m=rng.integers(1,n+1); sig=np.zeros(n,bool); sig[rng.permutation(n)[:m]]=True; om=np.exp(2j*np.pi*np.arange(n)/n); D=np.abs(om[:,None]-om[None,:])+np.eye(n)
        Vl=np.log(D[:,sig]).sum(1)-np.log(n)*sig; k=periodize(rho,n,1/(np.pi**2*Lam)); C=np.array([[k[(l-i)%n] for l in range(n)] for i in range(n)]); rhs=C @ Vl+(m/n-sig)/Lam; worst=max(worst,np.abs(rhs-Vl).max())
        for s in S:
            k=periodize(P[s],n,s/(2*np.pi**2)); C=np.array([[k[(l-j)%n] for l in range(n)] for j in range(n)]); lhs=np.log(np.abs(np.exp(-s/n)*om[:,None]-om[None,sig])).sum(1); cs=-np.log1p(-np.exp(-s)); worst=max(worst,np.abs(C @ Vl-cs*C @ sig-lhs).max())
print("largest error in (1.5), (1.6) over 24 random periodic examples: %.1e"%worst)
