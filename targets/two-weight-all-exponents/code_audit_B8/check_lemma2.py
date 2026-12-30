# Curated by Paata Ivanisvili
# n017 B8, Lemma 2 (p=2) for the complex kernel 1/(z_x-z_y)^2: one-scale A_2 condition for DISJOINT sets from the local tests, on finite planar measures (also with a very heavy, strongly concentrated sigma or w, the critical case of the proof).
# q = max over squares G and coordinate cuts E|F of w(E)sigma(F)/(l(G)^4 * max(local tests)), maximized over the masses and positions by random search. Lemma 2 (and its version for disjoint sets) says: q <= C.
import numpy as np
rng=np.random.default_rng(6); chi=lambda t: np.clip(t-1,0,1)**2*(3-2*np.clip(t-1,0,1))
def conf(K):
    def pts():
        P=rng.uniform(-1,1,(K,2)); c=rng.uniform(-1,1,2); m=rng.random(K)<.5; P[m]=c+(P[m]-c)*2.**-rng.integers(1,9); return P
    return pts(),pts(),np.exp(rng.normal(size=K)*rng.uniform(0,5)),np.exp(rng.normal(size=K)*rng.uniform(0,5))
def squares(P,Q):
    A=np.concatenate([P,Q]); i,j=np.triu_indices(len(A),1); l=np.abs(A[i]-A[j]).max(1)*(1+1e-9); lo=np.maximum(A[i],A[j])-l[:,None]; hi=np.minimum(A[i],A[j]); C=[];L=[]
    for tx in (0,.5,1):
        for ty in (0,.5,1): C.append(lo+(hi-lo)*np.array([tx,ty])+l[:,None]/2); L.append(l)
    return np.concatenate(C),np.concatenate(L)
def q(P,Q,w,s):
    c,l=squares(P,Q); IP=np.all(abs(P[:,None]-c[None])<=l[None,:,None]/2,-1)*1.; IQ=np.all(abs(Q[:,None]-c[None])<=l[None,:,None]/2,-1)*1.; d=P[:,None]-Q[None]; z=d[...,0]+1j*d[...,1]; r=abs(z); t=0
    k0=1/z**2; pw=w @ IP; ps=s @ IQ; g=(pw>0)&(ps>0); IP,IQ,l,pw,ps,c=IP[:,g],IQ[:,g],l[g],pw[g],ps[g],c[g]
    for a in (0,)+tuple(2.**-np.arange(0,9)):     # truncations T_a, a on a dyadic scale
        k=k0 if a==0 else k0*chi(r/a); u=(k @ (s[:,None]*IQ))*IP; v=(k.T @ (w[:,None]*IP))*IQ; t=max(t,((w @ abs(u)**2)/ps).max(),((s @ abs(v)**2)/pw).max())
    best=0
    for ax in (0,1):
        for th in (.25,.5,.75):
            cut=c[:,ax]-l/2+th*l
            for sg in (1,-1): best=max(best,((w @ (IP*(sg*(P[:,ax][:,None]-cut[None])>0)))*(s @ (IQ*(sg*(Q[:,ax][:,None]-cut[None])<=0)))/l**4).max())
    return best/t
out=[]
for K in (3,6,12):
    b=0
    for rep in range(40):
        P,Q,w,s=conf(K); v=q(P,Q,w,s)
        for it in range(60):
            h=rng.choice([.05,.5]); P1=P+h*rng.normal(size=P.shape)*(rng.random((K,1))<.3); Q1=Q+h*rng.normal(size=Q.shape)*(rng.random((K,1))<.3); w1=w*np.exp(2*rng.normal(size=K)*(rng.random(K)<.3)); s1=s*np.exp(2*rng.normal(size=K)*(rng.random(K)<.3)); v1=q(P1,Q1,w1,s1)
            if v1>v: P,Q,w,s,v=P1,Q1,w1,s1,v1
        b=max(b,v)
    print('K=%2d points each: largest w(E)sigma(F)/(l^4 * local tests) found: %.2f'%(K,b),flush=True)
