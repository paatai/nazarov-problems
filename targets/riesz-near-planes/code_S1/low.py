# Curated by Paata Ivanisvili
# low dimension: nu = sum m_a N(x_a,h_a^2 1), symmetrized over a finite group G; matrix I (exact in closed form for each tau), constraints Theta(z,t)<=1 on a grid
import numpy as np, sys, time
from scipy.optimize import linprog
def groupD(n):
    G=[]
    for k in range(n):
        c,s=np.cos(2*np.pi*k/n),np.sin(2*np.pi*k/n); R=np.array([[c,-s],[s,c]]); G+= [R,R @ np.diag([1,-1])]
    return np.array(G)
def groupOh():
    import itertools
    G=[]
    for p in itertools.permutations(range(3)):
        for e in itertools.product((1,-1),repeat=3):
            M=np.zeros((3,3)); 
            for i in range(3): M[i,p[i]]=e[i]
            G.append(M)
    return np.array(G)
def groupDnh(n):
    G2=groupD(n); G=[]
    for R in G2:
        for e in (1,-1):
            M=np.zeros((3,3)); M[:2,:2]=R; M[2,2]=e; G.append(M)
    return np.array(G)
taus=np.exp(np.linspace(np.log(1e-5),np.log(1e6),160)); dl=np.log(taus[1]/taus[0])
def quad(X,H,s,G):
    # I^{ij}_{ab}: field of orbit b acting on point a; returns array (d,d,N,N); measure orbit a = average over G of N(gx_a,h_a^2)
    N,d=X.shape; out=np.zeros((d,d,N,N)) 
    XB=np.einsum('gij,bj->gbi',G,X)  # images
    ha=H[:,None]; 
    x2a=(X**2).sum(1)[:,None]
    for t in taus:
        for g in range(len(G)):
            xb=XB[g]; sig=t+H[None,:]**2
            P=1+1/ha**2+1/sig
            m=(X[:,None,:]/ha[:,:,None]**2+xb[None,:,:]/sig[:,:,None])/P[:,:,None]
            ex=-0.5*(x2a/ha**2+(xb**2).sum(1)[None,:]/sig-P*(m**2).sum(2))
            w=np.exp(ex)*(1/(ha**2*P))**(d/2)*t**(0.5-s/2)*(t/sig)**(d/2)/sig*dl/len(G)
            for i in range(d):
                for j in range(d):
                    out[i,j]+=w*((i==j)/P+m[:,:,i]*(m[:,:,j]-xb[None,:,j]))
    return out
def theta(Z,ts,X,H,s,G):
    d=X.shape[1]; XB=np.einsum('gij,bj->gbi',G,X); rows=[]
    for z,t in zip(Z,ts):
        r2=((XB-z)**2).sum(2); v=t+H**2
        rows.append((np.exp(-r2/(2*v))).mean(0)*(t/v)**(d/2)*t**(-s/2))
    return np.array(rows)
def cov(X,H,s,G):
    # E_mu weights: int x_i x_j e^{-|x|^2/2} for orbit a (first element, then averaged over G)
    d=X.shape[1]; v=1+H**2; w=np.exp(-(X**2).sum(1)/(2*v))*(1/v)**(d/2)
    S=(H**2/v)[:,None,None]*np.eye(d)+np.einsum('ai,aj->aij',X,X)/v[:,None,None]**2
    S=np.einsum('gik,akl,gjl->aij',G,S,G)/len(G)
    return w[:,None,None]*S,w
