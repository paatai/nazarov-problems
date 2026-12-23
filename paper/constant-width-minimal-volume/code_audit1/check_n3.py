# Curated by Paata Ivanisvili.
# Theorem 1.5(a) for n=3, one block: bodies with support function 1+eps*(odd S_3-invariant harmonic polynomials); Phi(K) against Phi(M_3) (evidence only)
import numpy as np, sympy as sp
rng=np.random.default_rng(3)
x=sp.symbols('x0:3'); r2=sum(v**2 for v in x)
def harm(p,k):   # harmonic projection of a homogeneous polynomial of degree k (k=3,5)
    lap=lambda q: sp.expand(sum(sp.diff(q,v,2) for v in x))
    n=3; q=sp.expand(p); l1=lap(q)
    if k==3: return sp.expand(q-r2*l1/(2*(n+2*k-4)))
    l2=lap(l1); return sp.expand(q-r2*l1/(2*(n+2*k-4))+r2**2*l2/(8*(n+2*k-4)*(n+2*k-6)))
e1=sum(x);p3=sum(v**3 for v in x);p2=r2;m=x[0]*x[1]*x[2]
basis=[harm(m,3),harm(p3,3),harm(e1**3,3),harm(sum(v**5 for v in x),5),harm(m*e1**2,5),harm(e1**5,5)]
for b,k in zip(basis,[3,3,3,5,5,5]): assert sp.expand(sum(sp.diff(b,v,2) for v in x))==0
R=sp.sqrt(r2)
fn=[]
for b,k in zip(basis,[3,3,3,5,5,5]):
    H=b/R**(k-1); g=[sp.diff(H,v) for v in x]; he=[[sp.diff(H,v,w) for w in x] for v in x]
    fn.append((sp.lambdify(x,H,'numpy'),sp.lambdify(x,g,'numpy'),sp.lambdify(x,he,'numpy')))
def sphere(N):
    i=np.arange(N)+.5; z=1-2*i/N; ph=np.pi*(1+5**.5)*i; s=np.sqrt(1-z*z); return np.array([s*np.cos(ph),s*np.sin(ph),z])
U=sphere(6000); G=[np.array([np.broadcast_to(c,U.shape[1]) for c in f[1](*U)]) for f in fn]
HE=[np.array([[np.broadcast_to(c,U.shape[1]) for c in row] for row in f[2](*U)]) for f in fn]
P0=np.eye(3)[:,:,None]-U[:,None]*U[None]
def gap(X): Y=np.sort(X,axis=0); return (Y[1]-Y[0])*(Y[2]-Y[1])
# Phi(M_3): max over (|v+|,|v-|) in A
V=sphere(400000); a=np.linalg.norm(np.maximum(V,0),axis=0); b=np.linalg.norm(np.minimum(V,0),axis=0)
rho=-np.sqrt(2)*b+np.sqrt(2*b*b+2); PM=gap(V*rho).max(); print("Phi(M_3) ~",PM)
W=sphere(60000); GW=[np.array([np.broadcast_to(c,W.shape[1]) for c in f[1](*W)]) for f in fn]
lo=9
for t in range(300):
    c=rng.normal(size=6)*np.array([1,1,.3,1,1,.1]); M=sum(ci*h for ci,h in zip(c,HE)); ev=np.linalg.eigvalsh(np.moveaxis(M,2,0)); s=max(-ev.min(),ev.max()); eps=(1-1e-3)/s
    X=W+eps*sum(ci*g for ci,g in zip(c,GW)); lo=min(lo,gap(X).max()/PM)
print("smallest Phi(K)/Phi(M_3) over 300 random bodies: %.4f (theorem: >= 1); ball: %.4f"%(lo,gap(W).max()/PM))
