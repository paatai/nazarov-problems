# Curated by Paata Ivanisvili
# Numerical checks of intermediate inequalities of the reconstruction (not part of the proofs).
import numpy as np, warnings; warnings.filterwarnings("ignore")
rng=np.random.default_rng(11)
# Lemma Z2: q with n-1 zeros in [0,b), h b < pi  =>  |q| nondecreasing to the right of the zeros
bad=0
for _ in range(3000):
    n=rng.integers(2,7); mu=np.pi*0.999*rng.random(n-1)**rng.choice([0,1,3]); mu=np.maximum(mu,0.05); lam=np.concatenate([[0],np.cumsum(mu)])
    tau=np.sort(rng.random(n-1)*rng.choice([0.05,0.5,1.0])); 
    if n>2 and np.diff(tau).min()<1e-3: continue
    A=np.exp(1j*np.outer(tau,lam)); c=np.linalg.svd(A)[2][-1].conj(); x=np.linspace(tau[-1],1.0,60); q=abs(np.exp(1j*np.outer(x,lam))@c)
    bad+= (np.diff(q)<-1e-9*q.max()).any()
print("Lemma Z2 violations:",bad)
# Section 4: random p with integer frequencies times eps, |I|=1, 0 the maximum point
v=[0,0,0]; tests=0; worst=0
for _ in range(2500):
    n=rng.integers(2,8); m=n-1; Lm=rng.integers(n,40); la=np.concatenate([[0],np.sort(rng.choice(np.arange(1,Lm+1),n-1,replace=False))]); eps=rng.uniform(0.05,0.9)
    c=(rng.normal(size=n)+1j*rng.normal(size=n))*np.exp(rng.normal(size=n)*rng.choice([0.2,2])); S=eps*(la[-1]); sg=S/2
    tt=np.linspace(0,1,1501); pv=abs(np.exp(1j*eps*np.outer(tt,la))@c); k=pv.argmax(); t0=tt[k]; c=c*np.exp(1j*eps*la*t0)/pv[k]; tt=tt-t0
    P=np.zeros(la[-1]+1,complex); P[la]=c; w=np.roots(P[::-1]); ws=np.where(abs(w)<1,1/w.conj(),w)
    def gt(z): W=np.exp(1j*eps*z); return -1j*sg+1j*eps*(W[:,None]/(W[:,None]-ws[None,:])).sum(1)
    E=np.exp(1j*eps*np.outer(tt,la)); p=E@c; g=(E@(1j*eps*la*c))/p-1j*sg
    G=abs(gt(tt.astype(complex))-1j*sg); q1=abs(g+1j*sg); qn=abs(g-1j*sg); tests+=1
    v[0]+= (np.maximum(q1,qn)>G*(1+1e-6)+1e-6).any()
    z=gt(np.array([2j]))[0]; T=-z.imag; Gam=np.log(4*np.sqrt(2)*np.e)+np.log(3)
    v[1]+= T>4/3*(sg+m*Gam/2)*(1+1e-9) or abs(z.real)>sg+m*Gam
    lp=np.log(np.abs(p)); eh=(7*sg/3+4/3*m*Gam/2); p0=2/(5*np.pi)
    for e in [0.02,0.1,0.5,1.0]:
        kk=max(1,int(e*len(tt))); lg=np.sort(np.log(np.maximum(q1,qn)))[::-1][:kk].mean(); v[2]+= lg>np.log(eh/(p0*e))+1+9/8*p0+0.02
        worst=max(worst,np.exp(-np.sort(lp)[:kk].mean()/m)*e)
print("tests",tests,"violations of (4.2), bounds at iY, mean of log|q/p|:",v,"; largest value of |E| (sup/GM)^(1/(n-1)):",round(worst,3))
