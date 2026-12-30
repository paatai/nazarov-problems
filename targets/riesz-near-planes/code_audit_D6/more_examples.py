# Curated by Paata Ivanisvili
# Further examples; (2.1) for the factor is tested by multistart maximization only (not validated).
import numpy as np
from math import *
from itertools import combinations
from scipy.special import erf, gammaln
from scipy.optimize import brentq, minimize
from codes import funs, L, DL, h
from scan_d import lC
Ph=lambda u:0.5*(1+erf(u/sqrt(2)))
def setup(a): b=brentq(lambda u:h(u)-h(a),1,12); return b,Ph(b)-Ph(a)
def pm(z,t,a,b):
    r=np.sqrt(2*t); return 0.5*(erf((b-z)/r)-erf((a-z)/r)),0.5*(erf((b+z)/r)-erf((a+z)/r))
class Ex:
    def __init__(s,a,k,n2,kind,par):   # kind 'orth': par=p planes, parity 1 ; kind 'sub': par=m1, parity 0
        s.a,s.k,s.n2,s.kind,s.par=a,k,n2,kind,par; s.b,s.g=setup(a)
        s.N=(par*2**(k-1) if kind=='orth' else exp(lC(par,k))*2**k); s.F0=s.N*s.g**k
        S,D,Sm,Dm,So,Do=funs(a,s.b); eta=1/s.F0; P=S+Sm;Q=S-Sm;DP=D+Dm;DQ=D-Dm;B=2*So;DB=2*Do
        if kind=='orth':
            w=0.5*(P**k+Q**k)+(par-1)*0.5*B**k; M=0.5*k*(DP*P**(k-1)+DQ*Q**(k-1))+(par-1)*0.5*k*DB*B**(k-1)
        else:
            w=P**k;M=k*DP*P**(k-1)
            for j in range(max(0,2*k-par),k):
                c=exp(lC(k,j)+lC(par-k,k-j)); w=w+c*P**j*B**(k-j); M=M+c*((j*DP*P**(j-1)*B**(k-j) if j else 0)+(k-j)*DB*P**j*B**(k-j-1))
        s.T=n2*np.sum(eta*M*(eta*w)**(n2-1))*DL
    def F(s,z,t):
        p,m=pm(z,t,s.a,s.b)
        if s.kind=='orth':
            p0=pm(np.zeros(1),t,s.a,s.b)[0][0]
            return 0.5*(np.prod(p+m)+np.prod(p-m))+(s.par-1)*2**(s.k-1)*p0**s.k*exp(-z @ z/(2*t))
        al=p+m; be=np.exp(-z*z/(2*t)); return sum(np.prod(al[list(I)])*np.prod(np.delete(be,list(I))) for I in combinations(range(s.par),s.k))
    def sup(s,n=400,seed=0):
        rng=np.random.default_rng(seed); dim=s.k if s.kind=='orth' else s.par; best=(0,None)
        for i in range(n):
            z=rng.uniform(0,2.2,dim)*(rng.random(dim)<rng.uniform(0.2,1)); l=rng.uniform(-6,1.5)
            f=lambda v:-s.F(v[:-1],exp(min(max(v[-1],-7),6)))+100*max(0,-6-v[-1])**2
            r=minimize(f,np.append(z,l),method='L-BFGS-B'); 
            if -r.fun>best[0]: best=(-r.fun,r.x)
        return best
if __name__=="__main__":
    for name,k,n2,kind,par,aa in (('(24,72)',4,6,'orth',3,(0.106,0.103,0.10,0.095)),('(28,84)',4,7,'orth',3,(0.106,0.10)),('(20,100)',5,4,'orth',5,(0.180,0.178)),('(60,75)',4,15,'sub',5,(0.344,0.342,0.34))):
        for a in aa:
            e=Ex(a,k,n2,kind,par); s_=e.sup()
            print(name,'a %.3f b %.4f F0 %.5f T %.5f | sup F found %.6f at z=%s log t=%.3f'%(a,e.b,e.F0,e.T,s_[0],np.round(s_[1][:-1],3),s_[1][-1]),flush=True)
