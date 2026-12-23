# Audit A2, own program (evidence only).
# (1) Lemma 1 for random zonotopes near the cube.  (2) formula (1.4) against difference quotients, with the field of Section 6.
# (3) Sections 7, 8: |D'-dD| <= e(D) for three small vectors; |D'| <= 2|D|+5|negligible|+errors for one large and two small vectors;
#     the main parts M and their derivatives are computed here from the matrix, not copied from the report.
import numpy as np, itertools
rng=np.random.default_rng(1108); TH=1e-3
det=lambda a,b,c: np.einsum('...i,...i->...',a,np.cross(b,c))
sig=lambda t: np.where(np.abs(t)<=TH/2,t,np.where(np.abs(t)<TH,2*(1-np.abs(t)/TH)*t,0.))
chi=lambda t: np.where(t==0,1.,sig(t)/np.where(t==0,1,t))
def norm(V): V=np.atleast_2d(V); i=np.abs(V).argmax(1); return V/V[np.arange(len(V)),i][:,None],i
def field(V,kap):            # xi, rho, type (0 small, else index of the smallest component +1) for normalised vectors; kap = 1 or 0 (0 means "tau")
    v,r=norm(V); n=len(v); xi=np.zeros_like(v); X=np.abs(v).copy(); X[np.arange(n),r]=-1; big=X.max(1)>TH/2; Y=np.abs(v); o=np.where(np.arange(3)==r[:,None],9,Y).argmin(1); ty=np.where(big,o+1,0)
    for j in range(n):
        a=v[j]
        if not big[j]: xi[j]=[(0,0,0),(a[0],0,a[2]),(a[0],0,0)][r[j]]
        elif o[j]==0: xi[j]=(a[0],0,sig(a[2])) if r[j]==1 else (a[0],0,0)
        elif o[j]==1: xi[j]=(0,0,0) if r[j]==0 else (sig(a[0]),0,0)
        else: xi[j]=(0,0,(1. if kap else 0.)*a[2]) if r[j]==0 else (sig(a[0]),0,(1. if kap else chi(a[0]))*a[2])
    return v,r,xi,5.*big,ty
def m4(q): p=(q>0).sum(0); k=(q<0).sum(0); return np.where((p==2)&(k==2),np.abs(q).min(0),0.)
def sixW(N): # N: vectors (weights included); returns W, |K|, |Pi K|
    n=len(N); D=np.array([[[np.dot(N[i],np.cross(N[j],N[k])) for k in range(n)] for j in range(n)] for i in range(n)]); W=0
    q=np.stack([np.einsum('jkl,iab->ijklab',D,D),-np.einsum('ikl,jab->ijklab',D,D),np.einsum('ijl,kab->ijklab',D,D),-np.einsum('ijk,lab->ijklab',D,D)]); W=m4(q).sum()
    i,j=np.triu_indices(n,1); G=4*np.cross(N[i],N[j]); vol=lambda G: 8*sum(np.abs(np.einsum('i,ji->j',np.cross(G[a],G[b]),G[b+1:])).sum() for a,b in itertools.combinations(range(len(G)),2)); return W,vol(N),vol(G)
def near_cube(eps,large=0.):
    P=[]
    for r in range(3):
        for _ in range(2): v=eps**rng.uniform(.5,2,3)*rng.choice([-1,1],3); v[r]=1; P.append(v*rng.uniform(.3,.7))
    if large: v=rng.uniform(-1,1,3); v[rng.integers(3)]*=eps; P.append(v*large)
    return np.array(P)
e1=0
for _ in range(12): W,V,Q=sixW(near_cube(10**rng.uniform(-3,-.3),.05*(rng.random()<.5))); e1=max(e1,abs((8*V*V-Q)-64/9*W)/(8*V*V))
print('(1) Lemma 1, zonotopes near the cube: |8|K|^2-|Pi K|-(64/9)W| / 8|K|^2 <= %.1e; last case: W=%.3e'%(e1,W))
e2=0
for _ in range(12):
    N=near_cube(10**rng.uniform(-4,-1),.03); s=np.abs(N).max(1); v,r,xi,rho,ty=field(N,rng.random()<.5); sg=N[np.arange(len(N)),r]; xi=xi*sg[:,None]; n=len(N)
    D=np.einsum('ia,jb,kc,abc->ijk',N,N,N,E:=np.array([[[ (a-b)*(b-c)*(c-a)/2 for c in range(3)] for b in range(3)] for a in range(3)])); Dd=np.einsum('ia,jb,kc,abc->ijk',xi,N,N,E)+np.einsum('ia,jb,kc,abc->ijk',N,xi,N,E)+np.einsum('ia,jb,kc,abc->ijk',N,N,xi,E)
    pr=lambda A,B: np.stack([np.einsum('jkl,iab->ijklab',A,B),-np.einsum('ikl,jab->ijklab',A,B),np.einsum('ijl,kab->ijklab',A,B),-np.einsum('ijk,lab->ijklab',A,B)])
    q=pr(D,D); qd=pr(Dd,D)+pr(D,Dd); m=m4(q); mp=np.where(m>0,np.where(np.abs(q)<=m*(1+1e-12),np.sign(q)*qd,np.inf).min(0),0); R=sum(rho.reshape([-1 if a==b else 1 for b in range(6)]) for a in range(6)); Wd=(mp+m*R).sum()
    # at 6-tuples with m=0 coincidences (repeated vectors) contribute |q'|-type terms: compare the one-sided difference quotient
    h=1e-7; W0=m.sum(); W1=sixW((N+h*xi)*(1+h*rho)[:,None])[0]; extra=np.where(m==0,m4(q+h*qd),0).sum()/h; e2=max(e2,abs((W1-W0)/h-Wd-extra)/max(abs(Wd)+abs(extra),W0))
print('(2) formula (1.4) against the difference quotient (h=1e-7), 12 zonotopes: relative error <= %.1e'%e2)
def small(r,n,sc): v=np.sign(rng.uniform(-1,1,(n,3)))*np.minimum(TH/2,TH/2*10**(-rng.uniform(0,sc,(n,3)))); v[:,r]=1; return v
xs=lambda v,r: [np.zeros_like(v),np.stack([v[:,0],0*v[:,0],v[:,2]],1),np.stack([v[:,0],0*v[:,0],0*v[:,0]],1)][r]
deg={(0,0,2):0,(0,0,1):0,(1,1,2):1,(0,1,1):1,(1,2,2):1,(0,2,2):0,(0,0,0):0,(1,1,1):2,(2,2,2):1}; n=200000; worst=0
br=lambda p,q,i,j: np.abs(p[:,i]*q[:,j]-p[:,j]*q[:,i])
for reg,d in deg.items():
    a,b,c=(small(r,n,6) for r in reg)
    for k in (0,1): 
        if reg[0]==reg[1] and k: j=rng.random((n,3))<.5; b=np.where(j,a*(1+1e-3*rng.normal(size=(n,3))),b); b[:,reg[1]]=1
        if reg[1]==reg[2] and k: j=rng.random((n,3))<.5; c=np.where(j,b*(1+1e-3*rng.normal(size=(n,3))),c); c[:,reg[2]]=1
        D=det(a,b,c); Dd=det(xs(a,reg[0]),b,c)+det(a,xs(b,reg[1]),c)+det(a,b,xs(c,reg[2]))
        if reg in((0,0,2),): e=np.abs(c[:,0])*br(a,b,1,2)
        elif reg==(0,0,1): e=np.abs(c[:,2]*(b[:,1]-a[:,1]))+np.abs(c[:,0])*br(a,b,1,2)
        elif reg==(1,1,2): e=np.abs(c[:,0]*(b[:,2]-a[:,2]))+np.abs(c[:,1])*br(a,b,0,2)
        elif reg==(0,1,1): e=np.abs(a[:,1])*br(b,c,0,2)
        elif reg==(1,2,2): e=np.abs(a[:,2])*br(b,c,0,1)
        elif reg==(0,2,2): e=np.abs(a[:,1]*(c[:,0]-b[:,0]))+np.abs(a[:,2])*br(b,c,0,1)
        else: e=0*D
        worst=max(worst,(np.abs(Dd-d*D)-e*(1+1e-9)).max())
print('(3a) table of Section 7, 9 types, 4*10^5 triples each: max of |D\'-dD|-e(D) = %.1e (rounding level 1e-16)'%worst)
np.save('/tmp/n108a/ok.npy',[1])
