# Finite velocity model of Section 4 on a coarse lattice (evidence only):
# conservation laws, H-theorem, closed supports (Lemma 4), equilibria with fluxes (1,1,e),
# dimensions of the unstable spaces (Lemma 7: k at the supersonic, k-1 at the subsonic equilibrium)
import numpy as np, itertools, sys, functools
print=functools.partial(print,flush=True)
h=0.4; X=2.2; Mq=12; delta=0.02
xs=[h*(j+0.5) for j in range(-10,10) if abs(h*(j+0.5))<=X+1e-9]
Z=[(i,m) for i in range(len(xs)) for m in range(Mq+1)]
xi=np.array([xs[i] for i,m in Z]); q=np.array([h*h*m for i,m in Z]); N=len(Z)
ix=np.array([int(round(x/h-0.5)) for x in xi]); im=np.array([m for i,m in Z])
index={(ix[a],im[a]):a for a in range(N)}
th=(np.arange(12)+0.5)*np.pi/12; c=np.cos(th)
def pd(t,u): return (np.exp(-(t-u)**2/4/delta)+np.exp(-(t+u)**2/4/delta))/np.sqrt(4*np.pi*delta)
quads=[];wt=[]
cache={}
def kap(m1,m2,m3,m4):
    A=tuple(sorted((m1,m2)));B=tuple(sorted((m3,m4)));key=(A,B) if A<=B else (B,A)
    if key not in cache:
        (a,b),(p,r)=key; a,b,p,r=[h*h*y for y in (a,b,p,r)]
        t=a+b+2*np.sqrt(a*b)*c; u=p+r+2*np.sqrt(p*r)*c
        cache[key]=2*pd(t[:,None],u[None,:]).mean()
    return cache[key]
for a in range(N):
    for b in range(N):
        k=ix[a]+ix[b]
        for d in range(N):
            j=k-ix[d]
            # xi^2=h^2(n^2+n+1/4)
            m=im[a]+im[b]-im[d]+(ix[a]**2+ix[a]+ix[b]**2+ix[b]-ix[d]**2-ix[d]-j**2-j)
            e=index.get((j,m))
            if e is not None: quads.append((a,b,d,e)); wt.append(kap(im[a],im[b],im[d],im[e]))
Q=np.array(quads); K=np.array(wt)*h**6
print('velocities',N,'quadruples',len(Q),'min kernel',K.min()/h**6)
def coll(G):
    r=K*(G[Q[:,2]]*G[Q[:,3]]-G[Q[:,0]]*G[Q[:,1]])
    return np.bincount(Q[:,0],r,N)
psi=np.stack([np.ones(N),xi,xi*xi+q],1)
rng=np.random.default_rng(0); G=rng.uniform(0,1,N); C=coll(G)
print('conservation (relative)',np.abs(psi.T@C)/np.abs(C).sum(),' entropy: sum Q log G =',float(C@np.log(G)))
# closed supports
def closure(A):
    A=set(A)
    while True:
        s=np.zeros(N,bool); s[list(A)]=True
        ok=s[Q[:,0]]&s[Q[:,1]]; B=set(Q[ok,2])|set(Q[ok,3])|A
        if len(B)==len(A): return A
        A=B
full=0;cnt=0;small=set()
axis=[a for a in range(N) if im[a]==0]
pairs=[(a,b) for a in axis for b in axis if a<=b]+[tuple(p) for p in rng.integers(0,N,(60,2))]+[(a,a) for a in rng.integers(0,N,20)]
for a,b in pairs:
    A=closure([a,b]); cnt+=1
    if len(A)==N: full+=1
    else: small.add(frozenset(A))
print('pairs tested',cnt,'with full closure',full,'; other closed sets',len(small))
for A in sorted(small,key=lambda A:sorted(A)):
    A=sorted(A)
    if len(A)<=4:
        best=-9.
        for w in itertools.product(np.linspace(0,1,6),repeat=len(A)):
            f=np.array(w); j=(f*xi[A]).sum(); P=(f*xi[A]**2).sum(); E=(f*xi[A]*(xi[A]**2+q[A])).sum()
            if P>0 and j>0: best=max(best,(j*E-P*P)/P**2)
        if len(A)>1: print('  closed set',[(round(float(xi[a]),1),round(float(q[a]),2)) for a in A],'max (jE-P^2)/P^2 = %.3f'%best)
    else: print('  closed set of size',len(A))
# equilibria with fluxes (1,1,e)
def flux(a): 
    M=np.exp(psi@a); return h**3*(psi*(xi*M)[:,None]).sum(0)
def jac(a):
    M=np.exp(psi@a); return h**3*(psi.T*(xi*M))@psi
def newton(a,lam):
    for it in range(200):
        F=flux(a)-lam; s=np.linalg.solve(jac(a),F); t=1.0
        while np.linalg.norm(flux(a-t*s)-lam)>np.linalg.norm(F) and t>1e-6: t/=2
        a=a-t*s
        if np.linalg.norm(F)<1e-12: break
    return a,np.linalg.norm(flux(a)-lam)
def start(u,T,rho): return np.array([np.log(np.pi*rho*(2*np.pi*T)**-1.5)-u*u/2/T,u/T,-0.5/T])
for e in (1.2,1.3,1.4,1.5):
    lam=np.array([1,1,e]); D=np.sqrt(25-16*e)
    for name,u in (('supersonic',(5+D)/8),('subsonic',(5-D)/8)):
        T=u*(1-u); a,err=newton(start(u,T,1/u),lam)
        M=np.exp(psi@a); rho=h**3*M.sum()
        # linearization on X = {flux functionals = 0}
        L=np.zeros((N,N)); w=K*M[Q[:,0]]*M[Q[:,1]]
        for col,sg in ((2,1),(3,1),(0,-1),(1,-1)): np.add.at(L,(Q[:,0],Q[:,col]),sg*w)
        A=(L/M[None,:])/(xi[:,None]*rho)
        B=(psi*xi[:,None]).T; U,S,Vt=np.linalg.svd(B); X0=Vt[3:].T
        ev=np.linalg.eigvals(X0.T@A@X0)
        print('e=%.1f %-10s err %.1e  u=%.3f T=%.3f  H=%.4f  signature(J)=%s  unstable %d  stable %d  min|Re|=%.2e  k=%d'%(e,name,err,a[1]/(-2*a[2]),-0.5/a[2],a@lam,np.sign(np.linalg.eigvalsh(jac(a))).astype(int),(ev.real>0).sum(),(ev.real<0).sum(),abs(ev.real).min(),(xi<0).sum()))
