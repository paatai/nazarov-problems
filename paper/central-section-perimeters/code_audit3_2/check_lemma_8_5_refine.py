# Curated by Paata Ivanisvili
# Refinement study for Lemma 8.5 with f=max(|x1|,|x2|,|x3|)+0.3|x1+x2| (Lipschitz, not C^1): |left-right| must tend to 0.
import numpy as np
from scipy.special import eval_legendre as P
def grad(X):
    i=np.abs(X).argmax(0); g=np.zeros_like(X); k=np.arange(X.shape[1]); g[i,k]=np.sign(X[i,k]); s=np.sign(X[0]+X[1])*.3; g[0]+=s; g[1]+=s; return g-(g*X).sum(0)*X
def grid(m,sh):
    x,w=np.polynomial.legendre.leggauss(m); N=2*m; p=(np.arange(N)+sh)*2*np.pi/N; Z,Q=np.meshgrid(x,p,indexing='ij'); r=np.sqrt(1-Z*Z)
    return np.array([r*np.cos(Q),r*np.sin(Q),Z]).reshape(3,-1),(w[:,None]*np.ones(N)/(2*N)).ravel()
A={l:np.random.default_rng(l).normal(size=3) for l in (2,4,6)}; A={l:a/np.linalg.norm(a) for l,a in A.items()}
def right(m):
    X,W=grid(m,.37); G=grad(X); G2=(G*G).sum(0); o={}
    for l,a in A.items():
        t=a@X; p=P(l,t); p1=l*(t*p-P(l-1,t))/(t*t-1); p2=(2*t*p1-l*(l+1)*p)/(1-t*t); o[l]=.5*np.sum(W*(G2*(1-l*(l+1))*p-(p2*(a@G)**2-t*p1*G2)))
    return o
def left(m,T):
    U,W=grid(m,.21); k=U[2]>0; U=U[:,k]; W=2*W[k]; RH=np.empty(U.shape[1]); s=(np.arange(T)+.5)*np.pi/T; c,sn=np.cos(s),np.sin(s)
    for b in range(0,U.shape[1],400):
        u=U[:,b:b+400]; e=np.cross(u.T,[.31,.52,.79]).T; e/=np.linalg.norm(e,axis=0); v=np.cross(u.T,e.T).T
        Y=(e[:,:,None]*c+v[:,:,None]*sn).reshape(3,-1); V=(-e[:,:,None]*sn+v[:,:,None]*c).reshape(3,-1); RH[b:b+400]=np.pi*np.mean(((grad(Y)*V).sum(0)**2).reshape(u.shape[1],T),1)
    return {l:(2-l*(l+1))/(2*np.pi*P(l,0))*np.sum(W*RH*P(l,a@U)) for l,a in A.items()}
for m,T,mr in ((30,1000,350),(60,2000,700),(120,4000,1400),(200,6000,2800)):
    L,R=left(m,T),right(mr); print('grid %4d/%4d: '%(m,mr)+'  '.join('l=%d left %+.6f right %+.6f diff %.1e'%(l,L[l],R[l],abs(L[l]-R[l])) for l in A))
