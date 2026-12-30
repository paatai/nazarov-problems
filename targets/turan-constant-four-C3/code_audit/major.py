# Curated by Paata Ivanisvili
# Tests of (6.7), of Step 4(a),(b), of (3.1) and of Theorem 1(i) on random data. No proof.
import numpy as np
from math import factorial
rng=np.random.default_rng(11)
# (6.7): E = set of measure delta where |F_1+iS| is largest (worst case)
worst={.02:9,.5:9}
for tr in range(4000):
    M1=rng.integers(1,8); w=rng.uniform(-.3,1.3,M1)+1j*rng.choice([0,1],M1)*rng.exponential(.3,M1); S=10**rng.uniform(-1.5,1.5); be=rng.choice([0,rng.exponential(3)]); N=40000
    x=np.linspace(-6,7,N)+rng.random()*1e-4; dx=x[1]-x[0]; f=np.abs((1/(x[:,None]-w)).sum(1)+1j*S); f=np.sort(f)[::-1]; k=int(rng.uniform(.02,3)/dx); de=k*dx
    t=(np.arange(200000)+.5)/200000*de; rhs=np.log(np.hypot(2*M1/t,S)+be).mean()*de; lhs=np.log(f[:k]+be).sum()*dx; v=(rhs-lhs)/de; worst[.02]=min(worst[.02],v); worst[.5]=min(worst[.5],v) if de>.5 else worst[.5]
print("(6.7): min (right-left)/|E| =",{k:round(float(v),5) for k,v in worst.items()},"for |E| >= .02, .5 (grid error about dx/|E|, dx = 3.2e-4: .016 and .0006)")
# Step 4(a),(b): p with frequencies la; F~ from the Poisson formula against |g/p| on R
def poisson_check():
    n=rng.integers(3,7); la=np.sort(rng.uniform(0,6,n)); c=rng.normal(size=n)+1j*rng.normal(size=n); S=la[-1]-la[0]; X=400.; N=4_000_000; y=(np.arange(N)+.5)/N*2*X-X; p=sum(ci*np.exp(1j*l*y) for ci,l in zip(c,la)); h=np.log(np.abs(p)); dy=y[1]-y[0]; out=[]
    for x0 in rng.uniform(0,1,3):
        q=sum(ci*np.exp(1j*l*x0) for ci,l in zip(c,la)); dq=sum(1j*l*ci*np.exp(1j*l*x0) for ci,l in zip(c,la)); Y=.05
        K1=(1/np.pi)*((x0-y)**2-Y*Y)/((x0-y)**2+Y*Y)**2; K2=-(1/np.pi)*2*(x0-y)*Y/((x0-y)**2+Y*Y)**2
        F=(h*K2).sum()*dy+1j*(S+(h*K1).sum()*dy); xs=x0-1j*Y; q2=sum(ci*np.exp(1j*l*xs) for ci,l in zip(c,la)); dq2=sum(1j*l*ci*np.exp(1j*l*xs) for ci,l in zip(c,la))
        out.append((max(abs(dq/q-1j*la[0]),abs(dq/q-1j*la[-1])),abs(F)))
    return out
print("Step 4: (max |g/p| on R, |F~(x-0.05i)|):",[(round(a,3),round(b,3)) for a,b in poisson_check()+poisson_check()])
# Lemma 3: random spaces of polynomials, complex a, b
from numpy.polynomial import polynomial as P
mx=0
for tr in range(3000):
    k=rng.integers(2,5); degs=np.sort(rng.choice(np.arange(0,9),k,replace=False)); f=[np.concatenate([rng.normal(size=d)+1j*rng.normal(size=d),[1]]) for d in degs]
    def wr(fs):
        if len(fs)==1: return fs[0]
        M=[[P.polyder(g,j) if j else g for g in fs] for j in range(len(fs))]
        def det(M):
            if len(M)==1: return M[0][0]
            r=np.array([0j])
            for i in range(len(M)): r=P.polyadd(r,(-1)**i*P.polymul(M[0][i],det([row[:i]+row[i+1:] for row in M[1:]])))
            return r
        return det(M)
    T=P.polyroots(np.trim_zeros(wr(f),'b')); a,b=rng.normal(size=2)+1j*rng.normal(size=2); rho=10**rng.uniform(-1,.5); co=rng.normal(size=k)+1j*rng.normal(size=k)
    A=np.array([[P.polyval(a,P.polyder(g,j) if j else g) for g in f] for j in range(k)]); D=np.linalg.solve(A.T,np.array([P.polyval(b,g) for g in f])); be=abs(b-a); m=np.maximum(abs(a-T),abs(b-T)); L=2*(1/m).sum()+(k-1)/be; pr=np.prod(np.maximum(1,abs(b-T)/abs(a-T)))
    for l in range(k): mx=max(mx,abs(D[l])*factorial(l)*factorial(k-1-l)/(be**(k-1)*L**(k-1-l)*pr))
print("Lemma 3: largest ratio of |D_l/Wr(a)| to its bound (must be <= 1):",round(mx,4))
# Theorem 1(i): zeros t_k in [0,1], gaps <= 0.65
mn=9
for tr in range(4000):
    m=rng.integers(1,6); la=np.concatenate([[0],np.cumsum(rng.uniform(.02,.65,m))]); tk=rng.uniform(0,1,m); M=np.exp(1j*np.outer(tk,la)); c=np.linalg.svd(M)[2][-1].conj(); b=rng.random(); x=rng.random(200); q=lambda z: np.abs(np.exp(1j*np.outer(np.atleast_1d(z),la)) @ c)
    lhs=np.log(q(x))-np.log(q(b)[0])-np.log(np.abs(x[:,None]-tk)).sum(1); 
    if q(b)[0]>1e-9: mn=min(mn,lhs[q(x)>1e-9].min() if (q(x)>1e-9).any() else 9)
print("Theorem 1(i): min of log|q(x)/q(b)| - sum log|x-t_k| =",round(mn,4))
