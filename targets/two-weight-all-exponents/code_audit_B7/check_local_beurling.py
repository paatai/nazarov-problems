# Curated by Paata Ivanisvili
# n017 B7, Corollary B17(b), Beurling-Ahlfors kernel: does rho=|T|^2/max(local tests) stay bounded?  The family of squares is refreshed during the climb (all squares spanned by pairs of points in several positions),
# and at the end rho is recomputed with a very large family. Also printed: rho with GLOBAL tests and |T|^2/A2 (one-scale A_2 over the same squares), to see which quantity is small.
import numpy as np, sys
seed=int(sys.argv[1]); rng=np.random.default_rng(seed)
from local_plane_lib import cloud
def allsq(P,Q,full,m):
    A=np.concatenate([P,Q]); n=len(A); i,j=np.triu_indices(n,1)
    if not full: s=rng.integers(0,len(i),m); i,j=i[s],j[s]
    l=np.abs(A[i]-A[j]).max(1)*(1+1e-9); lo=np.maximum(A[i],A[j])-l[:,None]; hi=np.minimum(A[i],A[j]); C=[];L=[]
    for tx in ((0,.25,.5,.75,1) if full else (rng.random(),)):
        for ty in ((0,.25,.5,.75,1) if full else (rng.random(),)):
            o=lo+(hi-lo)*np.array([tx,ty]); C.append(o+l[:,None]/2); L.append(l)
    return np.concatenate(C+[np.array([[.5,.5]])]),np.concatenate(L+[np.array([1.1])])
def masks(P,Q,c,l):
    IP=np.all(abs(P[:,None]-c[None])<=l[None,:,None]/2,-1); IQ=np.all(abs(Q[:,None]-c[None])<=l[None,:,None]/2,-1); g=(IP.any(0)&IQ.any(0)); IP,IQ=IP[:,g],IQ[:,g]
    key=np.unique(np.packbits(np.concatenate([IP,IQ]),axis=0),axis=1,return_index=True)[1]; return IP[:,key].astype(float),IQ[:,key].astype(float)
def tests(k,w,s,IP,IQ,loc=True):
    a=k @ (s[:,None]*IQ); b=k.T @ (w[:,None]*IP)
    if loc: a=a*IP; b=b*IQ
    return (w @ (abs(a)**2))/(s @ IQ),(s @ (abs(b)**2))/(w @ IP)
for mode,K in (('uniform',10),('uniform',20),('uniform',40),('uniform',60),('slab',40),('cantor',40)):
    P=cloud(rng,K,mode); Q=cloud(rng,K,mode); d=P[:,None]-Q[None]; r=np.sqrt((d**2).sum(-1)); k=1/(d[...,0]+1j*d[...,1])**2
    w=np.sort(r,1)[:,0]**2; s=np.sort(r,0)[0]**2; IP,IQ=masks(P,Q,*allsq(P,Q,False,1500))
    N=lambda w,s: np.linalg.norm(np.sqrt(w)[:,None]*k*np.sqrt(s)[None],2)**2
    def rho(w,s): t1,t2=tests(k,w,s,IP,IQ); return N(w,s)/max(t1.max(),t2.max())
    v=rho(w,s); FP,FQ=masks(P,Q,*allsq(P,Q,True,0))
    for it in range(1500 if K<50 else 900):
        if it%50==49:                          # add the squares of the full family with the largest tests
            t1,t2=tests(k,w,s,FP,FQ); j=np.concatenate([np.argsort(-t1)[:40],np.argsort(-t2)[:40]]); IP=np.concatenate([IP,FP[:,j]],1); IQ=np.concatenate([IQ,FQ[:,j]],1); v=rho(w,s)
        h=1.2 if it%2 else .4; w1=w*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); s1=s*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); v1=rho(w1,s1)
        if v1>v: w,s,v=w1,s1,v1
    t1,t2=tests(k,w,s,FP,FQ); g1,g2=tests(k,w,s,FP,FQ,False); print('%-8s K=%2d (%6d different squares): rho_local=%.2f  rho_global=%.2f'%(mode,K,FP.shape[1],N(w,s)/max(t1.max(),t2.max()),N(w,s)/max(g1.max(),g2.max())),flush=True)
