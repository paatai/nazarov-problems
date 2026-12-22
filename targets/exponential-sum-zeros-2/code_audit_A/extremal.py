# Curated by Paata Ivanisvili
# Audit, written from the statement of Theorem 1 only. For given n and q: the smallest radius r of a disc that contains n-1+q zeros of some nonzero sum of n exponentials with frequencies in the closed unit disc
# (local optimisation, many random starts; so the values are upper bounds for the true minimum). Theorem 1 says r >= q/C.
# Unknowns: frequencies a_1..a_n, zeros r*b_1..r*b_N (N=n-1+q), |a|,|b| <= 1. p vanishes at all points iff W c = 0 for some c != 0, W = divided differences of e^{r a b} in a and b (so multiple points are allowed).
import numpy as np, sys, time
from math import lgamma
from scipy.optimize import minimize
from scipy.signal import lfilter
n=int(sys.argv[1]); q=int(sys.argv[2]); T=float(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 1); N=n-1+q; ML=70
def H(x):                                      # H[m,i]=h_{m-i}(x_1..x_{i+1})
    k=len(x); out=np.zeros((ML,k),complex); h=np.zeros(ML,complex); h[0]=1
    for i in range(k):
        h=lfilter([1],[1,-x[i]],h); out[i:,i]=h[:ML-i]
    return out
LF=np.array([lgamma(m+1) for m in range(ML)])
def resid(x):
    a=x[:n]+1j*x[n:2*n]; b=x[2*n:2*n+N]+1j*x[2*n+N:2*n+2*N]; r=x[-1]; Ha=H(a); Hb=H(b); w=np.exp(np.arange(ML)*np.log(r)-LF); W=(Hb.T*w)@Ha      # rows b, columns a
    j=np.arange(N); i=np.arange(n); W=W*np.exp(LF[j]-j*np.log(r))[:,None]                       # W[j,i] ~ unit lower/upper triangular scale; column i=j has entry 1 at r->0
    c=np.zeros(n,complex); c[n-1]=1
    try: c[:n-1]=np.linalg.solve(W[:n-1,:n-1],-W[:n-1,n-1])
    except np.linalg.LinAlgError: return np.ones(2*q)
    c/=np.linalg.norm(c); g=W[n-1:,:]@c; return np.concatenate([g.real,g.imag])
cons=[{'type':'eq','fun':resid},{'type':'ineq','fun':lambda x:1-np.concatenate([x[:n]**2+x[n:2*n]**2,x[2*n:2*n+N]**2+x[2*n+N:2*n+2*N]**2])}]
best=9e9; bx=None; t0=time.time(); runs=conv=0
while time.time()-t0<T:
    rr=np.sqrt(rng.random(n+N)); ph=rng.random(n+N)*2*np.pi; z=rr*np.exp(1j*ph); mode=rng.integers(6)
    if mode==1: z=z/abs(z)
    if mode==2: z[n:]=np.where(rng.random(N)<.5,1,-1)*(1+.05*rng.normal(size=N))*np.exp(.05j*rng.normal(size=N)); z[n:]/=np.maximum(1,abs(z[n:]))
    if mode==3: z=z.real+0j
    if mode>=4:                                # near the example with frequencies = n-th roots of unity: n-1 zeros at 0, the others on a circle
        z[:n]=np.exp(2j*np.pi*np.arange(n)/n); z[n:]=.02*z[n:]; z[n+n-1:]=np.exp(2j*np.pi*(np.arange(q)+.5*(mode==5))/n); s=rng.choice([.003,.02,.1]); z=z*(1-s*np.abs(rng.normal(size=n+N)))*np.exp(1j*s*rng.normal(size=n+N)); z/=np.maximum(1,abs(z))
    if best<9e8 and rng.random()<.35: z=bx+.15*(rng.normal(size=n+N)+1j*rng.normal(size=n+N)); z/=np.maximum(1,abs(z))
    r0=(best if best<9e8 else 1.6*q+.5*n)*rng.uniform(.8,1.3) if mode<4 else np.exp((lgamma(2*n)-lgamma(n))/n)*1.02; x0=np.concatenate([z[:n].real,z[:n].imag,z[n:].real,z[n:].imag,[r0]]); runs+=1
    try: s=minimize(lambda x:x[-1],x0,jac=lambda x:np.eye(len(x))[-1],constraints=cons,bounds=[(-1,1)]*(2*n+2*N)+[(.05,40)],method='SLSQP',options={'maxiter':300,'ftol':1e-9})
    except Exception: continue
    if abs(resid(s.x)).max()<1e-7 and cons[1]['fun'](s.x).min()>-1e-6:
        conv+=1
        if s.x[-1]<best-1e-6: best=s.x[-1]; bx=(s.x[:n]+1j*s.x[n:2*n]).tolist()+(s.x[2*n:2*n+N]+1j*s.x[2*n+N:2*n+2*N]).tolist(); bx=np.array(bx)
print('n=%d q=%d (zeros %d): smallest radius found r=%.4f, r/q=%.4f, r/n=%.4f, q/r=%.4f (runs %d, converged %d)'%(n,q,N,best,best/q,best/n,q/best,runs,conv),flush=True)
if len(sys.argv)>5 and bx is not None: print('   frequencies',np.round(bx[:n],3).tolist(),'\n   zeros/r',np.round(bx[n:],3).tolist())
