# Curated by Paata Ivanisvili
# Blind reconstruction B, evidence only: (1) Funk-Hecke eigenvalues of the kernels, (2) signs of Taylor coefficients,
# (3) lambda_4(t^4), (4) the pointwise inequality 1-exp(-(psi-phi)) <= <grad psi, grad phi> for random convex bodies in R^3.
import numpy as np
from scipy.special import roots_jacobi, gammaln, eval_gegenbauer
from scipy.optimize import minimize
def w_int(p,n,extra,N=80):                      # int p(t) (1-t^2)^extra dm(t), m = law of <w,w'> on S^{n-1} (exact for polynomials p)
    e=(n-3)/2+extra; x,wt=roots_jacobi(N,e,e); Z=np.exp(gammaln((n-1)/2)+gammaln(.5)-gammaln(n/2)); return (wt*p(x)).sum()/Z
def P(k,n,t): return eval_gegenbauer(k,(n-2)/2,t)/eval_gegenbauer(k,(n-2)/2,1.0)
def mu(k,n): return np.prod([(2*i-1)/(n+2*i-3) for i in range(1,k//2+1)]) if k else 1.0       # |multiplier| of R on degree k
bad=0
for n in (7,10,20,60):
    cn=1/w_int(lambda t:1+0*t,n,-.5)
    for k in range(0,13,2):
        l0=cn*w_int(lambda t:P(k,n,t),n,-.5); l1=cn*w_int(lambda t:((n-3)*t*t-1)*P(k,n,t),n,-1.5)
        e0=abs(l0/mu(k,n)**2-1); e1=abs(l1-k*(k+n-2)*mu(k,n)**2)/max(1e-300,(k*(k+n-2)*mu(k,n)**2) or 1)
        bad+=(e0>1e-6)+(e1>1e-6)
    l4=w_int(lambda t:t**4*P(4,n,t),n,0); bad+=abs(l4*n*(n+2)*(n+4)*(n+6)/24-1)>1e-9
print('kernel identities (H <-> mu_k^2, F <-> k(k+n-2)mu_k^2, lambda_4(t^4)=24/(n(n+2)(n+4)(n+6))): failures',bad)
for n in (5,6,10,100):
    a=1.0; ok=True; mx=0
    for j in range(1,20001):
        an=a*(1+1/(2*j)); b=(n-3)*a-an; ok&=b>0; mx=max(mx,b/(n*np.sqrt(j))); a=an
    print('n=%d: b_j>0 for 1<=j<=20000: %s, max b_j/(n sqrt j)=%.3f'%(n,ok,mx))
# (4) bodies in R^3: h_M(u) = 1 + sum of small even bumps, made convex by taking h_M = max of linear functions over random symmetric points (polytope) + ball
rng=np.random.default_rng(2); worst=-9; near=[]
for trial in range(12):
    V=rng.normal(size=(14,3)); V*=rng.uniform(.5,1.5,(14,1))/np.linalg.norm(V,axis=1)[:,None]; al=rng.uniform(.2,.8)
    s=.05
    def h(u): r=np.linalg.norm(u); q=V@u/s/r; m=abs(q).max(); return al*r+(1-al)*r*s*(m+np.log(np.exp(q-m).sum()+np.exp(-q-m).sum()))/1.0      # smooth, convex, even
    def gradh(u,e=1e-5): return np.array([(h(u+e*d)-h(u-e*d))/(2*e) for d in np.eye(3)])
    def hpol(v):                               # h_{M°}(v)=1/rho_M(v)=max_u <u,v>/h(u)
        best=0
        for st in range(6):
            x0=v+(0 if st==0 else .5)*rng.normal(size=3); f=lambda x:-(x@v)/h(x)
            r=minimize(f,x0,method='BFGS',options={'gtol':1e-10}); 
            if -r.fun>best: best=-r.fun; arg=r.x
        return best,arg/h(arg)                 # maximizer = boundary point y of M° with outer normal v
    for _ in range(6):
        u=rng.normal(size=3); u/=np.linalg.norm(u); x=gradh(u); H,y=hpol(u); psi=np.log(h(u)); phi=-np.log(H)
        gp=x/h(u)-u; gf=-(y/H-u); lhs=1-np.exp(-(psi-phi)); rhs=gp@gf; worst=max(worst,lhs-rhs); near.append((round(psi-phi,4),round(rhs-lhs,5)))
print('pointwise inequality: max of lhs-rhs over 72 points =',worst,'(must be <= 0 up to rounding)'); print(' samples (psi-phi, slack):',near[:8])
