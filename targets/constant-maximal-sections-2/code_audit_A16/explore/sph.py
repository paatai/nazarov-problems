# Curated by Paata Ivanisvili
# Search for smooth odd solutions of V_phi = const on S^2 in classes with a large rotation group (icosahedral, octahedral, tetrahedral, D_n).  Own program (exploration, numerical).
# V = A - 2 pi s^2, s_l = P_l'(0) phi_l, A_n = nu_n D_n, nu_n = 2 pi int_0^1 t P_n(t) dt, D = X^2/2 - phi Z/2 - phi X + (Lap^2/4+Lap/2)(phi^2), X=Lap phi, Z=Lap^2 phi.
import numpy as np, sys, time
from numpy.polynomial.legendre import leggauss
def rot(ax,t):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def close(gens):
    G=[np.eye(3)]; i=0
    while i<len(G):
        for g in gens:
            h=G[i]@g
            if not any(np.abs(h-k).max()<1e-8 for k in G): G.append(h)
        i+=1
    return np.array(G)
def group(name):
    if name=="I":
        th=np.arctan(2.0)                       # angle between neighbouring 5-fold axes
        return close([rot([0,0,1],2*np.pi/5),rot([np.sin(th),0,np.cos(th)],2*np.pi/5)]),5
    if name=="O": return close([rot([0,0,1],np.pi/2),rot([1,0,0],np.pi/2)]),4
    if name=="T": return close([rot([0,0,1],np.pi),rot([1,1,1],2*np.pi/3)]),2
    if name[0]=="C": n=int(name[1:]); return close([rot([0,0,1],2*np.pi/n)]),n
    if name[0]=="D": n=int(name[1:]); return close([rot([0,0,1],2*np.pi/n),rot([1,0,0],np.pi)]),n
class Sph:
    def __init__(s,name,L,seed=0):
        G,q=group(name); s.G=G; s.L=L; nG=len(G); N=2*L
        zz,wz=leggauss(2*L+2); k=zz>0; zz,wz=zz[k],2*wz[k]                      # all integrands are even
        M=int(np.floor(4*L/q))+2; ph=2*np.pi/q*(np.arange(M)+0.5)/M
        z=np.repeat(zz,M); p=np.tile(ph,len(zz)); r=np.sqrt(1-z*z); s.x=np.stack([r*np.cos(p),r*np.sin(p),z],1); s.w=np.repeat(wz,M)/M/2     # normalised measure
        rng=np.random.default_rng(12345); rmax=int(2*(2*N+1)/nG)+6; y=rng.normal(size=(rmax,3)); y/=np.linalg.norm(y,axis=1)[:,None]
        gy=np.einsum('gij,aj->agi',G,y)                                       # a,g,3
        # Legendre sums F_l,a(x)=mean_g P_l(<x,g y_a>)
        nodes=len(s.w); F=np.zeros((N+1,nodes,rmax)); Gr=np.zeros((N+1,rmax,rmax))
        for a in range(rmax):
            t=s.x@gy[a].T; p0=np.ones_like(t); p1=t.copy(); F[0,:,a]=1; F[1,:,a]=p1.mean(1)
            u=np.einsum('bi,gi->bg',y,gy[a]); q0=np.ones_like(u); q1=u.copy(); Gr[0,:,a]=1; Gr[1,:,a]=q1.mean(1)
            for l in range(2,N+1):
                p0,p1=p1,((2*l-1)*t*p1-(l-1)*p0)/l; F[l,:,a]=p1.mean(1); q0,q1=q1,((2*l-1)*u*q1-(l-1)*q0)/l; Gr[l,:,a]=q1.mean(1)
        s.B=[];s.lb=[];s.P=[];s.np_=[]
        for l in range(1,N+1):
            if l%2==1 and (l>L or l<3): continue
            g=(Gr[l]+Gr[l].T)/2/(2*l+1); ev,U=np.linalg.eigh(g); k=ev>1e-9*max(ev.max(),1e-3/(2*l+1))
            if not k.any() or ev.max()<1e-10/(2*l+1): continue
            E=F[l]@(U[:,k]/np.sqrt(ev[k]))                                     # orthonormal in L^2(normalised measure)
            if l%2==1: s.B.append(E); s.lb+= [l]*E.shape[1]
            else: s.P.append(E); s.np_+=[l]*E.shape[1]
        s.B=np.concatenate(s.B,1); s.P=np.concatenate(s.P,1); s.lb=np.array(s.lb,float); s.np_=np.array(s.np_,float)
        s.lam=s.lb*(s.lb+1); s.N=s.np_*(s.np_+1)
        dP0={1:1.0}                                                              # P_l'(0) for odd l
        for l in range(3,L+1,2): dP0[l]=-dP0[l-2]*l/(l-1.0)
        s.mu=np.array([dP0[int(l)] for l in s.lb])
        nu={0:0.5}; Pn0=1.0                                                       # int_0^1 t P_n dt = -P_n(0)/((n-1)(n+2)) for even n>=2
        for n in range(2,N+1,2): Pn0*=-(n-1.0)/n; nu[n]=-Pn0/((n-1.0)*(n+2.0))
        s.nu=2*np.pi*np.array([nu[int(n)] for n in s.np_]); s.PW=(s.P*s.w[:,None]).T
        s.n=len(s.lb); s.m=len(s.np_)
    def V(s,c,jac=False):
        f=s.B@c; X=s.B@(-s.lam*c); Z=s.B@(s.lam**2*c); m=s.B@(s.mu*c)
        a=s.PW@(0.5*X*X-0.5*f*Z-f*X); b=s.PW@(f*f); d=s.PW@(m*m); k1=0.25*s.N**2-0.5*s.N
        Vn=s.nu*(a+k1*b)-2*np.pi*d
        # mean of V : nu_0 D_0 - 2 pi mean s^2, D_0 = mean |grad f|^2 = sum lam c^2
        V0=np.pi*np.sum(s.lam*c*c)-2*np.pi*np.sum((s.mu*c)**2)
        if not jac: return Vn,V0
        # derivative wrt c_j: a: (X*Xj - .5 f Zj - .5 Z fj - f Xj - X fj), fj=B_j, Xj=-lam_j B_j, Zj=lam_j^2 B_j
        T1=s.PW@(X[:,None]*s.B); T2=s.PW@(f[:,None]*s.B); T3=s.PW@(Z[:,None]*s.B); T4=s.PW@(m[:,None]*s.B)
        Ja=-T1*s.lam-0.5*T2*s.lam**2-0.5*T3+T2*s.lam-T1
        J=s.nu[:,None]*(Ja+k1[:,None]*2*T2)-4*np.pi*T4*s.mu
        g0=2*np.pi*s.lam*c-4*np.pi*s.mu**2*c
        return Vn,V0,J,g0
    def lm(s,c,sigma,it=300,tol=1e-8):
        W=s.N**(sigma/2); lam=1e-3; Vn,V0,J,g0=s.V(c,True); r=W*Vn/V0; f=r@r
        for k in range(it):
            Jr=(W[:,None]*J)/V0-np.outer(r,g0)/V0; A=Jr.T@Jr; g=Jr.T@r; dg=np.diag(A).copy(); ok=False
            for t in range(14):
                d=-np.linalg.solve(A+lam*np.diag(dg+1e-3*dg.mean()),g); c2=c+d; Vn2,V02=s.V(c2)
                if V02>0:
                    r2=W*Vn2/V02; f2=r2@r2
                    if f2<f: ok=True; break
                lam*=4
            if not ok: break
            rel=(f-f2)/f; c=c2/np.sqrt(V02); lam=max(lam/6,1e-13); Vn,V0,J,g0=s.V(c,True); r=W*Vn/V0; f=r@r
            if rel<tol or f<1e-22: break
        return c,f
if __name__=="__main__":
    name=sys.argv[1]; L=int(sys.argv[2]); sigma=float(sys.argv[3]); seeds=int(sys.argv[4]); t=time.time(); S=Sph(name,L)
    print(name,"L",L,"order",len(S.G),"unknowns",S.n,"equations",S.m,"nodes",len(S.w),"setup %.1fs"%(time.time()-t),flush=True)
    # orthonormality check
    print("   check: |P^T W P - 1| = %.1e , |B^T W B -1| = %.1e"%(np.abs(S.PW@S.P-np.eye(S.m)).max(),np.abs((S.B*S.w[:,None]).T@S.B-np.eye(S.n)).max()))
    best=[]
    for sd in range(seeds):
        rng=np.random.default_rng(sd); dec=rng.uniform(1.0,3.5); l0=S.lb.min(); c=rng.normal(size=S.n)*(S.lb/l0)**(-dec)
        c,f=S.lm(c,sigma,it=250); e=S.lam*c*c; e/=e.sum(); best.append((f,sd,(S.lb*e).sum(),[float("%.1e"%e[(S.lb>=a)&(S.lb<a+L/6)].sum()) for a in np.arange(0,L,L/6)]))
    best.sort(key=lambda b:b[0])
    for b in best[:4]: print("   f_%g=%.4g seed %d mean l %.1f gradient energy by sixths"%(sigma,b[0],b[1],b[2]),b[3])
    print("   time %.0fs"%(time.time()-t),flush=True)
