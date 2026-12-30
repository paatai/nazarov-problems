# Curated by Paata Ivanisvili
# Independent checks for the audit of paper/coefficient-problem-corrections. Evidence only.
import numpy as np, math
rng=np.random.default_rng(7)
# (1) Lemma 2.2 with a nearly worst opponent: zeta concentrated where psi''=1/(2 eta^2), or against beta, or mixtures
def phi(t,e): t=np.abs(t); r=1/(1+2*e*e); return np.where(t<=r,r/2-t*t/2,np.where(t<=1,(1-t)**2/(4*e*e),0.))
worst=-9
for tr in range(20000):
    e=10**rng.uniform(-2.5,math.log10(1/8)); r=1/(1+2*e*e); n=rng.integers(2,40); mu=rng.random(n); mu/=mu.sum()
    x=np.where(rng.random(n)<rng.random(),rng.random(n)*r*(1-e*e),r+(1-r)*rng.random(n)*rng.choice([.1,1.,2.])); B=x<(1-e*e)*r
    b=np.where(B,r-x,0.); nb=math.sqrt((mu*b*b).sum())
    if nb==0: continue
    th=rng.random(); z=np.zeros(n); k=np.flatnonzero(~B); 
    if len(k): i=rng.choice(k); z[i]=math.sqrt(th/mu[i])*e*nb
    else: th=0
    z=z-b*e*math.sqrt(1-th); w=np.maximum(b+z,0)
    d=(mu*(.5*(phi(x+w,e)+phi(x-w,e))-phi(x,e))).sum()/nb**2; worst=max(worst,d)
print('(1) max of (mean-P)/|beta|^2 =',worst,' must be <= -1/8')
# (2) Section 3.4: gain on Q_k, and the budget
bad=9
for lam in (1/120,1e-3,1e-5):
    y=np.linspace(math.sqrt(1-lam),1+lam,200001)[:-1]; f=lambda t:np.maximum(0,1-t*t)
    bad=min(bad,((.5*(f(y+2*lam)+f(y-2*lam))-f(y))/lam).min())
print('(2) min gain/lambda =',bad,' must be >= 3/4;  budget:',30/9000*30,'+',2*1.01*12/30,'<= 1')
# (3) constants
print('(3) 6/ln1.5 =',6/math.log(1.5),'<15;  13.2/ln1.5 =',13.2/math.log(1.5),'<33;  80*sqrt2 =',80*2**.5,'<120;  theta/eta^2 >=',(1/30)*(1-1/240)/math.log(2),'>= 1/21 =',1/21,'; (1/4-e^-2)e^5 =',(.25-math.exp(-2))*math.exp(5))
# (4) Section 5: number of vectors
def logstar(L):    # L = ln m
    n=1; 
    while L>1: L=math.log(L); n+=1
    return n
for kap in (1,1e-3,1e-12):
    s=20+12*math.log(2)+4*math.log(1/kap); seq=[s]
    for i in range(2,6):
        ex=s/2+math.log(kap)-i*math.log(2)
        if ex>700: seq.append(math.inf); break
        s=s-1+math.exp(ex); seq.append(s)
    out=[]
    for lnm in (.7,3,50,1e4,1e30,1e300):
        k=next(i+1 for i,v in enumerate(seq) if v>lnm+math.log(2)); out.append((lnm,k,logstar(lnm)+1)); assert k<=logstar(lnm)+1
    print('(4) kappa',kap,'(ln m, k, log*+1):',out)
# (5) d is supermultiplicative: polytopes, random b (upper estimates of d by local search)
def dest(V,it=4000):
    m=V.shape[1]; best=9
    for _ in range(12):
        b=np.abs(rng.normal(size=m)); b/=np.linalg.norm(b); v=(np.abs(V) @ b).max()
        for t in range(it//12):
            c=np.abs(b+rng.normal(size=m)*.3*.98**t); c/=np.linalg.norm(c); u=(np.abs(V) @ c).max()
            if u<v: b,v=c,u
        best=min(best,v)
    return best
mn=9
for tr in range(20):
    V1=rng.normal(size=(5,2)); V1/=np.linalg.norm(V1,axis=1)[:,None]; V2=rng.normal(size=(5,2)); V2/=np.linalg.norm(V2,axis=1)[:,None]
    W=np.array([np.outer(u,[1,1])*np.array([a,b]) for u in V1 for a in V2 for b in V2]).reshape(-1,4)
    mn=min(mn,dest(W)-dest(V1)*dest(V2))
print('(5) min of d(V1oV2)-d(V1)d(V2) over 20 examples:',mn)
