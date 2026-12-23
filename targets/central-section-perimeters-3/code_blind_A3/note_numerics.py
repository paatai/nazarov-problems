"""Floating-point examples for NOTE_B_general.md (evidence only).
B(K) = int (per_K(u) - oint rho) dnu(u), nu = C^{-1} N, by spherical harmonics; L(K) = int rho (sqrt(1+P^2)-1) <A e',e'>; N(K) = B-L; D = int P^2."""
import numpy as np
from scipy.special import sph_harm_y, eval_legendre
PI=np.pi
class Grid:
    def __init__(s,nz,L,nt):
        z,w=np.polynomial.legendre.leggauss(nz); m=2*nz; ph=(np.arange(m)+.5)*2*PI/m; k=z>0; z=z[k]; w=2*w[k]; th=np.arccos(z)     # evenness: half sphere
        s.X=np.stack([np.outer(np.sin(th),np.cos(ph)).ravel(),np.outer(np.sin(th),np.sin(ph)).ravel(),np.repeat(z,m)],1); s.W=np.repeat(w,m)*2*PI/m
        T=np.repeat(th,m); F=np.tile(ph,len(z)); Y=[]; deg=[]
        for l in range(0,L+1,2):
            for q in range(l+1):
                y=sph_harm_y(l,q,T,F); Y.append(y.real*(1 if q==0 else 2**.5)); deg.append(l)
                if q: Y.append(2**.5*y.imag); deg.append(l)
        s.Y=np.array(Y).T; s.deg=np.array(deg); s.c=2*PI*eval_legendre(s.deg,0.)/(2-s.deg*(s.deg+1.))                              # multipliers of C
        a=np.where(np.abs(s.X[:,:1])<.9,np.array([[1.,0,0]]),np.array([[0,1.,0]])); e=np.cross(s.X,a); e/=np.linalg.norm(e,axis=1)[:,None]; f=np.cross(s.X,e)
        t=(np.arange(nt)+.5)*PI/nt; s.nt=nt; s.C=np.cos(t)[None,:,None]*e[:,None,:]+np.sin(t)[None,:,None]*f[:,None,:]; s.T=-np.sin(t)[None,:,None]*e[:,None,:]+np.cos(t)[None,:,None]*f[:,None,:]
    def coef(s,f): return s.Y.T@(s.W*f)
    def circ(s,y): return y.reshape(len(s.X),s.nt).sum(1)*2*PI/s.nt
def lp(V,p):
    V=np.asarray(V,float)
    def NG(X):
        q=X@V.T; a=np.abs(q); m=a.max(1,keepdims=True); b=a/m; S=(b**p).sum(1); return m[:,0]*S**(1/p),((b**(p-1))*np.sign(q))@V*(S**(1/p-1))[:,None]
    return NG
def hess(NG,X,h=1e-4):
    H=np.zeros((len(X),3,3))
    for i in range(3):
        e=np.zeros(3); e[i]=h; H[:,:,i]=(NG(X+e)[1]-NG(X-e)[1])/(2*h)
    return H
G=Grid(60,56,192); rng=np.random.default_rng(1); q=lambda a,H,b:np.einsum('ij,ijk,ik->i',a,H,b)
def eK(NG):
    n,d=NG(G.C.reshape(-1,3)); s=(d*G.T.reshape(-1,3)).sum(1)/n; return G.circ((np.sqrt(1+s*s)-1)/n)
def row(name,NG):
    n,d=NG(G.X); nu=G.coef(n)/G.c; e=G.coef(eK(NG)); g=d-n[:,None]*G.X; r=np.linalg.norm(g,axis=1); P=r/n; E=g/np.maximum(r,1e-300)[:,None]; Ep=np.cross(G.X,E); D=(G.W*P*P).sum()
    L=(G.W/n*(np.sqrt(1+P*P)-1)*q(Ep,hess(NG,G.X),Ep)).sum(); B=(e*nu).sum(); mn=(G.Y@nu).min()/((G.W*n).sum()/(4*PI**2)); print(f"{name:22s} max N/min N={n.max()/n.min():.2f}  D={D:.3f}  B/D={B/D:.4f}  L/D={L/D:.4f}  N/D={(B-L)/D:+.4f}  min nu/mean nu={mn:.1f}")
print("Section 5: B(K) = L(K)+N(K)")
for p in(3,4,6,10,16): row(f'l^{p}',lp(np.eye(3),p))
A4=np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1]])/3**.5
for p in(4,8,14): row(f'4 diagonals, p={p}',lp(A4,p))
for k in range(12):
    J=int(rng.integers(4,14)); V=rng.normal(size=(J,3)); V/=np.linalg.norm(V,axis=1)[:,None]; p=float(rng.choice([4,8,12])); row(f'random {J} vectors, p={p:.0f}',lp(V*rng.uniform(.8,1.2,J)[:,None],p))
print("Section 4: identities for l^4 and a random body")
for name,NG in(('l^4',lp(np.eye(3),4)),('random, p=4',lp(rng.normal(size=(7,3)),4))):
    X=G.C.reshape(-1,3); T=G.T.reshape(-1,3); U=np.repeat(G.X,G.nt,0); n,d=NG(X); H=hess(NG,X); att,auu,atu=q(T,H,T),q(U,H,U),q(T,H,U); nt=(d*T).sum(1); nn=(d*U).sum(1); s2=n*n+nt*nt; s=nt/n
    per=G.circ(np.sqrt(s2)/n**2); rhs=per-G.circ((att*auu-atu**2)*s2**-1.5)+3*G.circ(n*nn**2*att*s2**-2.5); lap=G.Y@(-G.deg*(G.deg+1)*G.coef(per)); e=per-G.circ(1/n); k=(1-np.sqrt(1+s*s)+s*np.arcsinh(s))*(1+s*s)**-1.5
    print(f"  {name}: (4.1) max error {abs(lap-rhs).max():.1e} (size {abs(lap).max():.1f});  (4.2) max error {abs(e-G.circ(att/n**2*k)).max():.1e} (size {e.max():.2f})")
print("Section 6: star bodies K, L polar of a rounded cube: int e_K dnu_L / ((1/pi) int e_K), L of mean half-width 1")
e1=np.array([1.,0,0])
def star(eps,kap,dd,th0):
    dd=np.array(dd,float)/np.linalg.norm(dd)
    def NG(X):
        r=np.linalg.norm(X,axis=1); x=X/r[:,None]; c=x@e1; a=np.clip((1-c*c)/np.sin(th0)**2,0,1); b=(1-a)**3; db=np.where(a<1,6*(1-a)**2*c/np.sin(th0)**2,0); t=x@dd
        g=eps*(db*np.cos(kap*t))[:,None]*e1-(eps*b*kap*np.sin(kap*t))[:,None]*dd; g-=(g*x).sum(1)[:,None]*x; N=np.exp(eps*b*np.cos(kap*t)); return N*r,N[:,None]*(x+g)
    return NG
G=Grid(72,70,576); n=lp(np.eye(3),16)(G.X)[0]; nu=G.coef(n)/G.c/((G.W*n).sum()/(4*PI))
for dd in([0,1,0],[0,1,1]):
    for eps in(.05,.12): e=eK(star(eps,16,dd,.6)); print(f"  gradient direction {dd}, amplitude {eps}: {(G.coef(e)*nu).sum()/((G.W*e).sum()/PI):+.4f}")
