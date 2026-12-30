# Curated by Paata Ivanisvili
# third report: K = four-corner Cantor set of ratio q (2^m x 2^m points at level m). L from the inverse of the log matrix (point charges with regularised self potential), A = -L^{1+s}.
# (1) sign of the off-diagonal entries of -L^{1+s}; (2) exact identity A f_X(z) = -2 pi j_s(z,X); (3) total cost of the strategy for several orders
import numpy as np, sys
from strategy_test import total_cost
def cantor(q,m):
    P=np.array([0j]); l=1.0
    for g in range(m): st=l*(1-q); P=np.concatenate([P+a*st+1j*b*st for a in (0,1) for b in (0,1)]); l*=q
    return P,l
def gen(q,m,s,c0=0.04):
    P,l=cantor(q,m); n=len(P); D=np.abs(P[:,None]-P[None,:]); eps=c0*(D+9*np.eye(n)).min(); M=np.log(D+eps*np.eye(n)); Mi=np.linalg.inv(M); one=np.ones(n); w=Mi @ one; mu=w/w.sum()
    A0=2*np.pi*(Mi-np.outer(w,w)/w.sum())            # charge on j of the extension of the function e_i ; symmetric, row sums 0
    L=-A0/mu[:,None]; S=-A0/np.sqrt(np.outer(mu,mu)); lam,U=np.linalg.eigh((S+S.T)/2); lam=np.where(lam<1e-10*lam.max(),0,lam)
    def fun(a): return (U*lam**a) @ U.T*np.sqrt(mu)[None,:]/np.sqrt(mu)[:,None]     # matrix of L^a acting on functions
    return P,mu,M,A0,L,fun
if __name__=="__main__":
    for q in (0.2,0.33,0.45):
        for m in (3,4):
            P,mu,M,A0,L,fun=gen(q,m,0); n=len(P); off=~np.eye(n,dtype=bool); out=[]
            for s in (0.01,0.02,0.05,0.1,0.2,0.4):
                B=-fun(1+s); J=B/mu[None,:]; js=-fun(s); err=np.max(np.abs((B @ M-2*np.pi*(-js)/mu[None,:]*1.0)[off])/np.abs(2*np.pi*js/mu[None,:])[off])
                out.append('s=%.1f: min offdiag %s, identity err %.1e'%(s,'>0' if J[off].min()>0 else '%.1e (neg. fraction %.3f)'%(J[off].min(),np.mean(J[off]<0)),err))
            print('ratio %.2f n=%d min j>0: %s | %s'%(q,n,(A0[off].min()>0),'; '.join(out)),flush=True)
    for q,s in ((0.2,0.05),(0.33,0.05),(0.45,0.05),(0.33,0.01)):
        for m in (2,3,4):
            P,mu,M,A0,L,fun=gen(q,m,0); n=len(P); Q=-fun(1+s); rng=np.random.default_rng(0); y=int(rng.integers(n)); oth=np.array([i for i in range(n) if i!=y]); r=np.abs(P[oth]-P[y]); res=[]
            for nm,sq in {'random':rng.permutation(oth),'near first':oth[np.argsort(r)],'far first':oth[np.argsort(-r)],'lexicographic':oth}.items():
                t=total_cost(P,Q,y,list(sq)); res.append('%s %.2f/%.2f'%(nm,t[0],t[1]))
            print('ratio %.2f s=%.2f level %d n=%d min rate %.1e log(1/delta)=%.2f : %s'%(q,s,m,n,(Q/mu[None,:])[~np.eye(n,dtype=bool)].min(),-np.log((np.abs(P[:,None]-P[None,:])+9*np.eye(n)).min()),'; '.join(res)),flush=True)
