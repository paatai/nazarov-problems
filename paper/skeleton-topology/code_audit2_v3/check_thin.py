"""Lemma 11.6 of the optional section for a graph that matters: a loop with a pendant edge inside (floating point, evidence only).
O = disks of radius rho around the two vertices and strips of half-width eta*lambda_e with a neck; five-point scheme for the torsion function.
Counted: maxima of T with relative persistence > 5% on the grid (the staircase boundary of the curved strip gives small artefacts).  By Morse theory #saddles = #maxima - chi(O) = 2 - 0 = 2 if there are two maxima."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
rho=.22
def run(eta,h):
    x=np.arange(-1.45,1.45,h); X,Y=np.meshgrid(x,x,indexing='ij'); Z=X+1j*Y
    v,u=1+0j,0+0j                                             # loop: unit circle through v; pendant edge from v to u = 0
    O=(abs(Z-v)<rho)|(abs(Z-u)<rho)
    t=np.mod(np.angle(Z),2*np.pi); lam=.55+.45*np.minimum(1,((t-np.pi)/2.2)**2)
    O|=abs(abs(Z)-1)<eta*lam                                   # loop, neck at -1
    s=X; lam2=.55+.45*np.minimum(1,((s-.5)/.5)**2); O|=(abs(Y)<eta*lam2)&(X>0)&(X<1)
    idx=-np.ones(O.shape,int); k=np.flatnonzero(O.ravel()); idx.ravel()[k]=np.arange(len(k)); n=len(k)
    I,J=np.unravel_index(k,O.shape); r=[np.arange(n)]; c=[np.arange(n)]; d=[-4*np.ones(n)]
    for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
        q=idx[I+a,J+b]; m=q>=0; r.append(np.flatnonzero(m)); c.append(q[m]); d.append(np.ones(m.sum()))
    A=sp.csc_matrix((np.concatenate(d),(np.concatenate(r),np.concatenate(c))),shape=(n,n)); T=np.zeros(O.shape); T.ravel()[k]=sl.spsolve(A,-2*h*h*np.ones(n))
    # persistence of superlevel sets (union-find): grid artefacts on the curved strip have relative persistence of a few percent
    o=np.argsort(-T.ravel()[k]); par={}; top={}; out=[]
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    W=T.shape[1]; val=T.ravel()
    for q in k[o]:
        q=int(q); par[q]=q; top[q]=q
        for e in (-W-1,-W,-W+1,-1,1,W-1,W,W+1):
            if q+e in par:
                a,b=find(q),find(q+e)
                if a!=b:
                    if val[top[a]]<val[top[b]]: a,b=b,a
                    out.append((1-val[q]/val[top[b]],top[b],val[q])); par[b]=a
    out=sorted([c for c in out if c[0]>0],reverse=True); g=int(k[o[0]])
    print('eta = %.3f, h = %.4f: highest maximum at %s, T = %.4f; next maxima (position, relative persistence): %s; rho^2/2 = %.4f'%(eta,h,np.round(Z.ravel()[g],3),val[g],[(complex(np.round(Z.ravel()[c[1]],3)),round(float(c[0]),4)) for c in out[:3]],rho**2/2))
    assert out[0][0]>.5 and out[1][0]<.05
run(.08,.005); run(.05,.004)
