# Curated by Paata Ivanisvili
# Leading term of S(K)-S(Pi K) for K near a symmetric polytope P (Gaussian bumps of S_K at the facet normals):
# F = F0 - 2*TV*log(ratio), ratio = (width of the bumps with q_i>m_i)/(width of those with q_i<m_i).  Which ratio gives F<0 ?
import numpy as np, itertools, sys
sys.path.insert(0,'.')
from scipy.optimize import minimize
exec(open('poly_tv.py').read().split("best=[]")[0])
def F0(x,h):
    q,m,w,vol=data(x,h); keep=w>1e-9; x=x[keep];h=h[keep];w=w[keep]
    q,m,w,vol=data(x,h); n=len(h)
    det=np.zeros((n,n,n))
    for i,j,l in itertools.combinations(range(n),3):
        v=abs(np.linalg.det(x[[i,j,l]]))
        for p in itertools.permutations((i,j,l)): det[p]=v
    P=det*w[:,None,None]*w[None,:,None]*w[None,None,:]; Z=P.sum(); P/=Z; volL=8*Z/6
    A=(q*(np.log(w)+4*np.log(h))).sum()-2*np.log(vol)+2*np.log(volL)
    for i,j in itertools.combinations(range(n),2):
        c=np.cross(x[i],x[j]);s=np.linalg.norm(c); mm=2*P[:,i,j].sum(); k=(w*np.abs(x @ (c/s))).sum()
        A-=mm*(np.log(4)+np.log(w[i]*w[j]*s*s)+4*np.log(k))
    T=0
    for i in range(n):
        p=P[i].sum(1)/m[i]; u=np.linalg.svd(x[i][None])[2][1:]   # basis of x_i^perp
        N=[];pp=[]
        for j in range(n):
            if j!=i: c=np.cross(x[i],x[j]); N.append(u @ (c/np.linalg.norm(c))); pp.append(p[j])
        N=np.array(N);pp=np.array(pp)
        def g(y):
            a,b=y; C=np.array([[np.exp(a),0],[b,np.exp(-a)]]); return (pp*np.log(((N @ C)**2).sum(1))).sum()
        T+=m[i]*min(minimize(g,[a0,b0],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-9)).fun for a0,b0 in ((0,0),(1,1)))
    return A+T,np.maximum(m-q,0).sum(),q,m
if __name__=='__main__':
    print('cube',F0(np.eye(3),np.ones(3))[:2])
    res=[]
    for t in range(2500):
        n=rng.integers(4,7); x=sphere(n); h=np.exp(rng.normal(size=n)*rng.uniform(0,.5))
        try: f,tv,q,m=F0(x,h)
        except Exception: continue
        if abs(q.sum()-1)>1e-6 or tv<1e-7: continue
        res.append((f/(2*tv),f,tv,len(q),q,m,x,h))
    res.sort(key=lambda r:r[0])
    for r in res[:5]: print('log ratio needed %.3f  F0 %.5f TV %.5f facets %d'%r[:4],np.round(r[4],3),np.round(r[5],3))
    print('smallest F0',min(r[1] for r in res))
    # local improvement
    b=res[0]; X0=np.concatenate([b[6].ravel(),np.log(b[7])]); n=len(b[7])
    def obj(z):
        x=z[:3*n].reshape(n,3); x=x/np.linalg.norm(x,axis=1,keepdims=True)
        try: f,tv,q,m=F0(x,np.exp(z[3*n:]))
        except Exception: return 1e3
        return f/(2*tv) if tv>1e-6 and abs(q.sum()-1)<1e-6 else 1e3
    r=minimize(obj,X0,method='Nelder-Mead',options=dict(maxiter=2500,xatol=1e-4,fatol=1e-4)); print('after local search: log ratio',r.fun, F0((lambda x:x/np.linalg.norm(x,axis=1,keepdims=True))(r.x[:3*n].reshape(n,3)),np.exp(r.x[3*n:]))[:4])
