# Curated by Paata Ivanisvili
# well conditioned version (n = 1): g = f gamma^(1/p) = sum_{j>=d} c_j psi_j, psi_j Hermite functions of the weight exp(-x^2/2p')
import numpy as np, math, sys
from scipy.optimize import minimize
def run(p,d,M,m,rng,tries=4):
    pp=p/(p-1); s=math.sqrt(pp/2.)      # weight exp(-x^2/(2p')) = exp(-u^2/4), x = u s', u = x*sqrt(2/p')
    a=math.sqrt(2/pp); D=d+M; Rx=(math.sqrt(4*D)+7)/a; x=np.linspace(-Rx,Rx,m); h=x[1]-x[0]; u=a*x
    P=np.zeros((D+1,m)); P[0]=np.exp(-u*u/4)*(2*math.pi)**-.25*math.sqrt(a); P[1]=u*P[0]
    for k in range(1,D): P[k+1]=(u*P[k]-math.sqrt(k)*P[k-1])/math.sqrt(k+1)
    dP=np.zeros_like(P)
    for k in range(D): dP[k]=a*((math.sqrt(k)*P[k-1] if k else 0)-math.sqrt(k+1)*P[k+1])/2
    B=P[d:D]; E=dP[d:D]+B*x/p
    def fg(c):
        g=c @ B; e=c @ E; a2=g*g+1e-30; ap=a2**((p-2)/2); den=np.sum(ap*a2); num=(p-1)*np.sum(ap*e*e)
        G1=(p-1)*(B @ ((p-2)*ap/a2*e*e*g)+2*E @ (ap*e)); G2=B @ (p*ap*g)
        return num/den/d,(G1*den-num*G2)/den**2/d
    best=9
    for _ in range(tries):
        c=rng.normal(size=M)*np.exp(-np.arange(M)/(0.3*M)); r=minimize(fg,c/np.linalg.norm(c),jac=True,method='L-BFGS-B',options=dict(maxiter=3000,maxfun=4000)); best=min(best,r.fun)
    return best
rng=np.random.default_rng(3)
for p in (2.5,3.,4.,6.,12.):
    print('p=%g 2/p=%.4f :'%(p,2/p),' '.join('d=%d %.4f'%(d,run(p,d,M,m,rng)) for d,M,m in ((2,24,3000),(8,40,4000),(32,70,6000),(128,120,9000),(400,180,14000))),flush=True)
