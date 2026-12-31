# Curated by Paata Ivanisvili
# 2<p<=4: numerical check of the monotonicity inequality Q' <= 2 c_T N and of kappa <= 8 N on small cubes
import numpy as np
rng=np.random.default_rng(5); worst={}
def upd(k,v): worst[k]=max(worst.get(k,-1e9),v)
for n in (2,3,4,5,6):
    M=2**n; W=np.array([[(-1)**bin(i&k).count('1') for k in range(M)] for i in range(M)],float); S=np.array([bin(i).count('1') for i in range(M)],float); fl=[np.arange(M)^(1<<i) for i in range(n)]
    mul=lambda u,m:W @ (m*(W @ u))/M; D=lambda i,u:(u-u[fl[i]])/2
    for tr in range(250):
        p=rng.uniform(2.02,4); q=p/2; a=q-1; f=rng.normal(size=M)*np.exp(rng.normal(size=M)*rng.choice([0,1,3])); T=np.exp(rng.uniform(-4,1)); t=rng.choice([.02,.2,1.]); L=rng.choice([.2,1,5,30])
        def st(t,T):
            u=mul(f,np.exp(-t*S)); g=np.maximum(mul(u*u,np.exp(-T*S)),1e-300); G=mul(sum(D(i,u)**2 for i in range(n)),np.exp(-T*S)); B=np.mean(g**q)
            return np.mean(g**a*G)/B, np.mean(g**a*mul(g,S))/B, np.log(B)
        h=1e-5*min(1,T/L) ; Q=lambda s:(lambda r:r[0]+(L+1)/2*r[1])(st(t+s,T+L*s)); N0,k0,b0=st(t,T); c=1/(np.exp(2*T)-1)
        Qp=(Q(h)-Q(-h))/(2*h); upd("Q'-2cN (rel)",(Qp-2*c*N0)/(abs(Qp)+2*c*N0+1e-9)); upd("kappa/N",k0/(N0+1e-15))
        bp=(st(t+h,T+L*h)[2]-st(t-h,T-L*h)[2])/(2*h); upd("|b'+pQ| rel",abs(bp+p*Q(0))/(abs(bp)+1e-9))
print({k:float("%.3e"%v) for k,v in worst.items()})
