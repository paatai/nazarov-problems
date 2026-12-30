# Curated by Paata Ivanisvili
# Test of Proposition 10 of constructor_A.md: solve (6.2) on a truncated lattice, then check the CLAIM in physical space:
# the mean of (d_u g - m(u))^2 over the lines <y,u>=z does not depend on z (Gaussian-window averages, no use of (6.1)).
import numpy as np, itertools, sys
n=int(sys.argv[1]) if len(sys.argv)>1 else 6; Lc=3; M=float(sys.argv[2]) if len(sys.argv)>2 else 400.0
rng=np.random.default_rng(1); x=np.sort(rng.uniform(0,1,n)+np.arange(n)*0.9)[::-1]; y=rng.normal(size=n); eta=float(sys.argv[3]) if len(sys.argv)>3 else 0.35
a=np.c_[x,eta*y]
rngs=[range(-Lc,Lc+1)]*(n-1)
V=np.array([v for v in itertools.product(*rngs) if 0<(sum(map(abs,v))+abs(sum(v)))//2<=Lc],int)
V=np.c_[V,-V.sum(1)]; xi=V @ a; U=xi/np.linalg.norm(xi,axis=1)[:,None]
nz=(V!=0).sum(1); inA=(nz==2)&(V.max(1)==-V.min(1)); k=V.max(1)*inA
first=np.array([np.nonzero(v)[0][0] for v in V]); sg=np.sign(V[np.arange(len(V)),first])  # +1 for i<j orientation
half=np.where(U[:,0]>0,1.0,-1.0)
size=4*Lc+1; shape=(size,)*(n-1); idx=tuple((V[:,j]%size) for j in range(n-1))
def T(q):                                       # Fourier coefficients of grad g (x) grad g, grad g=-sum q u e^{i xi y}
    F=[np.zeros(shape) for _ in range(2)]
    for c in (0,1): F[c][idx]=q*U[:,c]
    h=[np.fft.rfftn(f) for f in F]
    t=[np.fft.irfftn(h[i]*h[j],shape,axes=tuple(range(n-1)))[idx] for i,j in ((0,0),(0,1),(1,1))]
    return t[0]*U[:,0]**2+2*t[1]*U[:,0]*U[:,1]+t[2]*U[:,1]**2      # B(q,q)_nu
base=inA&(k==1); q=np.where(base,sg,0.0).astype(float)
key={tuple(v):i for i,v in enumerate(V)}
par=np.array([key[tuple((v//kk)*s)] if A else -1 for v,kk,s,A in zip(V,np.maximum(k,1),sg,inA)])
for it in range(200):
    B=T(q); m=np.where(inA,sg*(-0.5*B[par]),half*M)              # m(u_nu); for A the value m_ij of the primitive vector
    new=np.where(base,sg,-B/(2*m)); d=np.max(abs(new-q)); q=new
    if d<1e-14: break
mij=(-0.5*T(q))[base&(sg>0)]
print("n=%d modes=%d iterations=%d change=%.1e  m_ij in [%.3f, %.3f], predicted about -(n-2)=%d; sum|q| off A=%.2e"%(n,len(V),it,d,mij.min(),mij.max(),-(n-2),abs(q[~inA]).sum()))
# (i) sign convention of (6.1) on three modes: mean over the line = const + sum_{nu || u} (B_nu + 2 m(u) q_nu) e^{i|xi|z}
def linemean(u,mu,z,XI,UU,qq,R=3000.0,step=0.1):
    s=np.arange(-6*R,6*R,step); w=np.exp(-s*s/(2*R*R)); w/=w.sum(); p=np.array([-u[1],u[0]]); val=np.zeros(len(s))
    for i in range(len(qq)):
        if qq[i]!=0: val-=2*qq[i]*(UU[i] @ u)*np.cos(z*(XI[i] @ u)+s*(XI[i] @ p))      # half of the modes, factor 2
    return np.sum(w*(val-mu)**2)
X3=np.array([[1.0,0.31],[0.7,-0.52]]); X3=np.vstack([X3,X3.sum(0)]); U3=X3/np.linalg.norm(X3,axis=1)[:,None]; q3=np.array([0.8,-0.5,0.3]); mu=0.7
u=U3[2]; w=np.linalg.norm(X3[2]); B3=2*(U3[0] @ u)*(U3[1] @ u)*q3[0]*q3[1]; z=np.linspace(0,2*np.pi/w,9)[:-1]
r=np.array([linemean(u,mu,t,X3,U3,q3) for t in z]); c1=2*np.mean(r*np.cos(w*z))
print("three modes: amplitude of cos(|xi|z): measured %.8f, predicted 2(B+2mq)=%.8f"%(c1,2*(B3+2*mu*q3[2])))
# (ii) the solution of (6.2)
B=T(q); H=np.nonzero(sg>0)[0]
for lab,i in (("A",np.nonzero(base&(sg>0))[0][0]),("A",np.nonzero(base&(sg>0))[0][3]),("not A",np.argmax(np.where(inA,0,abs(q))))):
    u=U[i]; mu=(-0.5*B[i]) if inA[i] else half[i]*M
    r=np.array([linemean(u,mu,t,xi[H],U[H],q[H]) for t in (0.0,0.37,1.1,2.9)]); r0=np.array([linemean(u,0.0,t,xi[H],U[H],q[H]) for t in (0.0,0.37,1.1,2.9)])
    print(lab,"nu=",V[i],"m(u)=%.4f"%mu,"line means minus the first:",np.round(r-r[0],4),"; with m=0:",np.round(r0-r0[0],4))
