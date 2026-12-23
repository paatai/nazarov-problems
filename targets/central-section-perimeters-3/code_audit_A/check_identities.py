# Independent numerical checks for constructor_A.md (evidence only). Everything is computed from scratch with polynomials on S^2.
import numpy as np, itertools
rng=np.random.default_rng(11)
# even polynomials of degree <= 6 restricted to the sphere, given by coefficients on monomials of even degree
def monos(deg): return [a for a in itertools.product(range(deg+1),repeat=3) if sum(a)<=deg and sum(a)%2==0]
class Poly:
    def __init__(s,c): s.c=c                                   # dict exponent->coef
    def val(s,x): return sum(v*x[...,0]**a[0]*x[...,1]**a[1]*x[...,2]**a[2] for a,v in s.c.items())
    def d(s,i):
        r={}
        for a,v in s.c.items():
            if a[i]>0: b=list(a); b[i]-=1; r[tuple(b)]=r.get(tuple(b),0)+v*a[i]
        return Poly(r)
def grad(P,x): return np.stack([P.d(i).val(x) for i in range(3)],-1)
def hess(P,x): return np.stack([np.stack([P.d(i).d(j).val(x) for j in range(3)],-1) for i in range(3)],-2)
def sph(P,x):
    """value, tangential gradient, covariant Hessian (3x3, acting on tangent vectors) on S^2"""
    g=grad(P,x); xg=(x*g).sum(-1); G=g-xg[...,None]*x; Pm=np.eye(3)-x[...,:,None]*x[...,None,:]
    H=Pm@hess(P,x)@Pm-xg[...,None,None]*Pm
    return P.val(x),G,H
# quadrature on S^2 (Gauss-Legendre x trapezoid) and on circles
n=40; z,wz=np.polynomial.legendre.leggauss(n); ph=2*np.pi*np.arange(2*n)/(2*n)
Z,PH=np.meshgrid(z,ph,indexing='ij'); X=np.stack([np.sqrt(1-Z**2)*np.cos(PH),np.sqrt(1-Z**2)*np.sin(PH),Z],-1).reshape(-1,3); WX=(wz[:,None]*np.ones(2*n)*2*np.pi/(2*n)).reshape(-1)
m=64; al=2*np.pi*np.arange(m)/m
def circle(u):
    a=np.where(np.abs(u[...,:1])<.6,np.array([1.,0,0]),np.array([0,1.,0])); e1=np.cross(u,a); e1/=np.linalg.norm(e1,axis=-1,keepdims=True); e2=np.cross(u,e1)
    return e1[...,None,:]*np.cos(al)[:,None]+e2[...,None,:]*np.sin(al)[:,None]
C=circle(X)                                                     # C[i,k] in C_{X[i]}
def rnd(eps,deg=4): return Poly({a:eps*rng.normal() for a in monos(deg)})
f=rnd(.02); b=rnd(1.0,6)
# w = cosine transform of b, together with its covariant Hessian through Lemma 4.1 checked separately by finite differences
def W(y): return .5*(np.abs(y@X.T)*(WX*b.val(X))).sum(-1)       # homogeneous extension (non-smooth kernel: only for a rough check)
bC=b.val(C); T=np.einsum('ik,ika,ikb->iab',bC,C,C)*2*np.pi/m     # int_{C_theta} u(x)u b(u) du  = Hess w + w g
# exact w from T: trace T = Lap w + 2w ; w is obtained from b by the multipliers (projection on harmonics by least squares)
def harm_basis():
    B=[]
    for k in range(0,7,2):
        M=[a for a in itertools.product(range(k+1),repeat=3) if sum(a)==k]
        # harmonic homogeneous polynomials of degree k
        L=[a for a in itertools.product(range(max(k-1,1)),repeat=3) if sum(a)==k-2] if k>=2 else []
        A=np.zeros((len(L),len(M)))
        for j,a in enumerate(M):
            for i in range(3):
                if a[i]>=2: q=list(a);q[i]-=2; A[L.index(tuple(q)),j]+=a[i]*(a[i]-1)
        N=np.linalg.svd(A)[2][np.linalg.matrix_rank(A) if len(L) else 0:]
        for r in N: B.append((k,Poly({M[j]:r[j] for j in range(len(M))})))
    return B
HB=harm_basis(); V=np.stack([p.val(X) for k,p in HB],1); co=np.linalg.lstsq(V,b.val(X),rcond=None)[0]
from math import pi
def mu(k,s): 
    mm=k//2; r=4*pi
    for j in range(mm): r*=(s-2*j)
    for j in range(mm+1): r/=(s+2*j+1)
    return r
wc={}
for (k,p),c in zip(HB,co):
    for a,v in p.c.items(): wc[a]=wc.get(a,0)+c*v*mu(k,1)/2
# the polynomials are homogeneous of different degrees; on S^2 this is the function w
w=Poly(wc); wv,wG,wH=sph(w,X); Pm=np.eye(3)-X[...,:,None]*X[...,None,:]
print("Lemma 4.1, tensor identity: max error",np.abs(T-(wH+wv[:,None,None]*Pm)).max())
fv,fG,fH=sph(f,X); Vv=np.cross(X,fG)
left=(WX*((2*fv+fv**2)*(np.trace(wH,axis1=1,axis2=2)+2*wv)+wv*(fG**2).sum(-1)+np.einsum('ia,iab,ib->i',Vv,wH,Vv))).sum()
F=np.sqrt((1+fv[:,None])**2+np.einsum('ia,ika->ik',Vv,C)**2); e=F-1
right=(WX*((e**2)*bC).sum(-1)*2*np.pi/m).sum(); extra=(WX*(2*e*bC).sum(-1)*2*np.pi/m).sum()
print("(4.1): left = %.12f, int int e^2 b = %.12f, 2 int (per-2pi) b = %.12f, defect %.2e"%(left,right,extra,left-right-extra))
# identity (9.1): I[2g+l^2] = 2E + I[Z] at random u, smooth rho_1, rho_2
f1=rnd(.02); f2=rnd(.02); worst=0
for _ in range(20):
    u=rng.normal(size=3); u/=np.linalg.norm(u); m2=400; a2=2*np.pi*np.arange(m2)/m2
    e1=np.cross(u,[1,0,0.3]); e1/=np.linalg.norm(e1); e2=np.cross(u,e1); th=np.cos(a2)[:,None]*e1+np.sin(a2)[:,None]*e2; tau=np.cross(u,th)
    v1,G1,H1=sph(f1,th); v2,G2,H2=sph(f2,th); r1=1+v1; r2=1+v2; l1=(G1*tau).sum(-1); l2=(G2*tau).sum(-1); g=r2-r1; l=l2-l1
    F1=np.sqrt(r1**2+l1**2); F2=np.sqrt(r2**2+l2**2); D=F2-F1; a=1/F1; Xl1=np.einsum('ia,iab,ib->i',tau,H1,tau)
    Xal=Xl1*r1**2/F1**3-l1*r1*l1/F1**3
    Zt=2*g*(1-a*r1)+(1-a)*l**2-a*g**2+a*D**2+2*g*Xal
    worst=max(worst,abs((2*g+l**2).mean()-2*D.mean()-Zt.mean()))
print("(9.1): max defect at 20 random planes %.2e"%worst)
