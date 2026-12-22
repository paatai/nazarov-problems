# Floating point tests (evidence only): geometry of the cut parallelogram, P(m,z) and its derivatives, Lemma 2.1, (6.1), Lemma 3.1 on polars of zonoids.
import numpy as np, itertools
from numpy.polynomial import legendre as L
rng=np.random.default_rng(4)
M0=np.sqrt(np.pi**2/4-1); mu=.56
# (1) perimeter of {|s|<=mu, |a-cs|<=1, a^2+s^2<=M0^2} by its support function (perimeter = integral of the support function), against the formula
def clip(P,n,h):                                          # polygon P (N,2) cut by <x,n><=h
    d=P@n-h; out=[]
    for i in range(len(P)):
        a,b=P[i],P[(i+1)%len(P)]; da,db=d[i],d[(i+1)%len(P)]
        if da<=0: out.append(a)
        if da*db<0: out.append(a+(b-a)*da/(da-db))
    return np.array(out)
def per(P): return np.linalg.norm(P-np.roll(P,-1,0),axis=1).sum()
t=np.linspace(0,2*np.pi,40001)[:-1]; D=M0*np.c_[np.cos(t),np.sin(t)]
def formula(c):
    l=np.sqrt(M0**2-mu**2)
    if 1+mu*c<=l: return 2+2*mu*np.sqrt(1+c*c)
    s1=(-c+np.sqrt(c*c+(1+c*c)*(M0**2-1)))/(1+c*c); return np.sqrt(1+c*c)*(s1+mu)+M0*(np.arcsin(mu/M0)-np.arcsin(s1/M0))+l+1-mu*c
w=0; best=(0,0)
for c in np.r_[np.linspace(0,3,61),3.3,3.6,4,6,10,50]:
    P=D
    for n,h in (((0,1),mu),((0,-1),mu),((1,-c),1),((-1,c),1)): P=clip(P,np.array(n,float),h)
    v=per(P)/2; best=max(best,(v,c))
    if c<=3: w=max(w,abs(v-formula(c)))
print("(1) half perimeter of the cut parallelogram: polygon minus formula <= %.1e; largest value over c in [0,50]: %.6f at c=%.2f (pi=%.6f)"%(w,best[0],best[1],np.pi))
# (2) P(m,z) with Phi by quadrature
gx,gw=np.polynomial.legendre.leggauss(40)
T=lambda m:1+.5*np.minimum(-m,.16)
def Phi(z,tau): s=z*(gx+1)/2; return .5*(gw*np.sqrt(2-tau*np.exp(s))).sum()*z/2
def P_(m,z): q=np.exp(-m); ta=T(m); f=Phi(z,ta); return 6*f*f+.93*m*f-(q*(np.exp(-z)-1)+ta*(np.exp(z)-1)-(ta-1)*(q-1))
mm=np.linspace(-.4,0,161); val=[(P_(m,z)/(m*m+z*z+1e-300),m,z) for m in mm for z in np.linspace(np.log(mu)-m,np.log(M0)-m,241) if m*m+z*z>1e-8]
print("(2) min of P/(m^2+z^2) over the region: %.4f at m=%.3f z=%.3f (rho=%.3f)"%(min(val)[0],min(val)[1],min(val)[2],np.exp(min(val)[1]+min(val)[2])))
# (3) Lemma 2.1 and (6.1) for smooth norms: p = sum of c_i |<x,v_i>|^4 )^{1/4}-type functions are replaced by even polynomials close to a norm (no convexity needed for the identities)
n=40; z,wz=np.polynomial.legendre.leggauss(n); ph=2*np.pi*np.arange(2*n)/(2*n); Z,PH=np.meshgrid(z,ph,indexing='ij')
X=np.stack([np.sqrt(1-Z**2)*np.cos(PH),np.sqrt(1-Z**2)*np.sin(PH),Z],-1).reshape(-1,3); W=(wz[:,None]*np.ones(2*n)*np.pi/n).reshape(-1)
def mu_(k):                                              # multiplier of the cosine transform C (kernel |<x,u>|/2)
    r=np.pi
    for j in range(2,k+1,2): r*=(3-j)/(j+2)
    return r
vs=[(rng.normal()*.12/(1+k),k,(lambda v:v/np.linalg.norm(v))(rng.normal(size=3))) for k in (2,4,6) for _ in range(4)]
def zon(x,f): return sum(a*f(k)*L.legval(x@v,np.eye(k+1)[k]) for a,k,v in vs)
p=lambda x:1.3+zon(x,lambda k:1.); b=lambda x:1.3/mu_(0)+zon(x,lambda k:1/mu_(k))
def gradp(x): g=sum(a*L.legval(x@v,L.legder(np.eye(k+1)[k]))[...,None]*v for a,k,v in vs); return g-(g*x).sum(-1)[...,None]*x
def hessp(x):
    H=0
    for a,k,v in vs:
        c=np.eye(k+1)[k]; d1=L.legval(x@v,L.legder(c)); d2=L.legval(x@v,L.legder(c,2)); vt=v-(x@v)[...,None]*x; H=H+a*(d2[...,None,None]*vt[...,:,None]*vt[...,None,:]-(d1*(x@v))[...,None,None]*(np.eye(3)-x[...,:,None]*x[...,None,:]))
    return H
m=96; al=2*np.pi*np.arange(m)/m
def circ(u):
    a0=np.where(np.abs(u[:,:1])<.6,np.array([1.,0,0]),np.array([0,1.,0])); e1=np.cross(u,a0); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(u,e1); return e1[:,None]*np.cos(al)[:,None]+e2[:,None]*np.sin(al)[:,None], -e1[:,None]*np.sin(al)[:,None]+e2[:,None]*np.cos(al)[:,None]
C,Tn=circ(X); pc=p(C); gc=gradp(C); rho=1/pc; Rr=rho.mean(1)*2*np.pi; perK=np.sqrt(rho**2+((gc*Tn).sum(-1)/pc**2)**2).mean(1)*2*np.pi; B=b(X); pv=p(X); x2=(gradp(X)**2).sum(-1)/pv**2; avg=lambda h:(W*h).sum()/(4*np.pi)
print("(3) int (R rho) b = %.10f, 4 pi (2+avg x^2) = %.10f;  int b = %.10f, 4 avg p = %.10f"%((W*Rr*B).sum(),4*np.pi*(2+avg(x2)),(W*B).sum(),4*avg(pv)))
g=gradp(X); q=hessp(X)+pv[:,None,None]*(np.eye(3)-X[:,:,None]*X[:,None,:]); gr=-g/pv[:,None]**2; loc=.5*(W/ (1/pv)*(np.trace(q,axis1=1,axis2=2)*(gr**2).sum(-1)-np.einsum('ia,iab,ib->i',gr,q,gr))).sum()
V=np.cross(X,gr); F=np.sqrt(1/pv[:,None]**2+np.einsum('ia,ika->ik',V,C)**2); non=(W*(((F-1/pv[:,None])**2*pv[:,None]/2)*b(C)).mean(1)*2*np.pi).sum()
print("    (6.1): int (per-R rho) b = %.10f, local - nonlocal = %.10f"%((W*(perK-Rr)*B).sum(),loc-non))
# (4) polars of zonotopes: homogeneous form of Lemma 3.1, avg(1/rho)*avg(per)/(2 pi) < 1+D/2; the inner integral over the directions is exact (complete elliptic integral)
from scipy.special import ellipe
n4=48; z4,w4=np.polynomial.legendre.leggauss(n4); f4=np.pi*(np.arange(n4)+.5)/n4*2; Z4,P4=np.meshgrid(z4,f4,indexing='ij'); X4=np.stack([np.sqrt(1-Z4**2)*np.cos(P4),np.sqrt(1-Z4**2)*np.sin(P4),Z4],-1).reshape(-1,3); W4=(w4[:,None]*np.ones(n4)/n4/2).reshape(-1)
res=[]
for it in range(1500):
    k=int(rng.integers(3,31)); v=rng.normal(size=(k,3)); v/=np.linalg.norm(v,axis=1)[:,None]; a=rng.uniform(.3,1.7,size=k) if it%2 else np.ones(k)
    d=X4@v.T; pv=(a*np.abs(d)).sum(1); g=(a*np.sign(d))@v; x2=((g-(g*X4).sum(1)[:,None]*X4)**2).sum(1)/pv**2; E=np.sqrt(1+x2)*ellipe(x2/(1+x2))*2/np.pi; s_=(W4*E/pv).sum(); D=(W4*x2).sum(); res.append(((1+D/2-s_*(W4*pv).sum())/D,D,(1/pv/s_).min(),(1/pv/s_).max()))
R=np.array(res); ok=(R[:,2]>=.56)&(R[:,3]<=M0)
print("(4) %d random polars of zonotopes, %d of them with 0.56<=rho<=M0 after normalization of the mean perimeter: min of (1+D/2-avg(1/rho))/D = %.3f in this range (largest D there %.3f), %.3f for all"%(len(R),ok.sum(),R[ok,0].min(),R[ok,1].max(),R[:,0].min()))
