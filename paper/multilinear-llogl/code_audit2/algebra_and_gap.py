# Curated by Paata Ivanisvili
# (1) Lemma 2.2: the identity before the Gaussian average, for small n, m (symbolic).  (2) exponents of Lemma 4.1 and of Section 5.
# (3) Lemma 4.1(ii) in the plane: int_{E'} |V_g| >= c U for g with no mass in E, also for symmetric g with V_g(0)=0 (numerical).
import sympy as sp, numpy as np
from scipy.special import erf, gamma
for n,m in ((1,2),(1,3),(2,2),(2,3),(3,2)):
    d=n*m; t=sp.symbols('t',positive=True); x=sp.symbols('x0:%d'%n,real=True); y=[sp.symbols('y%d_0:%d'%(i,n),real=True) for i in range(m)]
    rho2=sum((x[j]-y[i][j])**2 for i in range(m) for j in range(n))+t**2
    phi=-rho2**sp.Rational(-(d-1),2)/(d-1)
    lap=sum(sp.diff(phi,z,2) for z in x)+sp.diff(phi,t,2)
    cross=sum((x[j]-y[i][j])*(x[j]-y[k][j]) for i in range(m) for k in range(m) if i!=k for j in range(n))
    assert sp.simplify(lap*rho2**sp.Rational(d+3,2)+(d+1)*cross)==0
print('Lemma 2.2: Laplacian of the kernel = -(d+1) rho^(-d-3) sum_{i!=k}(x-y_i).(x-y_k): checked for (n,m)=(1,2),(1,3),(2,2),(2,3),(3,2)')
n,m,k,p=sp.symbols('n m k p',positive=True); d=n*m; q=(m-k)/m
assert sp.simplify(d-(d+1)*q-(n*k-1+k/m))==0
om=2/(2*m*p+p-2); assert sp.simplify(om*(m-1/p+sp.Rational(1,2))-1/p)==0 and sp.simplify(1/p-om*(m-1/p)-om/2)==0
A=p-(2-p)/(2*m); assert sp.simplify(A/p+1/(m*p)-1-1/(2*m))==0 and sp.simplify(1+(p-A)/(2-p)-1-1/(2*m))==0
pp=p/(p-1); a=1/(1+m*(p-1)); assert sp.simplify((1-1/p)*a-1/(m*p+pp))==0 and sp.simplify((p-1)*a-1/(m-1+pp))==0
print('exponents of Lemma 4.1(iii), of the proof of Theorem 4 and of (5.2): correct')
rng=np.random.default_rng(3)
def fields(sq,c,X,m):                      # n=2; squares sq=(x0,y0,side), heights c; returns V=grad_x phi at t=0 and U
    d=2*m; s=np.exp(np.arange(np.log(1e-7),np.log(4e3),.15)); r=np.sqrt(s); g=lambda z:np.sqrt(np.pi)/(2*r)*erf(r*z)
    def hk(P):
        h=np.zeros((len(P),len(s))); K=np.zeros((2,len(P),len(s)))
        for (a,b,l),w in zip(sq,c):
            z=[(P[:,0:1]-a,P[:,0:1]-a-l),(P[:,1:2]-b,P[:,1:2]-b-l)]
            H=[g(u)-g(v) for u,v in z]; Kk=[(np.exp(-s*v*v)-np.exp(-s*u*u))/(2*s) for u,v in z]
            h+=w*H[0]*H[1]; K[0]+=w*Kk[0]*H[1]; K[1]+=w*H[0]*Kk[1]
        return h,K
    h,K=hk(X); V=m*(s**((d+1)/2)*K*h**(m-1)).sum(-1)*.15/gamma((d+1)/2)
    h0,_=hk(np.zeros((1,2))); U=(s**((d+1)/2)*np.exp(-s)*h0**m).sum()*.15/gamma((d+1)/2)
    return V,U
gx=(np.arange(12)+.5)/24-.25; X=np.array([(a,b) for a in gx for b in gx])
for m in (2,3):
    best=9e9
    for trial in range(400):
        N=rng.integers(1,6); sq=[];c=[]
        while len(sq)<N:
            l=np.exp(rng.uniform(-3,1.5)); a,b=rng.uniform(-3,3,2)*np.exp(rng.uniform(-1,1))
            if a<.5 and a+l>-.5 and b<.5 and b+l>-.5: continue
            w=np.exp(rng.normal(0,1.5)); 
            if trial%2: sq+=[(a,b,l),(-a-l,b,l),(a,-b-l,l),(-a-l,-b-l,l)]; c+=[w]*4
            else: sq.append((a,b,l)); c.append(w)
        V,U=fields(sq,c,X,m); best=min(best,np.hypot(*V).mean()/4/U)
    print('n=2, m=%d: smallest value of int_{E\'} |V_g| / U found: %.4f  (400 functions g, half of them symmetric)'%(m,best))
