r"""Curated by Paata Ivanisvili.  Numerics for NOTE_one_frequency.md (laguerre-gaps, N134); evidence only.
sigma_k = sum_{j<k} (1-j/k) d_j zeta^j, d = coefficients of delta_{t mubar}; hill climbing for the maximum of
R = int |sigma_k|^2 dmubar / sum_{j<k}|d_j|^2 over atoms (mubar) and t, for fixed k >= 3, and a check of the identity (3)."""
import numpy as np, time
from mpmath import mp, mpf, mpc
rng=np.random.default_rng(11)
def dh(th,w,t,k):
    q=np.arange(1,k+1); mu=(w[None,:]*np.exp(-1j*np.outer(q,th))).sum(1); d=np.zeros(k+1,np.clongdouble); d[0]=1; a=(-2*t*q*mu).astype(np.clongdouble)
    for m in range(1,k+1): d[m]=np.dot(a[:m],d[m-1::-1][:m])/m
    return d
def R(th,w,t,k):
    d=dh(th,w,t,k); j=np.arange(k); v=np.exp(1j*np.outer(th,j))@(d[:k]*(1-j/k)); return float(np.sum(w*np.abs(v)**2)/np.sum(np.abs(d[:k])**2))
for (k0,k1,tm,T) in ((3,8,10,35),(8,20,20,35),(20,40,20,35)):
    t0=time.time(); tops=[]
    while time.time()-t0<T:
        na=int(rng.integers(1,6)); k=int(rng.integers(k0,k1+1)); th=rng.uniform(0,6.283,na); lw=rng.normal(0,1,na); t=rng.uniform(.5,tm); st=.5
        f=lambda th,lw,t: R(th,np.exp(lw-lw.max())/np.exp(lw-lw.max()).sum(),t,k); cur=f(th,lw,t)
        for it in range(600):
            th2=th+st*rng.normal(0,1,na)*(rng.random(na)<.6); lw2=lw+st*rng.normal(0,1,na)*(rng.random(na)<.6); t2=min(tm,max(.5,t+3*st*rng.normal()))
            v=f(th2,lw2,t2)
            if v>cur: th,lw,t,cur=th2,lw2,t2,v; st=min(1,st*1.3)
            else: st=max(1e-4,st*.97)
        w=np.exp(lw-lw.max()); w/=w.sum(); tops.append((round(cur,6),k,round(t,3),np.round((th-th[0])%6.283185,3).tolist(),np.round(w,3).tolist()))
    tops.sort(key=lambda s:-s[0]); print('k in',(k0,k1),'0.5<=t<=',tm,'climbs',len(tops),'largest R:'); [print('   ',s) for s in tops[:3]]
e=0
for _ in range(20):
    na=4; k=int(rng.integers(3,15)); th=rng.uniform(0,6.283,na); w=rng.random(na); w/=w.sum(); t=rng.uniform(.3,5); h=1e-5
    d=dh(th,w,t,k); x=np.abs(d)**2; dx=(np.abs(dh(th,w,t+h,k))**2-np.abs(dh(th,w,t-h,k))**2)/(2*h); j=np.arange(1,k)
    lhs=k*k*np.sum(x[:k])*(1-R(th,w,t,k)); rhs=np.sum((2*k*j-j*j+(k-j)*j/t)*x[1:k])+.5*np.sum((k-j)**2*dx[1:k]); e=max(e,abs(lhs-rhs)/(k*k*np.sum(x[:k])))
print('identity (3), max relative error:',float(e))
