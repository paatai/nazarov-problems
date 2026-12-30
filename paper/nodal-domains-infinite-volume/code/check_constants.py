# Curated by Paata Ivanisvili
# Elementary checks for paper/nodal-domains-infinite-volume (evidence only; no proof depends on this file).
import numpy as np
from fractions import Fraction as Fr
from math import factorial, sqrt, log
rng=np.random.default_rng(93)
# Lemma 3.3: Phi <= -1 on the boundary of [-1,1]x[-1/2,1/2]^d, Phi(0,0)=1; the number b with Phi >= 1/2
for d in (1,2,3,5):
    Phi=lambda s,u: np.cos(2*np.pi*u).sum(-1)-(d-1)-(d+2)*s**2
    u=rng.uniform(-.5,.5,(200000,d)); s=rng.uniform(-1,1,200000)
    side=u.copy(); side[np.arange(200000),rng.integers(0,d,200000)]=.5
    b=0.99*min(sqrt(1/(4*(d+2))),np.arccos(1-1/(4*d))/(2*np.pi))
    g=rng.uniform(-b,b,(200000,d)); t=rng.uniform(-b,b,200000)
    print('d',d,'max on |s|=1:',round(Phi(np.ones(200000),u).max(),3),' max on the sides:',round(Phi(s,side).max(),6),' b=%.3f'%b,'min on the box b:',round(Phi(t,g).min(),3))
# Lemma 5.3 and 5.4: exact arithmetic
tau=Fr(1,48); assert 4*tau/(1-8*tau)==Fr(1,10); assert Fr(1,48**49)<=Fr(1,16**9)
n0=next(n for n in range(2,10**5) if all(2*log(k+2)-k/4*log(2)<=log(.5)-49*log(48) for k in range(n,n+200)))
print('Lemma 5.4: (n+2)^2 2^(-n/4) <= pi*/2 for n >=',n0)
# Section 8: covariance of psi, variances, and the two kinds of lines
k=lambda s,y: np.exp(-s**2)*(1+.25*np.cos(y)); kp=lambda a,b:k((a-b)/sqrt(2),(a+b)/sqrt(2))
x=np.linspace(-40,40,1601); A,B=np.meshgrid(x,x); print('min k_psi =',kp(A,B).min(),'>= 0;  sup |k_psi(t,c)|, |c|<=3, |t|>=12:',max(np.abs(kp(x[abs(x)>=12],c)).max() for c in np.linspace(-3,3,61)))
h=1e-4; print('variances:',k(0,0),-(k(h,0)-2*k(0,0)+k(-h,0))/h**2,-(k(0,h)-2*k(0,0)+k(0,-h))/h**2,'(5/4, 5/2, 1/4)')
g=rng.standard_normal((3,10**6)); q=.5*np.hypot(g[1],g[2]); print('P(F_0(s,.)>0 on a whole line) ~',(g[0]>q).mean(),'  P(<0) ~',(-g[0]>q).mean())
# one sample of F_0 on [-S,S]: number of sign changes between positive and negative lines (each gives an unbounded nodal line)
S=12; s=np.linspace(-S,S,4801); N=2200
from scipy.special import gammaln
nn=np.arange(N); sg=np.sign(s)[:,None]**nn
W=sg*np.exp(-s[:,None]**2+nn*np.log(np.maximum(np.sqrt(2)*abs(s[:,None]),1e-300))-.5*gammaln(nn+1)); W[abs(s)<1e-12]=0; W[abs(s)<1e-12,0]=1
G=W @ rng.standard_normal((N,3)); q=.5*np.hypot(G[:,1],G[:,2]); st=np.where(G[:,0]>q,1,np.where(-G[:,0]>q,-1,0)); st=st[st!=0]
print('sample variance of the process (should be near 1):',G.var().round(2),'; alternations positive line / negative line on [-12,12]:',int((st[1:]!=st[:-1]).sum()))
