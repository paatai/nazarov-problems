# Curated by Paata Ivanisvili
# Numerical sanity check of (9.4) and (9.5) (normalisation, signs) for Leja and tau-Leja sequences on two sets.
import numpy as np
rng=np.random.default_rng(1)
def cantor(level):
    x=np.array([0.0]); 
    for k in range(level): x=np.concatenate([x/3,x/3+2/3])
    X,Y=np.meshgrid(x,x); return ((X+1j*Y).ravel())/np.sqrt(2)
def square(N):
    t=np.linspace(0,1,N,endpoint=False); return np.concatenate([t,1+1j*t,1-t+1j,1j*(1-t)])/np.sqrt(2)
def leja(K,n,tau):
    x=[K[rng.integers(len(K))]]; V=np.log(np.abs(K-x[0])+1e-300)
    for j in range(1,n):
        c=np.where(V>=V.max()+np.log(tau))[0]; k=rng.choice(c) if tau<1 else V.argmax(); x.append(K[k]); V=V+np.log(np.abs(K-K[k])+1e-300)
    return np.array(x)
def solve(P,z,delta):
    L=np.log(np.abs(P[:,None]-P[None,:])+np.eye(len(P))*delta); M=len(P); A=np.ones((M+1,M+1)); A[:M,:M]=L; A[M,M]=0
    s=np.linalg.solve(A,np.concatenate([np.log(np.abs(P-z)),[1.0]])); return s[:M],s[M]
delta=1e-8
for name,K in [("cantor dust",cantor(6)),("square",square(1500))]:
    for tau in [1.0,0.2]:
        n=120; x=leja(K,n,tau); worst=-9; ws=-9; hm=0
        for trial in range(6):
            m=rng.integers(n//2,n+1); i0=rng.integers(0,m); z0=x[i0]+3*delta*np.exp(2j*np.pi*rng.random())
            V=np.sum(np.log(np.abs(K[:,None]-x[None,:m])+1e-300),axis=1); zeta=K[V.argmax()]; h=V.max()-np.sum(np.log(np.abs(z0-x[:m])))
            G=[]
            for j in range(m):
                P=np.concatenate([[zeta],x[j+1:m]]); w,c=solve(P,z0,delta)
                G.append(np.sum(w*np.log(np.abs(P-x[j])))-np.log(abs(z0-x[j]))+c)
            G=np.array(G); assert G.min()>-1e-6
            worst=max(worst,h-(2+(3+np.log(1/tau))*G.sum())); ws=max(ws,(G**2).sum()/(3*np.log(3/delta**2)*np.log(9/delta**2))); hm=max(hm,h)
        print("%-12s tau=%.1f max h_m(z0)=%.2f  max[h-(9.4) bound]=%.2f  max sum G^2/bound(9.5)=%.4f  last sum G=%.2f"%(name,tau,hm,worst,ws,G.sum()),flush=True)
