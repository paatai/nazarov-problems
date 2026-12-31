# Curated by Paata Ivanisvili
# n017 B9, Theorem B20 for n=2, R_1 (kernel (x1-y1)/|x-y|^3): rho=|T|^2/max(LOCAL tests on 1_R and on 1_R(alpha+beta x1)), no size condition in the denominator; all squares spanned by pairs of points (refreshed during the climb);
# with and without common points. Also Lemma 1: max over squares G of int_G int_G (x1-y1)^2 ds dw / l(G)^6 against 2 n^N c0^-2 T_loc^2 = 16 T_loc^2 (n=2, N=3, c0=1).
import numpy as np, sys
rng=np.random.default_rng(12); sys.path.insert(0,'../n017_B7_audit_code')
from local_plane_lib import cloud
src=open('../n017_B7_audit_code/check_local_beurling.py').read(); exec('def allsq'+src.split('def allsq')[1].split('def tests')[0])
def gen(a,b,c,p,q,r):
    m=q/p; var=np.maximum(r-q*m,0); ok=var>1e-11*(abs(r)+1e-300); v=np.where(ok,var,1); A=a/p; C=np.where(ok,(c-2*m*b+m*m*a)/v,0); D=np.where(ok,(b-m*a)/np.sqrt(p*v),0); return (A+C)/2+np.sqrt(((A-C)/2)**2+D*D)
def side(P,Q,IP,IQ):            # side of the smallest square is not known after merging: use the bounding box of the points in the square (lower bound for l)
    A=np.concatenate([P,Q]); I=np.concatenate([IP,IQ])>0; hi=np.where(I[:,None,:],A[:,:,None],-9).max(0); lo=np.where(I[:,None,:],A[:,:,None],9).min(0); return (hi-lo).max(0)
for common in (False,True):
    for mode,K in (('uniform',8),('uniform',16),('uniform',32),('cantor',32),('slab',32)):
        P=cloud(rng,K,mode); Q=cloud(rng,K,mode)
        if common: m=K//3; Q[m:]=P[m:]
        d=P[:,None]-Q[None]; r=np.sqrt((d**2).sum(-1)); k=np.where(r>0,d[...,0]/np.where(r>0,r,1)**3,0); x1,y1=P[:,0]-.5,Q[:,0]-.5
        def T(k,w,s,IP,IQ,y): u0=(k @ (s[:,None]*IQ))*IP; u1=(k @ ((s*y)[:,None]*IQ))*IP; return gen(w @ (u0*u0),w @ (u0*u1),w @ (u1*u1),s @ IQ,(s*y) @ IQ,(s*y*y) @ IQ)
        FP,FQ=masks(P,Q,*allsq(P,Q,True,0)); j=rng.integers(0,FP.shape[1],1200); IP,IQ=FP[:,j],FQ[:,j]; rr=np.where(r>0,r,9); w=np.sort(rr,1)[:,0]**2; s=np.sort(rr,0)[0]**2
        N=lambda w,s: np.linalg.norm(np.sqrt(w)[:,None]*k*np.sqrt(s)[None],2)**2
        rho=lambda w,s: N(w,s)/max(T(k,w,s,IP,IQ,y1).max(),T(k.T,s,w,IQ,IP,x1).max()); v=rho(w,s)
        for it in range(900):
            if it%50==49:
                t1,t2=T(k,w,s,FP,FQ,y1),T(k.T,s,w,FQ,FP,x1); j=np.concatenate([np.argsort(-t1)[:40],np.argsort(-t2)[:40]]); IP=np.concatenate([IP,FP[:,j]],1); IQ=np.concatenate([IQ,FQ[:,j]],1); v=rho(w,s)
            h=1.5 if it%2 else .4; w1=w*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); s1=s*np.exp(h*rng.normal(size=K)*(rng.random(K)<.3)); v1=rho(w1,s1)
            if v1>v: w,s,v=w1,s1,v1
        t1,t2=T(k,w,s,FP,FQ,y1),T(k.T,s,w,FQ,FP,x1); t=max(t1.max(),t2.max()); l=side(P,Q,FP,FQ); A1=((((w[:,None]*FP)*((d[...,0]**2) @ (s[:,None]*FQ))).sum(0))/np.maximum(l,1e-9)**6)[l>1e-6].max()
        print('%s %-8s K=%2d (%5d squares): rho=%.2f;  A_1^2/T_loc^2=%.2f (<=16)'%('common ' if common else 'disjoint',mode,K,FP.shape[1],N(w,s)/t,A1/t),flush=True)
