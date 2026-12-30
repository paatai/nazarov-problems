# Curated by Paata Ivanisvili
import numpy as np, math, mpmath as mp
from scipy.optimize import minimize
import quot3
p,d,D=6.,32,90
B,NB,W=quot3.setup(1,p,d,D,3000)
R=math.sqrt(2*p*D)+4; x=np.linspace(-R,R,3000); H=quot3.herm(x,D,p)[d:D+1]
Hn=H/np.linalg.norm(H,axis=1,keepdims=True)
print('condition number of the normalised basis: %.2e'%np.linalg.cond(Hn))
# minimiser of the ill conditioned run, then coefficients in the Hermite basis, then re-evaluation with exact arithmetic
q=len(B)
def fg(v):
    f=v @ B; g=v @ NB; a2=f*f+1e-30; ap=a2**((p-2)/2); re=f*g; den=np.sum(ap*a2); num=np.sum(ap*re)
    G1=B @ ((p-2)*ap/a2*re*f+ap*g)+NB @ (ap*f); G2=B @ (p*ap*f)
    return num/den/d,(G1*den-num*G2)/den**2/d
rng=np.random.default_rng(1); v=rng.normal(size=q); v/=np.linalg.norm(v)
best=None
for _ in range(3):
    v=rng.normal(size=q); v/=np.linalg.norm(v)
    r=minimize(fg,v,jac=True,method='L-BFGS-B',options=dict(maxiter=400))
    if best is None or r.fun<best.fun: best=r
Q,Rr=np.linalg.qr(Hn.T)
c=np.linalg.solve(Rr,best.x)          # f*gamma^(1/p) = sum c_k Hn_k : an exact d-tail for any c
nb=np.linalg.norm(H,axis=1)
ck=c/nb                                # coefficients of orthonormal Hermite polynomials
print('quotient reported in the run: %.4f, max |coefficient| %.2e'%(best.fun,np.abs(c).max()))
# exact re-evaluation of that d-tail with 60 digits
mp.mp.dps=70
xs=[mp.mpf(-R)+ (2*mp.mpf(R))*i/3000 for i in range(3001)]
num=den=mp.mpf(0)
for X in xs:
    h0=mp.mpf(1); h1=X; vals=[h0,h1]
    for k in range(1,D): vals.append((X*vals[k]-mp.sqrt(k)*vals[k-1])/mp.sqrt(k+1))
    f=mp.fsum(mp.mpf(ck[k-d])*vals[k] for k in range(d,D+1)); g=mp.fsum(k*mp.mpf(ck[k-d])*vals[k] for k in range(d,D+1))
    w=mp.exp(-X*X/2); den+=w*f**6; num+=w*f**5*g
print('same coefficients, 70 digits: quotient', mp.nstr(num/den/d,8))
