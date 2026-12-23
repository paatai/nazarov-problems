# Curated by Paata Ivanisvili
# Paper audit 2, leja-doubling: numerical test of Lemma 3.1 and Lemma 4.1 for Leja points on the boundary of a square.
# Small discs of radius delta about the nodes; point-charge approximation (relative error of order delta/spacing).
import numpy as np
rng=np.random.default_rng(5)
M=16000; s=np.linspace(-1,1,M//4,endpoint=False)
G=np.concatenate([s-1j,1+1j*s,-s+1j,-1-1j*s])            # boundary of [-1,1]^2, contains the corners
def leja(n,start):
    x=[G[start]]; L=np.log(np.abs(G-x[0])+1e-300)
    B=[0.0]
    for m in range(1,n):
        k=L.argmax(); B.append(L[k]); x.append(G[k]); L=L+np.log(np.abs(G-G[k])+1e-300)
    B.append(L.max()); return np.array(x),np.array(B),G[L.argmax()]
def green(centres,y,pts,delta):
    """pole y, domain = sphere minus discs about centres; returns G(y,.) at pts, G(y,inf), hitting weights"""
    c=np.asarray(centres); n=len(c); D=np.abs(c[:,None]-c[None,:]); np.fill_diagonal(D,delta); A=np.zeros((n+1,n+1))
    A[:n,:n]=np.log(D); A[:n,n]=1; A[n,:n]=1; b=np.append(np.log(np.abs(y-c)),1.0)
    sol=np.linalg.solve(A,b); w,Ginf=sol[:n],sol[n]
    p=np.asarray(pts); return np.log(np.abs(p[:,None]-c[None,:]))@w-np.log(np.abs(p-y))+Ginf,Ginf,w
delta=1e-7
for n,start in ((96,0),(192,1234),(320,2000)):
    x,B,_=leja(n,start); H=0.0
    for m in range(1,n+1):
        D=np.abs(x[:m,None]-x[None,:m]); np.fill_diagonal(D,delta); H=max(H,(B[m]-np.log(D).sum(1)).max())
    worst2=0; r1=[]
    for m in (n,n-7,n//2+3):
        L=np.zeros(len(G)); 
        for t in range(m): L+=np.log(np.abs(G-x[t])+1e-300)
        zeta=G[L.argmax()]; bm=L.max()
        for trial in range(6):
            l=rng.integers(m); z0=x[l]+3*delta*np.exp(2j*np.pi*rng.random())
            hm=bm-np.log(np.abs(z0-x[:m])).sum()
            g=np.empty(m)
            for j in range(m-1,-1,-1):
                c=np.append(x[j+1:m],zeta); v,Gi,w=green(c,z0,[x[j]],delta); g[j]=v[0]
            r1.append((hm, 2+3*g.sum(), (g**2).sum()/np.log(1/delta)**2))      # tau=1: ell+3=3 in (3.1)
        # Lemma 4.1
        k=1
        while 2**k<=m:
            J=[j for j in range(m) if 2**k<=m-j<2**(k+1)]; J1=[j for j in range(m) if 2**(k-1)<=m-j<2**k]
            for trial in range(8):
                y=(x[rng.integers(m)]+rng.choice([1.0,3.0,1e3,1e5,3e6])*delta*np.exp(2j*np.pi*rng.random())) if trial<6 else 2*rng.random()-1+1j*(2*rng.random()-1)
                if np.abs(y-x[:m]).min()<delta*(1-1e-9): continue
                v,_,_=green(x[J1],y,x[J],delta)
                worst2=max(worst2,v.sum()/(6*H))
            k+=1
    r1=np.array(r1); print(f"n={n}: H={H:.2f}, log(1/delta)={np.log(1/delta):.2f}; h_m(z0)/[2+3 sum G_j] max {np.max(r1[:,0]/r1[:,1]):.3f}; sum G_j^2/log^2(1/delta) max {np.max(r1[:,2]):.3f}; S_k(y)/(6H) max {worst2:.3f}",flush=True)
