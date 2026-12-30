# Curated by Paata Ivanisvili
# n017 B7, remark R1 of the audit: LOCAL tests with common point masses (Beurling-Ahlfors kernel, k(x,x)=0).
# (i) rho=|T|^2/max(local tests, all squares spanned by the points) for point sets with common points, masses by hill climbing.
# (ii) local version of Lemma 4.3 of Part A: q=int_S|T*1_{S\t}|^2 dsigma / w(S\t) against max(local tests, A2 with holes) for heavy common atoms t (mass of w at t up to 1e8 times the rest).
import numpy as np, sys
rng=np.random.default_rng(8)
from local_plane_lib import cloud
exec(open('/tmp/rep10/local_beurling.py').read().split("def allsq")[1].join(["def allsq",""]).split("for mode,K in")[0])
def kern(P,Q):
    d=P[:,None]-Q[None]; z=d[...,0]+1j*d[...,1]; return np.where(z==0,0,1/np.where(z==0,1,z)**2)
for mode,K in (('uniform',10),('uniform',20),('uniform',40),('cantor',40)):
    P=cloud(rng,K,mode); Q=P.copy(); m=K//3; Q[:m]=cloud(rng,m,mode); k=kern(P,Q); FP,FQ=masks(P,Q,*allsq(P,Q,True,0)); r=np.where(k==0,9,abs(k)**-.5)
    w=np.sort(r,1)[:,0]**2; s=np.sort(r,0)[0]**2; j=rng.integers(0,FP.shape[1],1500); IP,IQ=FP[:,j],FQ[:,j]
    N=lambda w,s: np.linalg.norm(np.sqrt(w)[:,None]*k*np.sqrt(s)[None],2)**2
    def rho(w,s): t1,t2=tests(k,w,s,IP,IQ); return N(w,s)/max(t1.max(),t2.max())
    v=rho(w,s)
    for it in range(1500):
        if it%50==49:
            t1,t2=tests(k,w,s,FP,FQ); j=np.concatenate([np.argsort(-t1)[:40],np.argsort(-t2)[:40]]); IP=np.concatenate([IP,FP[:,j]],1); IQ=np.concatenate([IQ,FQ[:,j]],1); v=rho(w,s)
        h=2.5 if it%3==0 else .5; w1=w*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); s1=s*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); v1=rho(w1,s1)
        if v1>v: w,s,v=w1,s1,v1
    t1,t2=tests(k,w,s,FP,FQ); print('(i)  %-8s K=%2d, %2d common points: rho_local=%.2f'%(mode,K,K-m,N(w,s)/max(t1.max(),t2.max())),flush=True)
best=0
for rep in range(60):
    K=12; P=cloud(rng,K,'uniform'); Q=cloud(rng,K,'uniform'); t=np.array([.5,.5])+rng.uniform(-.2,.2,2); P[1:]=t+(P[1:]-t)*2.**-rng.integers(0,7,K-1)[:,None]; Q[1:]=t+(Q[1:]-t)*2.**-rng.integers(0,7,K-1)[:,None]; P[0]=Q[0]=t
    k=kern(P,Q); FP,FQ=masks(P,Q,*allsq(P,Q,True,0)); al=np.log(rng.uniform(.01,1,(2,K))); D=np.sqrt(((P[:,None]-Q[None])**2).sum(-1)); R=np.maximum(D,1e-300)
    def q(al,full=False):
        w,s=np.exp(al[0]),np.exp(al[1]); w[0]=1e8*w[1:].sum(); s[0]=min(s[0],1e-3); 
        # normalize A2 for pairs: the atom t of w against sigma and all squares
        t1,t2=tests(k,w,s,FP,FQ); A2=max((s*(np.where(D[0]>0,R[0],np.inf)**-4.)).sum()*w[0],(w*(np.where(D[:,0]>0,R[:,0],np.inf)**-4.)).sum()*s[0]); lam=max(t1.max(),t2.max(),A2)
        S=(FP[0]>0)&(FQ[0]>0); wo=w.copy(); wo[0]=0; b=(k.T @ (wo[:,None]*FP[:,S]))*FQ[:,S]; den=wo @ FP[:,S]; g=den>0; return ((s @ abs(b[:,g])**2)/den[g]).max()/lam
    v=q(al)
    for it in range(250):
        a1=al+rng.normal(size=al.shape)*(rng.random(al.shape)<.25)*rng.choice([.4,2.]); v1=q(a1)
        if v1>v: al,v=a1,v1
    best=max(best,v)
print('(ii) sup of int_S|T*1_{S minus t}|^2 dsigma/w(S minus t) divided by max(local tests, A_2): %.2f (60 configurations, 250 steps each)'%best)
