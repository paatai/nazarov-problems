# Numerical test of the optional Theorem (whole segments give nothing to first order) for four measures on the line.
# Model: d_j=(1/2)(1-delta/2)^j, gaps I_1..I_k, I_0, I'_k..I'_1 with |I_j|=|I'_j|=d_{j-1}-d_j, |I_0|=2d_k, distances 1;
# C=K minus x0+eps*G, B=x0+eps*(all gaps except I_0), x0 = median.  Checked: |B cap [x,T(x)]| <= delta|x-T(x)| for x in C.
import numpy as np
from scipy import stats
def model(delta,k):
    d=[.5*(1-delta/2)**j for j in range(k+1)]
    L=[d[j-1]-d[j] for j in range(1,k+1)]+[2*d[k]]+[d[j-1]-d[j] for j in range(k,0,-1)]
    full=[True]*k+[False]+[True]*k; pos=0; G=[]
    for l in L: G.append((pos,pos+l)); pos+=l+1
    m=(G[k][0]+G[k][1])/2; G=[(a-m,b-m) for a,b in G]
    return G,[g for g,f in zip(G,full) if f]
def cum(iv,x):   # length of the union of the intervals iv to the left of x
    return sum(np.clip(x-a,0,b-a) for a,b in iv)
def test(name,mu,delta,k,eps):
    x0=mu.median(); G,B=model(delta,k); G=[(x0+eps*a,x0+eps*b) for a,b in G]; B=[(x0+eps*a,x0+eps*b) for a,b in B]
    lo,hi=mu.support(); assert G[0][0]>lo and G[-1][1]<hi
    mass=lambda iv:sum(mu.cdf(b)-mu.cdf(a) for a,b in iv)
    s=1-mass(G)
    R=(G[-1][1]-G[0][0])
    x=np.concatenate([np.linspace(G[0][0]-R,G[-1][1]+R,400001),[g for iv in G for g in iv],mu.ppf(np.linspace(1e-6,1-1e-6,20001))]); x=x[(x>lo)&(x<hi)]
    inG=np.zeros(len(x),bool)
    for a,b in G: inG|=(x>a)&(x<b)
    x=np.sort(x[~inG])
    F=mu.cdf(x)-sum(mu.cdf(np.clip(x,a,b))-mu.cdf(a) for a,b in G)
    T=mu.ppf(np.clip(F/s,0,1))
    inB=np.abs(cum(B,T)-cum(B,x)); worst=(inB-delta*np.abs(T-x)).max()
    print('%-22s delta=%.2f k=%2d eps=%.0e: 1-mu(C)=%.2e  (1-mu(A))/(1-mu(C))=%.4f (limit %.4f)  max(|B cap [x,T x]|-delta|x-T x|)/eps=%+.1e'%(name,delta,k,eps,1-s,mass(B)/(1-s),1-(1-delta/2)**k,worst/eps))
for delta,k in ((.5,8),(.1,40)):
    for name,mu,e in (('uniform (kappa=1)',stats.uniform(),1e-4),('exponential (kappa=0)',stats.expon(),1e-4),('tail (1+x)^-1, k=-1',stats.pareto(1.0),1e-4),('tail (1-x/2)^2, k=1/2',stats.beta(1,2),1e-4)):
        test(name,mu,delta,k,e)
# two gaps, uniform distribution, explicit
for delta,s in ((.5,.5),(.5,.99),(.1,.9)):
    a=s*s; b=a/(1-delta*(1-s)); c=s+b-a; B=[(a,b),(1-delta*(1-c),1)]
    x=np.concatenate([np.linspace(0,a,200001)[1:],np.linspace(b,c,200001)]); T=(x-cum([(a,b)],x))/s
    print('two gaps, uniform: delta=%.1f s=%.2f  (1-mu(A))/(delta(1-s)) = %.4f = 1+(1-delta)b = %.4f ; max(|B cap|-delta|x-T|) = %.1e'%(delta,s,cum(B,1.)/(delta*(1-s)),1+(1-delta)*b,(np.abs(cum(B,T)-cum(B,x))-delta*np.abs(T-x)).max()))
