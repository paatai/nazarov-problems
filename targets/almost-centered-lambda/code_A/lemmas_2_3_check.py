# Curated by Paata Ivanisvili
# Evidence only (N029, constructor_A7.md): Lemma 2 (peaks) and Lemma 3 (exchange) for superharmonic f (g=0), n=3,4,5.
# f = sum_i mu_i max(|x-y_i|,a_i)^{2-n}, poles y_i random; averages by Newton's theorem; x=0, D=1 (Lemma 2), d=1 (Lemma 3).
# Lemma 2: LHS / (eps^2 A_1 f(0)) must stay bounded for eps->0. For one pole at distance t<3 its limit is |S^{n-1}|(n-2)/(2(n+2)) / A_1(|.-y|^{2-n})(0), at most limit(n) below.
# Lemma 3: A_{2d}f(0) / ((t/d)^{n-2} sum_y (own part of y)) must stay bounded below; the own part is replaced by an upper bound.
import math
import numpy as np
rng=np.random.default_rng(5)
def mean_pole(n,dist,r,a,m=160):      # mean over B(z,r), |z-y|=dist, of max(|.-y|,a)^{2-n}
    th=np.linspace(0,np.pi,m); w=np.sin(th)**(n-2); w/=w.sum()
    d=np.sqrt(np.maximum(dist[:,None]**2+a*a-2*dist[:,None]*a*np.cos(th),0)); r=r[:,None]
    return (np.where(d>=r,np.maximum(d,1e-300)**(2-n),r**(2.-n)*(n/2-(n-2)/2*(d/r)**2))*w).sum(1)
sphere=lambda n:2*math.pi**(n/2)/math.gamma(n/2)
limit=lambda n:sphere(n)*(n-2)/(2*(n+2))*3**(n-2)
def lemma2(n,trials,eps):
    out=[]
    for _ in range(trials):
        m=rng.integers(1,8); y=rng.normal(size=(m,n)); y*=(rng.uniform(0,6,m)/np.linalg.norm(y,axis=1))[:,None]
        mu=10**rng.uniform(-3,0,m); a=10**rng.uniform(-3,-.3,m); q=2*rng.normal(size=(3,n)); floor=10**rng.uniform(-2,0); lhs=0
        for i in range(m):
            K=6000; lo,hi=1e-4,4.; r=np.exp(rng.uniform(math.log(lo),math.log(hi),K)); u=rng.normal(size=(K,n)); z=y[i]+(r/np.linalg.norm(u,axis=1))[:,None]*u
            delta=np.maximum(np.linalg.norm(z[:,None]-q[None],axis=2).min(1),floor)
            v=np.maximum(r,a[i])**(2.-n)-mean_pole(n,r,eps*delta,a[i])
            lhs+=mu[i]*(np.maximum(v,0)/delta**2*(np.linalg.norm(z,axis=1)<3)*r**n).mean()*sphere(n)*math.log(hi/lo)
        out.append(lhs/(eps**2*sum(mu[i]*mean_pole(n,np.linalg.norm(y[i:i+1],axis=1),np.ones(1),a[i])[0] for i in range(m))))
    return max(out)
def lemma3(n,trials,Lam):
    L=2*Lam+1; best=math.inf
    for _ in range(trials):
        t=10**rng.uniform(-2.5,0)/(4*L); Y=[]
        for _ in range(4000):
            v=rng.normal(size=n); v*=rng.uniform()**(1/n)/np.linalg.norm(v)
            if all(np.linalg.norm(v-w)>=2*L*t for w in Y): Y.append(v)
            if len(Y)==60: break
        Y=np.array(Y); mu=10**rng.uniform(-2,0,len(Y)); a=t*10**rng.uniform(-2,0)
        own=mean_pole(n,np.zeros(1),np.array([t]),a)[0]-(L*t)**(2.-n)
        best=min(best,(mu*mean_pole(n,np.linalg.norm(Y,axis=1),np.full(len(Y),2.),a)).sum()/(t**(n-2)*own*mu.sum()))
    return best
for n in (3,4,5):
    print("n=%d  Lemma 2: max ratio %s for eps=0.5, 0.1, 0.02 (limit value for one pole %.1f);  Lemma 3: min ratio %s for Lambda=1, 3, 10"%(n,", ".join("%.1f"%lemma2(n,40,e) for e in (.5,.1,.02)),limit(n),", ".join("%.2f"%lemma3(n,40,l) for l in (1,3,10))),flush=True)
