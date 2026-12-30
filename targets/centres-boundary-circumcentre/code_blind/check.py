# Curated by Paata Ivanisvili
# sanity checks for n121_BO_blind_reconstruction.md
import numpy as np
from math import sqrt,sin,cos
from scipy.integrate import quad
from scipy.optimize import brentq
def c(n):
    def F(g):
        h=(n+1)*g/n; return quad(lambda t:(t-g)*t**(n-2)*sqrt(max(0,1-t*t)),h,1,epsabs=1e-13)[0]-h**n/((n-1)*n*(n+1))
    return brentq(F,1e-6,n/(n+1)-1e-9)
print("Claim 1/2: d, c_{d-1}, max over eps of <b,v>(K_eps), upper bound of Claim 2")
for d in (3,4,5,8,15):
    n=d-1; g=c(n); h=(n+1)*g/n; q=sqrt(1-h*h); sl=(1-q)/h
    f=lambda t: 1-t*sl if t<=h else sqrt(max(0,1-t*t))
    I=lambda k:quad(lambda t:t**k*2*f(t),0,h)[0]+quad(lambda t:t**k*2*f(t),h,1)[0]
    J=lambda k:sqrt(1+sl*sl)*h**(k+1)/(k+1)+quad(lambda u:sin(u)**k,np.arcsin(h),np.pi/2)[0]
    I0,I1,J0,J1=I(n-2),I(n-1),J(n-1),J(n); best=(0,0)
    for e in np.linspace(0.002,0.8,400):
        s0=quad(lambda p:sin(p)**(n-2),0,e)[0]; s1=quad(lambda p:sin(p)**(n-2)*cos(p),0,e)[0]
        A=sin(e)**(n-2)*I0+2*s0*J0; M=sin(e)**(n-2)*cos(e)*I1+2*s1*J1; best=max(best,(M/A,e))
    print("%2d  %.6f  %.6f (eps %.3f)  %.6f   int(t-g)t^(n-2)f = %.1e"%(d,g,best[0],best[1],(d*d-d+sqrt(2*d))/(d*d+1),(I1-g*I0)/2))
rng=np.random.default_rng(0); w=-9
for tr in range(300): # Lemma 3.1(ii)
    d=int(rng.integers(3,12)); N=int(rng.integers(2,d+2)); al=rng.dirichlet(np.ones(N)*3)
    if al.max()>=.5: continue
    from scipy.optimize import least_squares
    P0=rng.normal(size=(N,d)); r=least_squares(lambda z:np.concatenate([(al[:,None]*z.reshape(N,d)).sum(0),(z.reshape(N,d)**2).sum(1)-1]),P0.ravel())
    if r.cost>1e-20: continue
    P=r.x.reshape(N,d); G=P @ P.T; eps=-(G+10*np.eye(N)).min(); w=max(w,np.linalg.eigvalsh((al[:,None,None]*np.einsum('ij,ik->ijk',P,P)).sum(0)).max()-eps)
print("Lemma 3.1(ii): max of (norm of sum alpha p p^T) - epsilon = %.2e (must be <= 0)"%w)
w=9 # inequality (3.3) with C a/Lambda^2 replaced by its proof bound: 1/2 sum(2(L+k)l-k l^2/6)
for tr in range(200000):
    N=int(rng.integers(2,30)); al=rng.dirichlet(np.ones(N)); H=rng.normal(size=N)*rng.choice([.3,1,3,10]); H+=2-al @ H; Lam=rng.choice([1.5,3,6.]); k=rng.uniform(1/6,2); L=4; z=rng.exponential()*3
    psi=np.where(H<=0,0,np.where(H<=Lam,H*H/2,1.5*Lam**2-Lam**3/np.maximum(H,1e-9))); dp=np.where(H<=0,0,np.where(H<=Lam,H,Lam**3/np.maximum(H,1e-9)**2))
    A=.5*al @ psi; B=.5*al @ dp; t=A-B; a=.25*al @ H**2; Gt=1/t if t>=1/L else 2*L-L*L*t; l=np.where(H>Lam,H-dp,0)
    w=min(w,z+k*(a-1)-1-2*sqrt(k)-(z*Gt*t-Gt*A)+.5*al @ np.maximum(0,2*(L+k)*l-k*l*l/6))
print("(3.3): minimum of left minus right = %.3e (must be >= 0)"%w)

# Claim 3(a): body B ∩ (conv P x thin cone), P a regular simplex with N points, in R^(d-1) (degenerate limit): density (1-|w|^2)^((n-N+1)/2) on conv P
def lam_over_D(n,N,m=400000):
    th=rng.exponential(size=(m//N+2000,N)); th/=th.sum(1,keepdims=True); w2=(N*(th**2).sum(1)-1)/(N-1); k=n-N+1
    wt=np.exp(k/2*np.log1p(-np.minimum(w2,1-1e-12))); return (wt*np.sqrt(np.maximum(0,1-w2))).sum()/wt.sum()*k/(k+1)/sqrt(2*N/(N-1))
print("Claim 3(a): d(1-sqrt2*lambda/D) for N = d/2 (should tend to 4 from below or above like d^(-1/2)):",["%d: %.3f"%(d,d*(1-sqrt(2)*lam_over_D(d-1,d//2))) for d in (20,50,100,200,400)])
