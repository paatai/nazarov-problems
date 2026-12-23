# Curated by Paata Ivanisvili
# Numerics only (guide, not a claim). N131: largest concentration of functions with spectrum in S (|S| = 1) on a set E of measure T,
# E optimised over all grid sets by alternating maximisation; prints -log(leakage outside E). S = one interval, or two of length 1/2 with gap g.
# numerics only: sup over E (|E|=a) of lambda_max(P_Sigma P_E P_Sigma), Sigma = union of intervals of total length 1, by alternating maximisation
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
def freq(ivs,n):
    x,w=leggauss(n); X=[];W=[]
    for l,r in ivs: X.append((l+r)/2+(r-l)/2*x); W.append((r-l)/2*w)
    return np.concatenate(X),np.concatenate(W)
def best(ivs,a,seeds=6,n=40,rng=np.random.default_rng(0)):
    xi,w=freq(ivs,n); span=max(r for l,r in ivs)-min(l for l,r in ivs); dt=1/(16*max(span,1)); L=6*a+12; t=np.arange(-L/2,L/2,dt); k=int(round(a/dt))
    G=np.exp(2j*np.pi*np.outer(t,xi))*np.sqrt(w)      # f(t)=sum G c, ||f||=||c||
    res=[]
    for sd in range(seeds):
        if sd==0: E=np.argsort(abs(t))[:k]
        elif sd==1: E=np.argsort(-np.cos(2*np.pi*span*t)*np.exp(-(t/(a+1))**2))[:k]
        else: E=rng.choice(len(t),k,replace=False,p=np.exp(-(t/(1.5*a))**2)/np.exp(-(t/(1.5*a))**2).sum())
        last=-1
        for it in range(200):
            H=(G[E].conj().T@G[E])*dt; ev,V=np.linalg.eigh(H); lam=ev[-1]; f=abs(G@V[:,-1])**2; E=np.argsort(-f)[:k]
            if lam-last<1e-13: break
            last=lam
        # exact leakage = int over complement of E (quadrature over |t|<=L/2 plus far tail)
        v=V[:,-1]; ft=abs(G@v)**2; mask=np.ones(len(t),bool); mask[E]=False; leak=ft[mask].sum()*dt+max(0,1-ft.sum()*dt)
        res.append((leak,sd,len(np.flatnonzero(np.diff(np.sort(E))>1))+1))
    return min(res)
if __name__=="__main__":
    for T in [1,2,3,4,5]:
        base=best([(0,1)],T); line="T=%d interval: -log leak=%.3f (comp %d)"%(T,-np.log(base[0]),base[2])
        for g in [0.05,0.25,0.5,1.0,2.0]:
            r=best([(0,.5),(.5+g,1+g)],T); line+=" | g=%.2f: %.3f (%d)"%(g,-np.log(r[0]),r[2])
        print(line,flush=True)
