# Curated by Paata Ivanisvili
"""Floating point tests of (G) for a ball cut by disjoint caps at the points of a root system or an icosahedron (a = Rr is replaced by 1 in the right side)."""
# (G) for K = B cut by N disjoint symmetric caps of angular radius b0 at v_i:  L = -sum E_k lam_k |r_k|^2,  Rr = (n-1) E_r[(1-rho/h)]  (a ~ 1)
import numpy as np
from itertools import product, combinations
def roots(kind):
    if kind=="E8":
        R=[]
        for i,j in combinations(range(8),2):
            for s,t in product((1,-1),(1,-1)):
                v=np.zeros(8); v[i]=s; v[j]=t; R.append(v)
        for s in product((.5,-.5),repeat=8):
            if np.prod(np.sign(s))>0: R.append(np.array(s))
        return np.array(R)
    E8=roots("E8"); th=E8[0]
    if kind=="E7": return E8[np.abs(E8@th)<1e-9]
    if kind=="E7w":  # 56 weights: projections of roots with <x,th>=1
        X=E8[np.abs(E8@th-1)<1e-9]; Y=X-np.outer(X@th,th)/2; return np.vstack([Y,-Y])[:112]
    a=E8[0]; b=[r for r in E8 if abs(r@a+1)<1e-9][0]
    if kind=="E6": return E8[(np.abs(E8@a)<1e-9)&(np.abs(E8@b)<1e-9)]
    if kind=="E6w":
        G=np.array([[2,-1],[-1,2.]]); Gi=np.linalg.inv(G)
        X=E8[(np.abs(E8@a-1)<1e-9)&(np.abs(E8@b)<1e-9)]
        c=np.stack([X@a,X@b],1)@Gi; Y=X-c@np.array([a,b]); return np.vstack([Y,-Y])
def basis(V):
    U,s,W=np.linalg.svd(V,full_matrices=False); n=(s>1e-6).sum(); return V@W[:n].T
def gegP(n,K,t):
    P=[np.ones_like(t),t]
    for k in range(1,K): P.append(((2*k+n-2)*t*P[k]-k*P[k-1])/(k+n-2))
    return P
from math import comb
def dimH(n,k): return comb(n+k-1,k)-(comb(n+k-3,k-2) if k>=2 else 0)
def lam(n,k):
    r=1.
    for i in range(k//2): r*=(2*i+1)/(n-1+2*i)
    return (-1)**(k//2)*r
def test(V,name):
    V=V/np.linalg.norm(V,axis=1)[:,None]; V=basis(V); V=V/np.linalg.norm(V,axis=1)[:,None]
    V=np.unique(np.round(V,9),axis=0); n=V.shape[1]; G=V@V.T; N=len(V)
    c=np.sort(np.unique(np.round(G,6)))[-2]; bmax=np.arccos(c)/2
    K=80; PG=gegP(n,K,G); S={k:PG[k].sum() for k in range(2,K+1,2)}
    print(name,"n=%d N=%d min angle %.1f deg; S_k/N^2 for k=2..12:"%(n,N,np.degrees(2*bmax)),[round(S[k]/N**2,4) for k in range(2,14,2)])
    for f in (1.,.7,.4):
        b0=f*bmax; b=(np.arange(4000)+.5)/4000*b0; w=np.sin(b)**(n-2)
        full=(np.arange(20000)+.5)/20000*np.pi; Z=(np.sin(full)**(n-2)).sum()*np.pi/20000; w=w*(b0/4000)/Z
        rho=np.cos(b0)/np.cos(b); g=1-rho**(n-1); h=np.cos(b0-b)
        P=gegP(n,K,np.cos(b)); m0=1-N*(w*g).sum()
        rk={k:(( (w*g*P[k]).sum())**2*dimH(n,k)*S[k])/m0**2 for k in range(2,K+1,2)}
        L=-sum(k*(k+n-2)*lam(n,k)*rk[k] for k in range(4,K+1,2))
        R=(n-1)*N*(w*rho**(n-1)*(1-rho/h)).sum()/m0
        dr=(n-1)*np.tan(b)*rho**(n-1); E=N*(w*dr**2).sum()/m0**2
        print("   b0=%.1f deg: r_4^2=%.4f r_6^2=%.4f r_8^2=%.4f r_10^2=%.4f; L=%.4f  R=%.4f  ratio %.3f; energy check %.3f/%.3f"%(np.degrees(b0),rk[4],rk[6],rk[8],rk[10],L,R,L/R,sum(k*(k+n-2)*rk[k] for k in rk),E))
for kind in ("E6","E6w","E7","E7w","E8"): test(roots(kind),kind)
phi=(1+5**.5)/2
ico=np.array([[0,s,t*phi] for s in(1,-1) for t in(1,-1)]); ico=np.vstack([ico,ico[:,[1,2,0]],ico[:,[2,0,1]]]); test(ico,"icosahedron")
print("---- F4 / D4")
D4=[]
for i,j in combinations(range(4),2):
    for s,t in product((1,-1),(1,-1)):
        v=np.zeros(4); v[i]=s; v[j]=t; D4.append(v)
test(np.array(D4),"24-cell")
F4=np.vstack([np.array(D4)/2**.5,np.eye(4),-np.eye(4),np.array(list(product((.5,-.5),repeat=4)))]); test(F4,"F4 roots 48")
