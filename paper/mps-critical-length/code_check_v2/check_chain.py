# Numerical test of Section 9.1 of the draft (evidence only): the function Phi of Lemma 9.3, its size (Lemma 9.4),
# and the functions T_k of Proposition 9.5 for chains of lattice runs. kappa = 1.
import numpy as np, sys
from scipy.special import gammaln
rng=np.random.default_rng(1)
rho=2**0.25
def loggam(x): return gammaln(x)            # log|Gamma|, x real
def junctions(p,first,k):
    """p: positive junctions p_2..p_s with g_i; first: a point of the first run; returns q (increasing) and g"""
    ps=[a for a,_ in p]; gs=[g for _,g in p]
    t=[]
    for a,g in p: t+= [(a/rho,-(1-g)/2),(a*rho,-(1-g)/2)]
    for h in (0,1):
        lo,hi=rho**h*2.0**k,rho**(h+1)*2.0**k
        if not any(lo<=x<hi for x,_ in t): tau=lo; break
    else: raise ValueError
    t+=[(tau*rho**(l/9),-0.25) for l in range(1,9)]
    t.sort()
    neg=[]; right=(p[0][0]-p[0][1]) if p else first    # next zero to the right must lie in the same coset as -t'
    for x,s in t:
        # -t' in right+Z, t' in [x,x+1)
        tt=-right-np.floor(-right-x) if False else None
        f=(-right-x)%1.0; tt=x+f
        neg.append((-tt,1-s)); right=-tt-(1-s)
    q=[a for a,_ in reversed(neg)]+ps; g=[b for _,b in reversed(neg)]+gs
    return np.array(q),np.array(g)
def zeros(q,g,lo,hi):
    out=[]
    z=q[0]-g[0]-np.arange(0,max(1,int(q[0]-g[0]-lo)+2)); out+=list(z[z>=lo])
    for i in range(len(q)-1):
        m=int(round(q[i+1]-g[i+1]-q[i])); assert m>=0 and abs(q[i+1]-g[i+1]-q[i]-m)<1e-6,(i,q[i+1]-g[i+1]-q[i])
        assert q[i+1]-q[i]>=1
        z=q[i]+np.arange(m+1); out+=list(z[(z>=lo)&(z<=hi)])
    z=q[-1]+np.arange(0,max(1,int(hi-q[-1])+2)); out+=list(z[z<=hi])
    return np.sort(np.array(out))
def logPhi(y,q,g):
    """log|Phi(y)| by formula (9.5): sine, quotients on the left and on the right"""
    y=np.asarray(y,float); s=1-g; L=np.zeros_like(y)
    m=np.searchsorted(q,y,side='left')       # number of q_i<y
    n=len(q)
    z0=np.where(m<n,(q-g)[np.minimum(m,n-1)],q[-1])
    for i in range(n):
        left=(i<m); w=np.abs(y-q[i])
        with np.errstate(all='ignore'):
            a=loggam(w+1)-loggam(w+g[i]); b=loggam(w+s[i])-loggam(w)
        near=(i==m)&(w<1)
        L+=np.where(left,a,np.where(near,0,b))
    i=np.minimum(m,n-1); w=q[i]-y; near=(m<n)&(w<1)
    with np.errstate(all='ignore'):
        sn=np.log(np.abs(np.sin(np.pi*(y-z0)))/np.pi)
        gi=g[i]; c=np.log(np.abs(w*(gi-w)))-loggam(1+np.where(near,w,1.0))-loggam(1+np.where(near,gi-w,1.0))
    return L+np.where(near,c,sn)
def direct(y,q,g):
    Z=zeros(q,g,q[0],q[-1]-1e-9); Z=Z[(Z>=q[0]-1e-9)&(Z<q[-1]-1e-9)]
    return np.sum(np.log(np.abs(y[:,None]-Z[None,:])),1)-loggam(y-q[0]+g[0])-loggam(q[-1]-y)
def dw(y,q,g):
    D=np.abs(y[:,None]-q[None,:]); i=D.argmin(1); d=1+np.minimum(np.abs(y),D[np.arange(len(y)),i]); s=(1-g)[i]
    return d,(d/(1+np.abs(y)))**s
def dist(y,Z):
    i=np.clip(np.searchsorted(Z,y),1,len(Z)-1); return np.minimum(np.abs(y-Z[i-1]),np.abs(y-Z[i]))
def sign(y,Z): return np.where((len(Z)-np.searchsorted(Z,y))%2==0,1.0,-1.0)
if __name__=='__main__':
    # Lemma 9.3: closed formula against the definition
    q=np.array([-9.5,-4.25,2.0,7.75]); g=np.array([1.25,1.25,.75+.5,.75]); 
    q[1]=q[0]+5+g[1]; q[2]=q[1]+6+g[2]; q[3]=q[2]+4+g[3]
    y=rng.uniform(-25,25,4000); e=np.abs(logPhi(y,q,g)-direct(y,q,g)); print('Lemma 9.3, formula (9.5) against the definition: max error %.1e'%e.max())
