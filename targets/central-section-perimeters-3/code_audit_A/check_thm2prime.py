# Second reader's own tests of the steps of Theorem 2' (blind report): evidence only.
import numpy as np, itertools
from numpy.polynomial import legendre as L
from scipy.special import gammaln, lpmv
rng=np.random.default_rng(8)
# (1) beta_{l,m} <= C (1+|m|)^{1/4} (1+l)^{-1/2};  beta_{l,0} >= c (1+l)^{-1/2}
mx=0; mn=9
for l in range(0,121):
    for m in range(0,l+1):
        if (l+m)%2: continue
        lb=.5*(gammaln(l-m+1)-gammaln(l+m+1))+m*np.log(2)-.5*np.log(np.pi)+gammaln((l+m+1)/2)-gammaln((l-m)/2+1); b=np.exp(lb); mx=max(mx,b*(1+l)**.5/(1+m)**.25)
        if m==0: mn=min(mn,b*(1+l)**.5)
        if l<=12 and m<=l: assert abs(b-np.exp(.5*(gammaln(l-m+1)-gammaln(l+m+1)))*abs(lpmv(m,l,0.)))<1e-10
print("(1) sup beta sqrt(1+l)/(1+m)^(1/4) = %.3f, inf beta_{l,0} sqrt(1+l) = %.3f"%(mx,mn))
# (2) formula (Delta+2)H = |grad f|^2 - det Hess f with RH = (1/2) int (d_tau f)^2, for a random even polynomial f, tested through the Funk transform:
#     R[(Delta+2)^{-1} W] = X(1/2 (d_tau f)^2).  Expansion in Legendre series is avoided by testing against zonal functions: both sides integrated against P_k(<u,e>)
n=48; z,wz=np.polynomial.legendre.leggauss(n); ph=2*np.pi*np.arange(2*n)/(2*n); Z,PH=np.meshgrid(z,ph,indexing='ij')
X=np.stack([np.sqrt(1-Z**2)*np.cos(PH),np.sqrt(1-Z**2)*np.sin(PH),Z],-1).reshape(-1,3); W=(wz[:,None]*np.ones(2*n)*np.pi/n).reshape(-1)
mon=[a for a in itertools.product(range(5),repeat=3) if sum(a)<=4 and sum(a)%2==0]; c={a:rng.normal() for a in mon}
def val(c,x): return sum(v*x[...,0]**a[0]*x[...,1]**a[1]*x[...,2]**a[2] for a,v in c.items())
def der(c,i):
    r={}
    for a,v in c.items():
        if a[i]: b=list(a); b[i]-=1; r[tuple(b)]=r.get(tuple(b),0)+v*a[i]
    return r
def geom(c,x):
    g=np.stack([val(der(c,i),x) for i in range(3)],-1); h=np.stack([np.stack([val(der(der(c,i),j),x) for j in range(3)],-1) for i in range(3)],-2)
    xg=(x*g).sum(-1); P=np.eye(3)-x[...,:,None]*x[...,None,:]; return g-xg[...,None]*x, P@h@P-xg[...,None,None]*P
G,H=geom(c,X); tr=np.trace(H,axis1=1,axis2=2); det=.5*(tr**2-(H*H).sum((1,2))); RHS=(G**2).sum(-1)-det
m=64; al=2*np.pi*np.arange(m)/m
a0=np.where(np.abs(X[:,:1])<.6,np.array([1.,0,0]),np.array([0,1.,0])); e1=np.cross(X,a0); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(X,e1)
T=e1[:,None]*np.cos(al)[:,None]+e2[:,None]*np.sin(al)[:,None]; tau=-e1[:,None]*np.sin(al)[:,None]+e2[:,None]*np.cos(al)[:,None]
Gc,_=geom(c,T); XT=.5*((Gc*tau).sum(-1)**2).mean(1)*2*np.pi; e=np.array([.3,-.5,.8]); e/=np.linalg.norm(e); err=0
for k in range(0,15,2):
    pk=L.legval(X@e,np.eye(k+1)[k]); lhs=(W*XT*pk).sum(); Pk0=L.legval(0.,np.eye(k+1)[k]); r=(W*RHS*pk).sum()*2*np.pi*Pk0/(2-k*(k+1)); err=max(err,abs(lhs-r))
print("(2) (Delta+2)H = |grad f|^2 - det Hess f: largest error in degrees 0..14: %.1e (size %.1f)"%(err,abs(W@XT)))
# (3) Section 10: K_1 = B cut at |x_3| = 1-eps, K_2 = K_1 with flat cones of height h: ||f||_2 ~ h, ||E||_{H^{1/2}} ~ h^2 (axially symmetric; zonal expansion)
eps=.02; a=np.sqrt(2*eps-eps**2)
def radial(p,h):                                              # radial function of K_2^h at polar angle p in [0,pi/2]
    pf=np.arctan(a/(1-eps)); t=np.tan(np.minimum(p,pf)); top=1-eps+h
    return np.where(p<pf,(top/(1+ (h/a)*t))/np.cos(np.minimum(p,pf)),1.0)
def per(g,h,N=4000):                                          # section orthogonal to u, angle(u,e3)=g ; exact: conic arcs are avoided, the profile curve is integrated numerically
    x,w=np.polynomial.legendre.leggauss(60); out=[]
    pf=np.arctan(a/(1-eps))
    for q in g:
        S=np.sin(q)
        if S<=np.cos(pf): out.append(0.); continue
        t0=np.arccos(np.cos(pf)/S)
        # difference of lengths over the facet: planar curve x -> height, section plane contains the direction with slope; parametrize the chord by t
        def L_(hh,t):
            sp=np.sqrt(np.cos(q)**2+(S*np.sin(t))**2); p=np.arctan2(sp,S*np.cos(t)); r=radial(p,hh); dp=S*np.sin(t)/sp; T_=np.tan(p); top=1-eps+hh; D=1+(hh/a)*T_
            dr=top*(np.sin(p)*D-(hh/a)*(1/np.cos(p)))/(np.cos(p)*D)**2 ; return np.sqrt(r**2+(dr*dp)**2)
        br=[0]+[t0*2.0**(-j) for j in range(16,-1,-1)]; s=0
        for u0,u1 in zip(br[:-1],br[1:]): tt=.5*(u0+u1)+.5*(u1-u0)*x; s+=((L_(h,tt)-L_(0,tt))*w).sum()*.5*(u1-u0)
        out.append(4*s)
    return np.array(out)
zz,ww=np.polynomial.legendre.leggauss(400)
for h in (4e-3,2e-3,1e-3,5e-4):
    # E is supported near the equator of u: use a graded grid in g near pi/2
    pf=np.arctan(a/(1-eps)); gg=[];wg=[]
    lo=np.pi/2-pf
    for u0,u1 in zip(np.linspace(lo,np.pi/2,9)[:-1],np.linspace(lo,np.pi/2,9)[1:]): x,w=np.polynomial.legendre.leggauss(24); gg.append(.5*(u0+u1)+.5*(u1-u0)*x); wg.append(w*.5*(u1-u0))
    gg=np.concatenate(gg); wg=np.concatenate(wg); E=per(gg,h); cz=np.cos(gg); s=0.
    p0=np.ones_like(cz); p1=cz.copy()
    for k in range(0,401):
        if k==0: p=p0
        elif k==1: p=p1
        else: p0,p1=p1,((2*k-1)*cz*p1-(k-1)*p0)/k; p=p1
        if k%2==0: ck=(2*k+1)*(wg*np.sin(gg)*E*p).sum(); s+=(1+k)*4*np.pi/(2*k+1)*ck**2
    pp=np.linspace(0,pf,20001); ff=radial(pp,h)-radial(pp,0); n2=np.sqrt(4*np.pi*np.trapezoid(ff**2*np.sin(pp),pp))
    print("(3) eps=.02 h=%.0e: ||f||_2/h = %.4f, ||E||_{H^1/2}/h^2 = %.2f (degrees <= 400)"%(h,n2/h,np.sqrt(s)/h**2))
