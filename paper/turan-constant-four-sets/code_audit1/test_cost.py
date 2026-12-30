# Curated by Paata Ivanisvili
# Tests (floating point) of Lemma 2.3 (b), Lemma 2.2 (b), Lemma 3.3 and of the function beta of the paper turan-constant-four-sets.
import numpy as np
from scipy.integrate import quad
rng=np.random.default_rng(11)
beta=lambda d: quad(lambda v:-np.log(np.sin(np.pi*v/2)),0,d,limit=200)[0]/d
print('beta(1)-log2 = %.1e;  max of beta(d)-log(2/d) on a grid = %.1e;  cot(pi d/4) <= e^beta: %s'%(beta(1)-np.log(2),max(beta(d)-np.log(2/d) for d in np.linspace(.01,1,100)),all(1/np.tan(np.pi*d/4)<=np.exp(beta(d))+1e-9 for d in np.linspace(.01,1,100))))
def cost(mu,c,d,G=200001):                      # supremum of I over w for given Q: mean of the largest values on a set of measure d
    t=(np.arange(G)+.5)/G; mu=np.sort(mu); S=mu[-1]-mu[0]; Q=np.zeros(G,complex); D=np.zeros(G,complex)
    for a,b in zip(mu-mu[0],c): e=b*np.exp(1j*a*t); Q+=e; D+=1j*a*e
    v=np.sort(np.log(2*np.abs(D)/(S*np.abs(Q))))[::-1]; k=int(d*G); return v[:k].mean()
worst={}
for trial in range(400):
    m=int(rng.integers(1,9)); ratio=float(rng.choice([30,100,400,1500])); S=ratio*m; kind=trial%4
    if kind==0: mu=np.concatenate([[0,S],rng.uniform(0,S,m-1)])
    elif kind==1: mu=np.concatenate([[0,S],rng.uniform(0,S/50,m-1)])                       # cluster at 0
    elif kind==2: mu=S*np.arange(m+1)/m                                                     # progression
    else: mu=np.concatenate([[0,S],S-rng.uniform(0,5,m-1)])                                 # cluster at S
    if kind==2:                                                                             # zeros on or near the unit circle
        z=np.exp(1j*rng.uniform(0,2*np.pi,m))*(1+rng.choice([0,1e-3,.1])*rng.normal(size=m)); c=np.poly(z)[::-1]
    else: c=(rng.normal(size=m+1)+1j*rng.normal(size=m+1))*np.exp(rng.normal(size=m+1)*rng.choice([0,3]))
    for d in (.02,.1,.3,.6,1.):
        x=cost(mu,c,d)-beta(d); worst[(ratio,d)]=max(worst.get((ratio,d),-9),x)
for r in (30,100,400,1500): print('S/m=%5d: largest excess of the cost over beta(d), d=.02,.1,.3,.6,1:'%r,' '.join('%.4f'%worst[(r,d)] for d in (.02,.1,.3,.6,1.)))
def kk(z): return np.log(abs(z))-quad(lambda t:np.log(abs(t-z)),0,1,points=[min(1,max(0,z.real))],limit=200)[0]
mx=max(quad(lambda u:max(kk(np.exp(u)*np.exp(1j*p)),0),-3,5,limit=300)[0] for p in np.linspace(0,np.pi,13)); print('Lemma 3.3: largest integral %.3f (bound 4)'%mx)
