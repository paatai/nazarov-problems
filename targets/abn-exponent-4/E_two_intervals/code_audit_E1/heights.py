# Curated by Paata Ivanisvili
# exact Martin functions u_G of finite unions of intervals (floating point), own code of the auditor
# u' = Im of P(x)/sqrt(prod (x-a_i)(x-b_i)), P monic of degree n with int over every component = 0
import numpy as np
from scipy.fft import dct
def martin(G,N=400):
    """G: list of (a,b), ordered. returns list of (x-grid, u-grid) on the components, and the heights"""
    G=np.array(G,float); n=len(G); c0=G.mean(); G=G-c0; ph=(np.arange(N)+.5)*np.pi/N; X=[];W=[]
    for j,(a,b) in enumerate(G):
        x=(a+b)/2+(b-a)/2*np.cos(ph); w=np.ones(N)
        for i,(p,q) in enumerate(G):
            if i!=j: w/=np.sqrt(np.abs((x-p)*(x-q)))
        X.append(x);W.append(w)
    s=max(abs(G).max(),1e-300); A=np.array([[np.sum(W[j]*(X[j]/s)**i) for i in range(n)] for j in range(n)]); r=np.array([-np.sum(W[j]*(X[j]/s)**n) for j in range(n)])
    c=np.linalg.solve(A,r); out=[];h=[]
    for j in range(n):
        P=(X[j]/s)**n+sum(c[i]*(X[j]/s)**i for i in range(n)); f=P*W[j]*s**n*np.pi/N
        phe=np.arange(N+1)*np.pi/N; co=dct(f*N/np.pi,type=2)/N; u=np.abs(np.sin(np.outer(phe,np.arange(1,N))) @ (co[1:]/np.arange(1,N)))   # f is even and smooth in the angle: integration of the cosine series, spectral accuracy
        xe=(G[j][0]+G[j][1])/2+(G[j][1]-G[j][0])/2*np.cos(phe)
        out.append((xe+c0,u)); h.append(u.max())
    return out,np.array(h)
if __name__=='__main__':
    print('interval length 1:',martin([(0,1)])[1],'expected .5')
    o,h=martin([(0,.5),(.6,1.1)]); print('two equal intervals, gap .1:',h)
    # check by the mean value relation u_G = u_hull - E u_hull(exit in gap) for a symmetric pair: compare with a finite difference solution of the half-Laplacian
    def fd(G,m=400):
        xs=[];hs=[]
        for a,b in G:
            k=max(int(m*(b-a)/sum(q-p for p,q in G)),20); t=np.linspace(0,np.pi,k+1); e=(a+b)/2-(b-a)/2*np.cos(t); xs+=list(zip(e[:-1],e[1:]))
        E=np.array(xs); mid=E.mean(1); L=1/np.pi*(1/(mid[:,None]-E[None,:,1])-1/(mid[:,None]-E[None,:,0])); return mid,np.linalg.solve(-L,np.ones(len(mid)))
    for G in ([(0,.5),(.6,1.1)],[(0,.7),(.75,.9),(2,2.15)]):
        m,u=fd(G); o,h=martin(G); print(G,'heights',h,'finite elements',[u[(m>a)&(m<b)].max() for a,b in G])
