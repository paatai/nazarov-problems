# Curated by Paata Ivanisvili
# Own numerical checks for paper audit 3_2 (evidence only). Parts: Lemma 7.9 (multiplier, uniform bound), Lemma 8.5 for a Lipschitz f,
# Lemmas 9.1, 9.3, 9.4, Remark 9.7, constants of Sections 3 and 4.
import numpy as np
from scipy.special import gamma, eval_legendre
from scipy.integrate import quad
rng=np.random.default_rng(3)
print('--- Lemma 7.9: lambda_j = -int Y log|<w,u>| , Y the zonal harmonic with Y(u)=1')
def zonal(n,j,t):                      # Legendre polynomial of degree j in dimension n (Gegenbauer, normalized at 1), by recursion
    a,b=np.ones_like(t),t
    if j==0: return a
    for m in range(1,j): a,b=b,((2*m+n-2)*t*b-m*a)/(m+n-2)
    return b
for n in (3,4,5,7):
    w=2*np.pi**((n-1)/2)/gamma((n-1)/2); out=[]
    for j in (2,4,6,10):
        f=lambda t:zonal(n,j,np.array(t))*np.log(abs(t))*(1-t*t)**((n-3)/2)
        num=-2*w*(quad(f,0,.5,limit=400)[0]+quad(f,.5,1,limit=400)[0]); ex=(-1)**(j//2)*np.pi**(n/2)*gamma(j/2)/gamma((n+j)/2)
        out.append('%.1e'%abs(num/ex-1))
    print('n=%d relative errors for j=2,4,6,10:'%n,out)
print('--- Lemma 7.9: int Omega log^+((1/a)min(b,|t|/|<w,u>|)) for n=3, Omega=P_2, 20000 random (a,b,t): max of the modulus / int|log|<w,u>||')
q=np.linspace(0,1,20001)[1:]-2.5e-5; m=0; P2=1.5*q*q-.5
for _ in range(20000):
    a=10**rng.uniform(-6,0); b=10**rng.uniform(0,6); t=10**rng.uniform(-6,0)
    m=max(m,abs(np.mean(P2*np.log(np.maximum(1,np.minimum(b/a,t/(a*q)))))))
print('max %.4f, bound ||Omega||_inf*int_0^1 log(1/q)dq = 1'%m)
print('--- Lemma 8.5 for the Lipschitz function f=max(|x1|,|x2|,|x3|)+0.3|x1+x2|: left side via RH, right side directly')
def grad(X):
    i=np.abs(X).argmax(0); g=np.zeros_like(X); k=np.arange(X.shape[1]); g[i,k]=np.sign(X[i,k])
    s=np.sign(X[0]+X[1])*.3; g[0]+=s; g[1]+=s; return g-(g*X).sum(0)*X
gx,gw=np.polynomial.legendre.leggauss(700); N=1400; ph=(np.arange(N)+.37)*2*np.pi/N
Z,PH=np.meshgrid(gx,ph,indexing='ij'); W=(gw[:,None]*np.ones(N)/(2*N)).ravel(); r=np.sqrt(1-Z**2); X=np.array([r*np.cos(PH),r*np.sin(PH),Z]).reshape(3,-1)
G=grad(X); G2=(G**2).sum(0)
def harm(l,a,X):                       # zonal harmonic with pole a: value, Hessian of its restriction applied to (G,G), Laplacian
    t=a@X; P=eval_legendre(l,t); d=1e-5
    P1=l*(t*P-eval_legendre(l-1,t))/(t*t-1); Pt=(2*t*P1-l*(l+1)*P)/(1-t*t)
    aG=a@G; return P,Pt*aG**2-t*P1*G2,-l*(l+1)*P
gx2,gw2=np.polynomial.legendre.leggauss(60); M=120; p2=(np.arange(M)+.21)*2*np.pi/M; ZZ,PP=np.meshgrid(gx2,p2,indexing='ij'); rr=np.sqrt(1-ZZ**2)
U=np.array([rr*np.cos(PP),rr*np.sin(PP),ZZ]).reshape(3,-1); WU=(gw2[:,None]*np.ones(M)/(2*M)).ravel(); T=(np.arange(4000)+.5)*2*np.pi/4000
RH=np.empty(U.shape[1])
for i in range(U.shape[1]):
    u=U[:,i]; e=np.cross(u,[0.31,0.52,0.79]); e/=np.linalg.norm(e); v=np.cross(u,e); Y=np.outer(e,np.cos(T))+np.outer(v,np.sin(T)); V=-np.outer(e,np.sin(T))+np.outer(v,np.cos(T))
    RH[i]=.5*2*np.pi*np.mean((grad(Y)*V).sum(0)**2)
for l in (2,4,6):
    a=rng.normal(size=3); a/=np.linalg.norm(a); P,Hs,La=harm(l,a,X); rhs=.5*np.sum(W*(G2*(La+P)-Hs))
    # phi=P_l(<.,a>), b=C^{-1}phi: (Delta+2)phi=Rb, so b=(2-l(l+1))/(2 pi P_l(0)) phi, and int H(Delta phi+2phi)=int RH b
    lhs=(2-l*(l+1))/(2*np.pi*eval_legendre(l,0))*np.sum(WU*RH*eval_legendre(l,a@U)); print('l=%d: left %.6f right %.6f'%(l,lhs,rhs))
print('--- Lemma 9.3 and Remark 9.7')
A=lambda v:4*v*v-2*np.expm1(v)-np.expm1(-2*v); Bf=lambda v:6*v-7*np.expm1(v)
lo,hi=np.log(.57),np.log(np.pi/2); v=np.linspace(lo,hi,400001); v=v[np.abs(v)>1e-3]; Q=(8*A(v)-Bf(v)**2)/v**2; print('min (8a-b^2)/v^2 on J = %.4f at v=%.4f (limit 7 at v=0: %.4f)'%(Q.min(),v[Q.argmin()],Q[np.abs(v).argmin()]))
s0=-lo; v1=hi
print('8a(-1/4)*16=%.4f  8a(-s0)/s0^2=%.5f  b(-1/4)/(1/4)=%.5f  b(-s0)/s0=%.5f  sqrt(8+8v1-6v1^2)=%.4f  |b(v1)|/v1=%.4f'%(8*A(-.25)*16,8*A(-s0)/s0**2,Bf(-.25)/.25,Bf(-s0)/s0,np.sqrt(8+8*v1-6*v1**2),abs(Bf(v1))/v1))
# largest c' with 2mu^2+mu b+a >= 4c'(v+mu)^2 for all mu: discriminant condition (b-8c'v)^2 <= 4(2-4c')(a-4c'v^2)
def ok(c): return np.all((Bf(v)-8*c*v)**2<=4*(2-4*c)*(A(v)-4*c*v*v)) and np.all(A(v)>=4*c*v*v)
l_,h_=0,.5
for _ in range(50):
    mid=(l_+h_)/2; l_,h_=(mid,h_) if ok(mid) else (l_,mid)
print("Remark 9.7: largest admissible c' = %.4f, so c_1=c'/4 = %.4f > 0"%(l_,l_/4))
print('--- Lemma 9.1'); be=lambda x:np.sqrt(2)*x+(np.sqrt(2)-1)*np.cos(x)-np.sqrt(1+np.sin(x)**2); rr_=lambda x:np.pi/2*np.sin(x)/(x+np.cos(x)); print('beta(0.54)=%.6f, r(0.54)=%.5f'%(be(.54),rr_(.54)))
print('--- Lemma 9.4: random symmetric convex bodies (sums of segments and discs, and their polars), per(M)=2pi, h>=0.57')
th=np.arange(4096)*2*np.pi/4096; mx=-9; cnt=0
for _ in range(6000):
    k=rng.integers(1,7); an=rng.uniform(0,np.pi,k); le=rng.exponential(1,k)**2; h=rng.choice([0,rng.uniform(0,3)])+sum(q_*np.abs(np.cos(th-a_)) for q_,a_ in zip(le,an))
    if h.min()<1e-3: continue
    if rng.random()<.5:                # support function of the polar body of the body with support function h: 1/rho, rho=radial function
        rho=1/h; h=np.array([np.max(rho*np.cos(th-x)) for x in th[::16]]); hh=np.interp(th,np.append(th[::16],2*np.pi),np.append(h,h[0]))
    else: hh=h
    hh=hh/hh.mean()
    if hh.min()<.57: continue
    d=(np.roll(hh,-1)-hh)/(th[1]); D=np.mean((d/hh)**2)*2*np.pi; pol=np.mean(np.sqrt(1+(d/hh)**2)/hh)*2*np.pi
    if D>1e-4: mx=max(mx,(pol-2*np.pi)/D); cnt+=1
print('%d bodies, largest (per(M polar)-2pi)/int(h\'/h)^2 = %.4f (must be < 1)'%(cnt,mx))
print('--- Sections 3, 4'); w=lambda a:np.exp(np.sum(np.log((2*np.arange(1,a+1)-1)/(2*np.arange(1,a+1))))) if a>0 else 1.
Tl=[np.sqrt(1+l*(l+1))*sum(w(a)*w(l-a)/(1+(2*a-l)**2) for a in range(l+1)) for l in range(120)]; print('max T_l, l<120: %.5f at l=%d (bound 1.55); T_1=%.5f'%(max(Tl),int(np.argmax(Tl)),Tl[1]))
print('min s_a pi/sqrt3 = %.4f'%min(np.sqrt(4*a*a+2*a+1)*w(a)**2*np.pi/np.sqrt(3) for a in range(200)),' 2pi sqrt(1.55)*0.2083=%.4f, (4 sqrt3 pi)^(1/2)=%.4f'%(2*np.pi*np.sqrt(1.55)*.2083,np.sqrt(4*np.sqrt(3)*np.pi)))
t=rng.uniform(0,2*np.pi,(4,400000)); R1,R2=.1*np.sqrt(rng.uniform(size=400000)),.1*np.sqrt(rng.uniform(size=400000)); R1[::2]=.1; R2[::2]=.1
p,pp,qq,r_=R1*np.cos(t[0]),R1*np.sin(t[0]),R2*np.cos(t[1]),R2*np.sin(t[1]); ks=(1+2*p*p-qq)/(1+p*p)**1.5; dk=(p*pp*(1-2*p*p+3*qq)-2*r_*(1+p*p))/(1+p*p)**2.5
print('Lemma 4.1: sampled maximum of the norm %.5f <= 0.2083'%np.sqrt((ks-1)**2+dk**2).max())
