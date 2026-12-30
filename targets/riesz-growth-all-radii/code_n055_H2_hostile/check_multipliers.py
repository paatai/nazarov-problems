# Curated by Paata Ivanisvili
# own test for the audit of H2: multipliers used in Lemma 3.2, Lemma 4.1 and Lemma 6.1
import numpy as np
from scipy.special import loggamma
eta=np.concatenate([np.logspace(-4,-1,60),np.linspace(.1,30,1500)[1:],np.logspace(np.log10(30),4,120)[1:]])
def A(a): return loggamma(a+1j*eta).imag                        # continuous argument of Gamma(a+i eta), a>0
def Am(a): return A(a+1)-np.angle(a+1j*eta) if a<=0 else A(a)    # for -1<a<=0
def theta(l,s,kap,d):                                            # phase of k_l in [Ref, 3.3], must lie in (0,pi)
    a=(l-1+kap/2)/2; M=(s+1)/2; N=(d+1-s-kap)/2
    return A(a+M)+A(a+N)-Am(a)-A(a+M+N)
def worst(s,kap,d,lmax=80):
    lo=min(theta(l,s,kap,d).min() for l in range(lmax+1)); hi=min(((np.pi-theta(l,s,kap,d))/np.minimum(eta,1)).min() for l in range(lmax+1))
    lo2=min((theta(l,s,kap,d)*(l+1)/np.minimum(eta/(l+1),(l+1)/eta)).min() for l in range(lmax+1)); return lo,lo2,hi
print('Lemma 3.2: exponents 3 and s in R^d. Smallest (l+1)theta_l/min(eta/(l+1),(l+1)/eta) and smallest (pi-theta_l)/min(eta,1), l<=80, 1e-4<=eta<=1e4 (both must be > 0)')
for s in (3.02,3.2,3.5,3.8,4.0):
    print('  s=%.2f:'%s,'; '.join('d=%d: %.3f, %.3f'%((d,)+worst(3.,s-3.,d)[1:]) for d in (12,14,18,25,40,80,200)))
print('For comparison, exponents s and s+k0 (condition (P) of [Ref] fails), k0=2(4-s)-0.02: smallest (pi-theta_l)/min(eta,1)')
for s in (3.2,3.5,3.8): print('  s=%.2f:'%s,'; '.join('d=%d: %.3f'%(d,worst(s,2*(4-s)-.02,d)[2]) for d in (12,14,18,25,40,80,200)))
print('Lemma 6.1 in R^5: smallest values over the whole interval of kappa (exponents min, max of s and s+kappa)')
for s in (3.02,3.2,3.5,3.8,4.0):
    ks=np.linspace(-(s-3),2*(4-s)-.01 if s<4 else -.01,25); r=[]
    for k in ks: r.append(worst(min(s,s+k),abs(k),5,40)[1:])
    r=np.array(r); print('  s=%.2f, kappa in [%.2f,%.2f]: %.3f, %.3f'%(s,ks[0],ks[-1],r[:,0].min(),r[:,1].min()))
print('Lemma 4.1: r_n of [V, (3.9)] with h -> lambda=(s-1)/2; a0=(lambda-h)/2')
y=np.concatenate([np.logspace(-6,-1,60),np.linspace(.1,40,1500),np.logspace(np.log10(40),5,150)])
def r(n,s,a0):
    lam=(s-1)/2; h=lam-2*a0
    if n==0: z=2*np.exp(loggamma(a0+h+1j*y)+loggamma(a0+1-1j*y)-2*loggamma(a0+h/2+1j*y).real)
    else: a=a0+n/2; z=(2*a0-2j*y)*np.exp(loggamma(a+h+1j*y)+loggamma(a-1j*y)-2*loggamma(a+h/2+1j*y).real)
    return z.real/lam
for s in (3.02,3.2,3.5,3.8,4.0,4.6,4.98):
    print('  s=%.2f: min r_0 for a0=0.2,0.1,0.01,1e-4,0: '%s,np.round([r(0,s,a).min() for a in (.2 if s>3.8 else (s-3)/4+.0,.1 if s>3.4 else (s-3)/5,.01,1e-4,0.)],4),' min over 1<=n<=200, a0=0.01, 1e-4, 0: ',np.round([min(r(n,s,a).min() for n in range(1,201)) for a in (.01,1e-4,0.)],6))
