# Curated by Paata Ivanisvili
# Finite model of the theorem: hard discs on a square velocity lattice (d = 2, half-integer velocities, so xi != 0), exact conservation of
# mass, momentum, energy; collision rate |v-v*| shared equally among all lattice outcomes; plus kappa*(M[f]-f) as in (E_n).
# 1. all Maxwellians with the fluxes J of a given M_-   2. Morse indices of the rest points (the index argument needs |k_- - k_+| = 1)
# 3. the profile xi f' = Q(f,f)/rho + kappa(M[f]-f)/1 in the mass coordinate s (upwind differences, Newton with pseudo time)
# 4. checks: positivity, constant fluxes, decreasing entropy flux, sup int |v|^2 f / P.
import numpy as np, sys
from scipy import sparse, optimize
m=int(sys.argv[1]); um=float(sys.argv[2]); Tm=float(sys.argv[3]); kappa=float(sys.argv[4]); Ls=float(sys.argv[5]); Nx=int(sys.argv[6])
g=np.arange(-m,m)+0.5; X,Y=np.meshgrid(g,g,indexing='ij'); xi=X.ravel(); eta=Y.ravel(); K=len(xi); idx={(a,b):k for k,(a,b) in enumerate(zip(xi,eta))}
# collisions: rectangles
cols=[]; pairs={}
for i in range(K):
    for j in range(i+1,K):
        key=(xi[i]+xi[j],eta[i]+eta[j],xi[i]**2+eta[i]**2+xi[j]**2+eta[j]**2); pairs.setdefault(key,[]).append((i,j))
I=[];J_=[];Kk=[];Ll=[];W=[]
for key,ps in pairs.items():
    n=len(ps)
    for a in range(n):
        for b in range(a+1,n):
            (i,j),(k,l)=ps[a],ps[b]; I.append(i);J_.append(j);Kk.append(k);Ll.append(l); W.append(np.hypot(xi[i]-xi[j],eta[i]-eta[j])/n)
I,J_,Kk,Ll,W=map(np.array,(I,J_,Kk,Ll,W)); Nc=len(W)
B=sparse.csr_matrix((np.concatenate([W,W,-W,-W]),(np.concatenate([I,J_,Kk,Ll]),np.tile(np.arange(Nc),4))),shape=(K,Nc))
Phi=np.stack([np.ones(K),xi,xi**2+eta**2]); 
def Q(f): return B@(f[Kk]*f[Ll]-f[I]*f[J_])
def dQ(f):
    r=np.tile(np.arange(Nc),4); D=sparse.csr_matrix((np.concatenate([f[Ll],f[Kk],-f[J_],-f[I]]),(r,np.concatenate([Kk,Ll,I,J_]))),shape=(Nc,K)); return (B@D).toarray()
def Max(al): return np.exp(al@Phi)
def flux(f): return (Phi*xi)@f
def maxw_of(f,al0=None):
    mom=Phi@f; al=np.array([np.log(mom[0]/K),0,-0.05]) if al0 is None else al0.copy()
    for _ in range(100):
        M=Max(al); r=Phi@M-mom; H=(Phi*M)@Phi.T; d=np.linalg.solve(H,r); t=1
        F=lambda a: np.exp(a@Phi).sum()-a@mom
        while F(al-t*d)>F(al)-1e-4*t*(r@d)+1e-13*abs(F(al)) and t>1e-9: t/=2
        al=al-t*d
        if abs(r).max()<1e-12*mom.max(): break
    return al
f0=np.exp(-((xi-um)**2+eta**2)/2/Tm); alm=np.array([-(um**2)/2/Tm,um/Tm,-1/2/Tm]); alm[0]-=np.log(f0.sum()); Mm=Max(alm); J=flux(Mm)
# all Maxwellians with flux J: scan beta, kappa
sols=[]
rng=np.random.default_rng(0)
def F(p):
    M=np.exp(np.clip(p@Phi,-200,200)); return (flux(M)-J)/J
for t in range(400):
    T=10**rng.uniform(-0.6,1.2); u=rng.uniform(-1,1.2)*um; p0=np.array([0,u/T,-1/2/T]); M=np.exp(p0@Phi-np.max(p0@Phi)); p0[0]-=np.max(p0@Phi)+np.log(abs(flux(M)[0])/J[0]+1e-300)
    s=optimize.root(F,p0,tol=1e-12)
    if s.success and abs(F(s.x)).max()<1e-9 and not any(np.allclose(s.x,q,rtol=1e-5) for q in sols): sols.append(s.x)
sols.sort(key=lambda p: Max(p).sum())
hf=lambda f: np.sum(xi*f*np.log(f))
print(f"velocities {K}, collisions {Nc}, Maxwellians with flux J: {len(sols)}")
for p in sols:
    M=Max(p); rho=M.sum(); u=(xi*M).sum()/rho; T=((xi-u)**2@M+eta**2@M)/2/rho
    L=(dQ(M)/rho+kappa*((M*Phi.T@np.linalg.solve((Phi*M)@Phi.T,Phi)[...,:].reshape(1,-1).reshape(3,K).T.T.T if False else (M[:,None]*(Phi.T@np.linalg.solve((Phi*M)@Phi.T,Phi))))-np.eye(K)))/xi[:,None]
    # restrict to {q : sum xi Phi q = 0} and even in eta
    ev=np.array([[1.0 if k==idx[(a,b)] or k==idx[(a,-b)] else 0 for k in range(K)] for a in g for b in g if b>0]).T; ev/=np.linalg.norm(ev,axis=0)
    C=(Phi*xi)@ev; U,Sg,Vt=np.linalg.svd(C); N=ev@Vt[3:].T; w=np.linalg.eigvals(N.T@L@N)
    print(f"  rho={rho:.4f} u={u:.4f} T={T:.4f} Mach={u/np.sqrt(2*T):.3f} h={hf(M):.5f}  dim W^u={np.sum(w.real>1e-9)} dim W^s={np.sum(w.real<-1e-9)} min|Re|={abs(w.real).min():.4f}")
if len(sols)!=2: sys.exit()
Mm,Mp=Max(sols[0]),Max(sols[1])
if hf(Mm)<hf(Mp): Mm,Mp=Mp,Mm
# reduced variables: even in eta
ku=[idx[(a,b)] for a in g for b in g if b>0]; kd=[idx[(a,-b)] for a in g for b in g if b>0]; n=len(ku); E=np.zeros((K,n)); E[ku,range(n)]=1; E[kd,range(n)]=1
x_=xi[ku]; ds=Ls/Nx
def rhs(f): 
    rho=f.sum(); al=maxw_of(f,rhs.al) if kappa>0 else None
    if kappa>0: rhs.al=al
    return Q(f)/rho+(kappa*(Max(al)-f) if kappa>0 else 0)
rhs.al=None
def jac(f):
    rho=f.sum(); A=dQ(f)/rho-np.outer(Q(f)/rho**2,np.ones(K))
    if kappa>0: M=Max(rhs.al); A=A+kappa*(M[:,None]*(Phi.T@np.linalg.solve((Phi*M)@Phi.T,Phi))-np.eye(K))
    return A
s=(np.arange(Nx)+0.5)*ds; th=0.5*(1+np.tanh((s-Ls/2)/ (0.03*Ls))); f=np.array([(1-t)*Mm[ku]+t*Mp[ku] for t in th])
ap=np.maximum(x_,0)/ds; am=np.maximum(-x_,0)/ds; dt=0.2
def solve_step(f,dt):
    R=np.empty_like(f); D=[]; rhs.al=None
    for i in range(Nx):
        full=E@f[i]; r=rhs(full)[ku]; A=(jac(full)@E)[ku]
        l=f[i-1] if i>0 else Mm[ku]; rr=f[i+1] if i<Nx-1 else Mp[ku]
        R[i]=-ap*(f[i]-l)-am*(f[i]-rr)+r; D.append(np.diag(1/dt+ap+am)-A)
    # block Thomas: -diag(ap) d_{i-1} + D_i d_i - diag(am) d_{i+1} = R_i
    c=[None]*Nx; y=[None]*Nx
    for i in range(Nx):
        M_=D[i] if i==0 else D[i]-ap[:,None]*c[i-1]; rr=R[i] if i==0 else R[i]+ap*y[i-1]
        sol=np.linalg.solve(M_,np.column_stack([np.diag(am),rr])); c[i]=sol[:,:-1]; y[i]=sol[:,-1]
    d=np.empty_like(f); d[-1]=y[-1]
    for i in range(Nx-2,-1,-1): d[i]=y[i]+c[i]@d[i+1]
    return d,abs(R).max()
for it in range(80):
    d,res=solve_step(f,dt); t=1.0
    while np.any(f+t*d<=0.05*f): t*=0.5
    f=f+t*d; dt=min(dt*(2.0 if t==1 else 0.5),200.0)
    if res<1e-10: break
fl=np.array([(Phi*xi)@(E@f[i]) for i in range(Nx)]); 
# upwind fluxes are exactly constant: xi+ f_i + xi- f_{i+1}
fu=np.array([(Phi*np.maximum(xi,0))@(E@f[i])-(Phi*np.maximum(-xi,0))@(E@f[i+1]) for i in range(Nx-1)])
hs=np.array([hf(E@f[i]) for i in range(Nx)]); rho=np.array([2*f[i].sum() for i in range(Nx)]); m2=np.array([((xi**2+eta**2)@(E@f[i])) for i in range(Nx)]); Pn=J[1]
Tx=np.array([(((xi-J[0]/r)**2)@(E@q))/r for q,r in zip(f,rho)]); Ty=np.array([((eta**2)@(E@q))/r for q,r in zip(f,rho)])
print(f"iterations {it+1}, residual {res:.1e}, min f = {f.min():.2e}; relative variation of the upwind fluxes {abs(fu/J-1).max():.1e}, of the nodal fluxes {abs(fl/J-1).max():.1e}")
print(f"distance to M_- at the left end {abs(f[0]-Mm[ku]).max():.1e}, to M_+ at the right end {abs(f[-1]-Mp[ku]).max():.1e}")
print(f"entropy flux: from {hs[0]:.4f} to {hs[-1]:.4f}, largest increase between neighbours {np.diff(hs).max():.1e}")
print(f"sup int |v|^2 f / P = {(m2/Pn).max():.3f} (at M_-: {m2[0]/Pn:.3f}, at M_+: {m2[-1]/Pn:.3f}); max T_x/T_+ = {Tx.max()/Tx[-1]:.3f}, max T_y/T_+ = {Ty.max()/Ty[-1]:.3f}")
j=np.argmin(abs(rho-(rho[0]+rho[-1])/2)); print("rho on the profile:",np.round(rho[max(0,j-60):j+61:12],3))
