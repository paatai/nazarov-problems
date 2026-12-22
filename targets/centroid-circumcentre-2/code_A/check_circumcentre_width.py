# Curated by Paata Ivanisvili
"""Numerical test (evidence only) for constructor_A_part4.md: boundary centroid c and circumcentre o = 0 (R = 1), directional width. Random polytopes K in the unit ball of R^d with
contact points p_j, sum l_j p_j = 0, N = sum l_j p_j (x) p_j, a = h_K(-u), b = h_K(u), phi = b-<x,u>, al = <nu,u>, kap = <x-Nx,nu>, S = area, V = volume.
(1) A := int [phi(d-2+<N nu,nu>) - <x-Nx,u> + al*kap] dS = sum over ridges tan(theta/2) int_G phi <x-Nx,nu_1+nu_2> >= 0
(2) int [(2d-3)(a+b)-2(d-1)<x,u>] dS = A + int [(2d-3)a-<Nx,u>+kap(1-al)+phi*Gam] dS - <Nu,u>V,  Gam = (1+al)(d-1+<Nu,u>)-<N(u+nu),u+nu>
(3) Gam >= (1+al)(d-3+<Nu,u>), <Nx,u> <= a, <Nu,u> <= ab, V <= S/d
(4) <c,u>/w_K(u) < (2d-3)/(2d-2), with a local ascent."""
import sys, time, numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import nnls
from check_boundary_incentre import simplex_vol, data
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def contacts(d):      # unit vectors with 0 in their convex hull and the weights
    k=int(rng.integers(2,d+2))
    while True:
        P=rng.normal(size=(k,d)); 
        if rng.random()<.5: P[:,0]*=.1
        P/=np.linalg.norm(P,axis=1)[:,None]; l=rng.dirichlet(np.ones(k))
        if k==2: return np.vstack([P[0],-P[0]]),np.array([.5,.5])
        for _ in range(4000):      # move the points until sum l_j p_j = 0
            m=l@P; P-=m; P/=np.linalg.norm(P,axis=1)[:,None]
            if np.linalg.norm(l@P)<1e-13: return P,l
def body(d):
    C,l=contacts(d); m=int(rng.integers(1,3*d)); X=rng.normal(size=(m,d)); X/=np.linalg.norm(X,axis=1)[:,None]; X*=rng.random((m,1))**(1/d)
    if rng.random()<.6: X[:,0]=np.abs(X[:,0])
    return np.vstack([C,X]),C,l
def terms(P,C,l,u):
    d=P.shape[1]; H,T,F,h,ar,m=data(P); N=(C.T*l)@C; S=ar.sum(); V=H.volume; q=P@u; b=q.max(); a=-q.min(); al=F@u; Nv=np.einsum('ij,jk,ik->i',F,N,F); Nuu=u@N@u
    MX=np.eye(d)-N; Tx=P[T]; y=Tx@u; lin=lambda G: ar*G.mean(1); quad=lambda G,G2: ar*((G.sum(1)*G2.sum(1)+(G*G2).sum(1))/(d*(d+1)))     # exact integrals of affine functions and products over the simplices
    phi=b-y; kap=np.einsum('ijk,kl,il->ij',Tx,MX,F); Nx=np.einsum('ijk,kl,l->ij',Tx,N,u); g=(1+al)*(d-1+Nuu)-np.einsum('ij,jk,ik->i',F+u,N,F+u)
    A=(lin(phi)*(d-2+Nv)-lin(y-Nx)+al*lin(kap)).sum(); W=((2*d-3)*(a+b)*ar-2*(d-1)*lin(y)).sum(); right=A+((2*d-3)*a*ar-lin(Nx)+lin(kap)*(1-al)+lin(phi)*g).sum()-Nuu*V
    rid=0.
    for i in range(len(T)):
        for k in range(d):
            j=H.neighbors[i,k]
            if j<i: continue
            c=np.clip(F[i]@F[j],-1,1)
            if c>1-1e-13: continue
            G=P[np.delete(T[i],k)]; vol=simplex_vol(G) if d>2 else 1.; f=b-G@u; kk=(G@MX)@(F[i]+F[j]); n=len(G); rid+=np.sqrt((1-c)/(1+c))*vol*(f.sum()*kk.sum()+(f*kk).sum())/(n*(n+1))
    sg=min((g-(1+al)*(d-3+Nuu)).min(),(a-Nx).min(),a*b-Nuu,S/d-V,kap.min(),A/S); return abs(A-rid)/S,abs(W-right)/S,sg,W/S/(a+b)
if __name__=="__main__":
    print('Curated by Paata Ivanisvili')
    for d in (2,3,4,5):
        e1=e2=0.; sg=9.; wm=9.; n=0; t0=time.time()
        while time.time()-t0<10:
            P,C,l=body(d); u=np.eye(d)[0]
            try: x=terms(P,C,l,u)
            except Exception: continue
            n+=1; e1=max(e1,x[0]); e2=max(e2,x[1]); sg=min(sg,x[2]); wm=min(wm,x[3])
        best=-9; t0=time.time(); k=0
        def rat(P):
            H,T,F,h,ar,m=data(P); q=P[:,0]; return (ar@m[:,0])/ar.sum()/(q.max()-q.min())
        while time.time()-t0<20:
            P,C,l=body(d); nc=len(C)
            try: cur=rat(P)
            except Exception: continue
            st=.3
            for it in range(300):
                Q=P.copy(); Q[nc:]+=st*rng.normal(size=Q[nc:].shape)*(rng.random((len(P)-nc,1))<.4)*np.r_[rng.choice([1,.1,.01]),np.ones(d-1)]
                if rng.random()<.3: Z=np.diag(np.r_[1-st*rng.random(),np.ones(d-1)]); Q=Q@Z; 
                r=np.linalg.norm(Q,axis=1); Q[nc:]/=np.maximum(1,r[nc:])[:,None]; c0=Q[:nc]/r[:nc,None]
                if nnls(np.vstack([c0.T,np.ones(nc)]),np.r_[np.zeros(d),1.])[1]>1e-9: continue
                Q[:nc]=c0
                try: z=rat(Q)
                except Exception: continue
                k+=1
                if z>cur: P,cur=Q,z
                else: st*=.985
            best=max(best,cur)
        print('d=%d: %d tests, error of (1) %.1e, of (2) %.1e, smallest value of the signed quantities in (1),(3) %.1e (>= 0 up to rounding), smallest slack W/(S w) %.2e (> 0); %d evaluations: largest <c-o,u>/w = %.4f, bound %.4f'%(d,n,e1,e2,sg,wm,k,best,(2*d-3)/(2*d-2)),flush=True)
