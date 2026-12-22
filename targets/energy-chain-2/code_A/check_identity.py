"""Curated by Paata Ivanisvili.  Checks (evidence only) of two exact identities of constructor_A.md:
(i) formula (9.7) with all boundary terms, for random states and random slopes xi_k in {1,-9};
(ii) the averaged increment (7.2)/(7.3) along a computed solution of the chain, including the region x<-1."""
import numpy as np, sympy as sp
rng=np.random.default_rng(3)
S=lambda v: np.where(v<=2,v,2+2*np.log(np.maximum(v,2)/2)); Sp=lambda v: np.where(v<=2,1.0,2/np.maximum(v,2))
q=lambda v: np.where(v<=2,.5*v*v,4*v-6); g=lambda v: np.where(v<=2,2/3*v**3-3*v*v+7/3,-13/3)
def F(a,b,kap,Lam,xi):
    e=np.exp(-(b*b-xi)/kap)
    return Lam*((2*a*a*b-2)*(1-S(a))+kap*(Sp(a)*a*b-e*Sp(b)*a*a)+kap*(q(a)-1.5)-kap*e*(q(b)-1.5))+2*a*a*b-2-3*kap*(1-e)+g(a)-e*g(b)
worst=0
for rep in range(2000):
    n=rng.integers(1,12); kap=10**rng.uniform(1,4); Lam=10**rng.uniform(0,2); sig=rng.uniform(0,3)
    v=np.abs(rng.normal(size=n+3))*10**rng.uniform(-1,.7)          # sites k1-1,...,k2+2 ; k1<->index 1, k2<->index n
    xi=np.where(rng.random(n+3)<.5,1.0,-9.0)                          # xi[k] links k-1 to k
    phi=np.empty(n+2); phi[0]=1.0
    for k in range(1,n+2): phi[k]=phi[k-1]*np.exp(-(v[k]**2-xi[k])/kap)
    k=np.arange(1,n+1); Pi=v[k]**2*v[k+1]; dv=v[k-1]**2-v[k]*v[k+1]
    lhs=(phi[k]*(2*Pi-2-sig)*(1+Lam*(1-S(v[k])))-kap*phi[k]*Lam*Sp(v[k])*dv).sum()
    J=(phi[k]*(1+Lam*(1-S(v[k])))).sum()
    H=lambda x: Lam*kap*(q(x)-1.5)-3*kap+g(x)
    B=-kap*Lam*phi[1]*Sp(v[1])*v[0]**2+kap*Lam*phi[n+1]*Sp(v[n+1])*v[n]**2-phi[1]*H(v[1])+phi[n+1]*H(v[n+1])
    rhs=(phi[k]*F(v[k],v[k+1],kap,Lam,xi[k+1])).sum()-sig*J+B
    scale=np.abs(phi[k]).sum()*(1+Lam*kap*(1+v.max()**3))
    worst=max(worst,abs(lhs-rhs)/scale)
print("(9.7): largest relative residual over 2000 random states: %.2e"%worst)
# (ii)
N=400; dt=0.01; T=60.0; u=(rng.random(N)<.5)*1.0; f=lambda t: float(int(t/7)%2==0)
def rhs_(u,fv):
    d=np.empty_like(u); d[0]=fv-u[0]*u[1]; d[1:-1]=u[:-2]**2-u[1:-1]*u[2:]; d[-1]=0; return d
steps=int(round(T/dt)); U=np.empty((steps+1,N)); U[0]=u; ff=np.empty(steps+1)
for s in range(steps):
    fv=f(s*dt+1e-9); ff[s]=fv; k1=rhs_(u,fv); k2=rhs_(u+.5*dt*k1,fv); k3=rhs_(u+.5*dt*k2,fv); k4=rhs_(u+dt*k3,fv); u=u+dt/6*(k1+2*k2+2*k3+k4); U[s+1]=u
ff[-1]=ff[-2]
Qm=np.concatenate([[0],-2*np.cumsum(.5*dt*(ff[:-1]*U[:-1,0]+ff[:-1]*U[1:,0]))])
Q=np.concatenate([Qm[:,None],Qm[:,None]+np.cumsum(U**2,axis=1)],axis=1)   # column j <-> site j-1
def Qx(x,it): x=np.maximum(np.asarray(x,float),-1.0); return np.interp(x,np.arange(-1,N),Q[it])
for (y,s,X,t0,h) in ((-1,0.0,140,45.0,4),(5,10.0,150,55.0,5),(60,5.0,190,45.0,4)):
    tau=t0-s; qp=(X-y+h)/(tau-h); eta=np.arange(int(h/dt)+1)*dt; wt=np.full(eta.size,dt/h); wt[[0,-1]]/=2
    th=(np.arange(400)+.5)*h/400
    lhs=sum(w*(Qx(X+th,int(round((t0-h+e)/dt))).mean()-Qx(y-h+th,int(round((s+e)/dt))).mean()) for w,e in zip(wt,eta))
    xs=np.arange(-20,N-50,0.05)+.025; tot=0; massx=0
    for it in range(int(round(s/dt)),int(round(t0/dt))+1,4):
        r=it*dt; lo=np.maximum.reduce([np.zeros_like(xs),np.full_like(xs,r-t0+h),r-s-(xs-y+h)/qp]); hi=np.minimum.reduce([np.full_like(xs,h),np.full_like(xs,r-s),r-s-(xs-y)/qp])
        om=np.maximum(hi-lo,0)/h**2; massx+=om.sum()*.05*4*dt
        ks=np.arange(0,N-60); ob=np.array([om[(xs>k-1)&(xs<k)].sum()*.05 for k in ks[:1]]);
        cell=np.floor(xs).astype(int)+1; frac=xs-np.floor(xs)
        barom=np.bincount(np.maximum(cell,-1)+1,weights=om*(cell>=0)*.05,minlength=N+5)[1:]     # index k
        hat=np.zeros(N+5); m=np.floor(xs).astype(int)
        ok=m>=0; np.add.at(hat,m[ok],(om*(1-frac)*.05)[ok]); ok=m+1>=0; np.add.at(hat,m[ok]+1,(om*frac*.05)[ok])
        v=U[it]; P=v[:-1]**2*v[1:]; n=N-60
        neg=0.0; m1=m==-1; neg-=2*(om*(1-frac)*.05)[m1].sum()*ff[it]*v[0]; neg-=2*(om*.05)[m<-1].sum()*ff[it]*v[0]
        tot+=((qp*barom[:n]*v[:n]**2-2*hat[:n]*P[:n]).sum()+neg)*4*dt
    print("(7.2): y=%d s=%g X=%d t0=%g h=%d  averaged increment %.4f, double integral %.4f (mass of omega %.3f, tau-h=%.3f)"%(y,s,X,t0,h,lhs,tot,massx,tau-h))
# exact expansions of Section 8
x,z,v=sp.symbols('x z v',positive=True); A,Bb=2-x,2+z
print("8.2:",sp.simplify(A*Bb-2/Bb*A**2+A**2/2-4*Bb+6+2*z**2/(z+2)+x*z+x**2/2-x*z*(x-4)/(z+2)))
Up=8-15/v-6/v**2+4/v**3-12*sp.log(v/2); print("8.6:",sp.simplify(v**4*sp.diff(Up,v)-(15*v**2+12*v-12*v**3-12)))
