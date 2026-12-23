r"""Curated by Paata Ivanisvili.  Hill climbing for constructor_A2.md, Section 5 (laguerre-gaps, N134); evidence only.
Maximizes log(dist_tau(C_k,span C_J)/dist_{tau+ell}(C_k,span C_J)) over atoms (angles th, weights), tau <= taumax and index sets
I = {k-i : i<k, i not in J}, 0 in J.  By duality dist_t = 1/dist(1, span{x_i(t) : i in I}), x_m = sum_{i<=m} conj(phi_{m-i}) z^i.
Usage: seed seconds taumax kmin kmax atoms_min atoms_max ell"""
import numpy as np, sys, time
rng=np.random.default_rng(int(sys.argv[1])); T=float(sys.argv[2]); Mmax=float(sys.argv[3]); kmin=int(sys.argv[4]); kmax=int(sys.argv[5]); amin=int(sys.argv[6]); amax=int(sys.argv[7])
ELL=float(sys.argv[8]); LD=np.longdouble; CD=np.clongdouble
def ser(mu,c,k):
    q=np.arange(1,k+1); d=np.zeros(k+1,CD); d[0]=1; a=(c*q*mu[:k]).astype(CD)
    for m in range(1,k+1): d[m]=np.dot(a[:m],d[m-1::-1][:m])/m
    return d
def logD(mu,t,I):      # log dist(1, span x_i)  (= - log dist(C_k, span C_J))
    k=max(I); ph=np.conj(ser(mu,2*t,k)); e=np.zeros(k+1,CD); e[0]=1; Q=[]
    for m in I:
        x=np.zeros(k+1,CD); x[:m+1]=ph[m::-1]; x/=np.sqrt(np.vdot(x,x).real)
        for _ in range(2):
            for y in Q: x=x-np.vdot(y,x)*y
        n=np.sqrt(np.vdot(x,x).real)
        if n<1e-13: return None
        Q.append(x/n)
    for _ in range(2):
        for y in Q: e=e-np.vdot(y,e)*y
    return float(.5*np.log(np.vdot(e,e).real))
def val(s):
    th,lw,t,I=s; w=np.exp(lw-lw.max()); w/=w.sum(); q=np.arange(1,max(I)+1); mu=(w[None,:]*np.exp(-1j*np.outer(q,th))).sum(1)
    a=logD(mu,t,I); b=logD(mu,t+ELL,I)
    return -9 if a is None or b is None else b-a
tops=[]; t0=time.time()
while time.time()-t0<T:
    na=int(rng.integers(amin,amax+1)); k=int(rng.integers(kmin,kmax+1)); I=[i for i in range(1,k) if rng.random()<rng.choice([.15,.5,.85])] or [1]
    s=(rng.uniform(0,2*np.pi,na),rng.normal(0,1,na) if na>2 else np.zeros(na),rng.uniform(0,Mmax),I); st=.4; cur=val(s)
    for it in range(700):
        th,lw,t,I=s; u=rng.random()
        if u<.3:
            I2=set(I)
            for _ in range(int(rng.integers(1,3))): I2^={int(rng.integers(1,k))}
            I2=sorted(I2)
            if len(I2)<1: continue
            s2=(th,lw,t,I2)
        else: s2=(th+st*rng.normal(0,1,na)*(rng.random(na)<.6),lw+st*rng.normal(0,1,na)*(rng.random(na)<.5),min(Mmax,abs(t+3*st*rng.normal())),I)
        v=val(s2)
        if v>cur: s,cur=s2,v; st=min(1.5,st*1.3)
        else: st=max(1e-4,st*.97)
    th,lw,t,I=s; w=np.exp(lw-lw.max()); w/=w.sum(); tops.append((round(cur,4),k,len(I),tuple(I),round(t,3),np.round((th-th[0])%(2*np.pi),4).tolist(),np.round(w,4).tolist()))
tops.sort(key=lambda s:-s[0]); print('runs',len(tops),'tau<=',Mmax,'k',kmin,kmax,'atoms',amin,amax,' value = log(dist_tau/dist_{tau+ell}), |I|>=2')
for s in tops[:4]: print('  ',s)
