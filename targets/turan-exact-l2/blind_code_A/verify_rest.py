# Curated by Paata Ivanisvili
# Checks for Theorem 1 (n>=2 only), Theorem 3 (1.1),(1.2), Lemma 5 (convexity), Theorem 6 (a),(b), Corollary 7, and the n=2 formula for q.
import numpy as np
from numpy.polynomial import legendre as Le
rng=np.random.default_rng(11)
print("Curated by Paata Ivanisvili")
def P(k,y): c=np.zeros(k+1); c[k]=1; return Le.legval(y,c)
def Phi(n,r): return sum((2*k+1)*P(k,2*r-1)**2 for k in range(n))
def Psi(n,T,d): return d/Phi(n,T/d)
gx,gw=Le.leggauss(60)
def integ(f,a,b): return np.sum(gw*f((b-a)/2*gx+(a+b)/2))*(b-a)/2
# Lemma 5: second differences of D(s)=s/Phi(1/s)
mn=1
for n in range(1,9):
    s=np.linspace(0.02,1,99); D=s/Phi(n,1/s); d2=(D[2:]-2*D[1:-1]+D[:-2])/D[2:]; mn=min(mn,d2.min())
print("Lemma 5: min relative second difference of D, n=1..8:",mn)
# random sets = unions of intervals; random p (real frequencies); check (X) and Corollary 7
def randset(T):
    m=int(rng.integers(1,4)); pts=np.sort(rng.random(2*m))*T; return [(pts[2*i],pts[2*i+1]) for i in range(m)]
wa=0; wb=0; w7=0; w31=0; w32=0; w1=0
for t in range(4000):
    T=1.0; E=randset(T); d=sum(b-a for a,b in E)
    if d<1e-2: continue
    x=float(rng.choice([0,rng.random(),1]))
    n=int(rng.integers(1,6)); c=(rng.normal(size=n)+1j*rng.normal(size=n)); 
    # polynomial written around a random centre to get zeros near [0,1]
    c0=rng.random(); q=lambda s: sum(c[k]*(3*(s-c0))**k for k in range(n))
    I=sum(integ(lambda s: abs(q(s))**2,a,b) for a,b in E); wa=max(wa,abs(q(x))**2*Psi(n,T,d)/I)
    # n=2 real frequencies
    l=rng.uniform(-1,1,2)*float(rng.choice([1,5,20])); cc=rng.normal(size=2)+1j*rng.normal(size=2)
    p=lambda s: cc[0]*np.exp(1j*l[0]*s)+cc[1]*np.exp(1j*l[1]*s)
    I=sum(integ(lambda s: abs(p(s))**2,a,b) for a,b in E); g=np.linspace(0,1,2001)
    wb=max(wb,np.max(abs(p(g)))**2*Psi(2,T,d)/I)
    supE=max(np.max(abs(p(np.linspace(a,b,2001)))) for a,b in E); w7=max(w7,np.max(abs(p(g)))/((2*T/d-1)*supE))
    # Theorem 3, complex frequencies
    n=int(rng.integers(2,6)); lam=rng.uniform(-1,1,n)*float(rng.choice([1,5,20]))+1j*rng.uniform(-2,2,n)*rng.integers(0,2); B=np.max(abs(lam.imag))
    cc=rng.normal(size=n)+1j*rng.normal(size=n); pp=lambda s: sum(cc[j]*np.exp(1j*lam[j]*s) for j in range(n))
    a,b=np.sort(rng.random(2)); 
    if b-a<0.02: continue
    S=np.max(abs(pp(g)))**2; r=1/(b-a)
    w31=max(w31,S/(np.exp(2*B)*Phi(n,r)*r*integ(lambda s: abs(pp(s))**2,a,b)))
    w32=max(w32,np.sqrt(S)/(np.sqrt(49/60)*(4*r)**(n-1)*np.exp(B)*np.max(abs(pp(np.linspace(a,b,2001))))))
print("Theorem 6(a) max ratio (<=1):",wa); print("Theorem 6(b) max ratio (<=1):",wb); print("Corollary 7 max ratio (<=1):",w7)
print("(1.1) max ratio (<=1):",w31," (1.2) max ratio (<=1):",w32)
# adversarial: Theorem 6(b), Corollary 7: optimise over p for sets E close to [T-d,T]
from scipy.optimize import minimize
def ob(v,mode):
    d=0.35; l=v[0]; cc=np.array([v[1]+1j*v[2],v[3]+1j*v[4]]); s0=min(max(v[5],0),1-d); E=[(s0,s0+d)]
    p=lambda s: cc[0]+cc[1]*np.exp(1j*l*s); g=np.linspace(0,1,801); M=np.max(abs(p(g)))
    if mode==0: return -M**2*Psi(2,1,d)/integ(lambda s: abs(p(s))**2,*E[0])
    return -M/((2/d-1)*np.max(abs(p(np.linspace(s0,s0+d,801)))))
for mode in (0,1):
    best=0
    for t in range(30):
        r=minimize(ob,np.concatenate([[rng.uniform(0.05,8)],rng.normal(size=4),[rng.random()]]),args=(mode,),method="Nelder-Mead",options=dict(maxiter=1500)); best=max(best,-r.fun)
    print("adversarial search n=2,",["Theorem 6(b)","Corollary 7"][mode],"best ratio:",best)
