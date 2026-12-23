# Curated by Paata Ivanisvili
# Evidence only.  Origin-symmetric polytopes K = conv(+-p_i) in R^3, not smooth.
#  Theorem E (a) with random L (combination of <a,u><b,u> and <a,u>^4, optimized over a factor), Theorem E (b), Theorem G: E_nu0 w - E_nu w, compared with V = E|grad log rho|^2.
import numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(7)
def fib(N):
    i=np.arange(N)+.5; z=1-2*i/N; f=np.pi*(1+5**.5)*i; r=np.sqrt(1-z*z); return np.c_[r*np.cos(f),r*np.sin(f),z]
U=fib(30000)
def facets(P):
    H=ConvexHull(P); e=H.equations; key=np.round(e,7); _,idx,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=np.ravel(inv)
    n=e[idx,:3]; hh=-e[idx,3]; tri=P[H.simplices]; ar=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)/2
    a=np.zeros(len(idx)); np.add.at(a,inv,ar); return n,hh,a
def rho_n(T,n,hh):
    out=np.empty(len(T)); j=np.empty(len(T),int)
    for k in range(0,len(T),20000):
        q=T[k:k+20000]@n.T/hh; j[k:k+20000]=q.argmax(1); out[k:k+20000]=1/q.max(1)
    return out,j
def section(V,n,hh,m=360):          # area of K cap v^perp
    a=np.where(np.abs(V[:,[0]])<.7,1.,0.)*np.array([[1.,0,0]])+np.where(np.abs(V[:,[0]])<.7,0.,1.)*np.array([[0,1.,0]])
    e1=np.cross(V,a); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e2=np.cross(V,e1); t=(np.arange(m)+.5)*np.pi/m; s=np.zeros(len(V))
    for x in t: s+=rho_n(np.cos(x)*e1+np.sin(x)*e2,n,hh)[0]**2
    return s/m*np.pi
def test(P,name):
    P=np.r_[P,-P]; n,hh,ar=facets(P)
    q=U@P.T; h=q.max(1); X=P[q.argmax(1)]; gh=X-h[:,None]*U; g2=(gh**2).sum(1); R=np.sqrt(h*h+g2)
    r,j=rho_n(U,n,hh); c=hh[j]/r; tan2=1/c**2-1; V=tan2.mean()
    Eb=np.log(h/r).mean(); S=(g2/h**2).mean(); R0=2*((R/h)**3-1).mean(); Om=h.max()**3; best=R0; mn=1e9
    for _ in range(60):
        C=rng.normal(size=(3,3)); C=C+C.T; C-=np.trace(C)/3*np.eye(3); a=rng.normal(size=3); a/=np.linalg.norm(a); l=rng.normal()
        t=U@a; G=2*U@C-2*((U@C)*U).sum(1)[:,None]*U+l*4*(t**3)[:,None]*(a-t[:,None]*U)
        lap=-6*((U@C)*U).sum(1)+l*(12*t**2-20*t**4)
        # Hessian term: h div div(gL x gL) = -<grad h, (Delta L) gL + Hess L gL>;  Hess L(v) = P (D^2 L~ v) - (x.DL~) v
        DL=2*U@C+l*4*(t**3)[:,None]*a; HG=2*G@C+l*12*(t**2*(G@a))[:,None]*a; HG-=((HG*U).sum(1))[:,None]*U; HG-=((DL*U).sum(1))[:,None]*G
        A=2*(R*R*lap).mean(); B=2*Om*((h*(G**2).sum(1)).mean()-((gh*(lap[:,None]*G+HG)).sum(1)).mean())
        s=-A/(2*B); best=min(best,R0+s*A+s*s*B); mn=min(mn,min(R0+z*A+z*z*B-V for z in (s,.1*s,3*s,.05,-.05)))
    W=U[::10]; hw=h[::10]; w=np.log(hw*section(W,n,hh)); p0=hw**-3; e0=(w*p0).sum()/p0.sum(); wn=np.log(hh*section(n,n,hh)); m=hh*ar; e1=(wn*m).sum()/m.sum()
    print(f'{name:26s} max/min rho {r.max()/r.min():.4f} | V={V:.5f} RHS(L=0)/V={R0/V:.3f} best RHS/V={best/V:.3f} min(RHS-V)>0:{mn>0} | Elog(h/rho)/E|grad log h|^2={Eb/S:.3f} /V={Eb/V:.3f} | G: E0w-Ew={e0-e1:.6f} quotient by V {(e0-e1)/V:.3f}')
for N in (12,30,100,300): 
    Z=rng.normal(size=(N,3)); test(Z/np.linalg.norm(Z,axis=1,keepdims=True),f'random, {2*N} points')
F=fib(400); test(F[:200],'spiral, 400 points')
test(np.eye(3),'octahedron'); test(np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1.]]),'cube')
ph=(1+5**.5)/2; test(np.array([[0,1,ph],[0,1,-ph],[1,ph,0],[1,-ph,0],[ph,0,1],[-ph,0,1.]]),'icosahedron')
B=fib(3000)[:1500]; test(np.r_[B,1.05*np.array([[1.,0,0]])],'ball with two points 1.05'); test(np.r_[B,1.3*np.array([[1.,0,0]])],'ball with two points 1.3')
