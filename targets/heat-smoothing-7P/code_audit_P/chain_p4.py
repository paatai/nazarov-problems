# Curated by Paata Ivanisvili
"""p=4 (alpha=1/2): Conjecture 5 fails for a reversible chain with 4 states (numerical, not a proof).
States 1,2,3,4, uniform measure, symmetric jump rates J13=J24=15, J14=J23=1, J12=3/4, J34=0.  s=(+,+,-,-), Ns=32s.
(1) (1,s) is the global maximizer for f=s at the times used (random starts and a grid; u>=0);
(2) the local branch M = -32 sigma + eps^2 <g,(Q^{-1}-1/2)g> is not convex there;
(3) direct second differences of M_f for f=s(1+eps g), global maxima."""
import numpy as np, itertools
from scipy.optimize import minimize
from scipy.linalg import eigh
a=0.5; l=32.0
J=np.zeros((4,4))
for i,j,v in ((0,2,15.),(1,3,15.),(0,3,1.),(1,2,1.),(0,1,.75)): J[i,j]=J[j,i]=v
N=np.diag(J.sum(1))-J; s=np.array([1,1,-1,-1.]); S=np.diag(s); assert np.allclose(N @ s,l*s)
w,V=eigh(N); P=lambda t:V @ np.diag(np.exp(-t*w)) @ V.T
print("eigenvalues of N:",np.round(w,5))
def Mglob(f,t,starts):
    Pm=P(t); best=(-1e9,None)
    def fun(z):
        u=z*z; U=np.maximum(Pm @ u,1e-300); G=f*U**a; H=Pm @ G; q=np.mean(H*H); nn=np.mean(u*u); c=(Pm @ H)*G*a/U
        return -(0.5*np.log(q)-0.5*a*np.log(nn)),-((Pm @ c)/4/q-a*u/4/nn)*2*z
    for z0 in starts:
        r=minimize(fun,z0,jac=True,method='BFGS',options=dict(gtol=1e-14,maxiter=3000))
        if -r.fun>best[0]: best=(-r.fun,r.x)
    u=best[1]**2; return best[0],u/np.sqrt(np.mean(u*u))
rng=np.random.default_rng(0)
grid=[np.sqrt(np.array(t)+1e-3) for t in itertools.product((0,.33,.66,1.),repeat=4) if max(t)==1]
starts=[np.ones(4)+1e-2*rng.normal(size=4)]+grid+[np.sqrt(np.abs(rng.normal(size=4)))*np.where(rng.random(4)<.3,.03,1) for _ in range(60)]
f0=s
for t in (0.08,0.09,0.095,0.1,0.105,0.11):
    m,u=Mglob(f0,t,starts); print("sigma=%.3f  M_s+32 sigma = %.3e  maximizer u=%s"%(t,m+l*t,np.round(u,4)))
U=np.linalg.svd(np.ones((1,4)))[2][1:]
def tanhm(X):
    ww,VV=eigh(X); return VV @ np.diag(np.tanh(ww)) @ VV.T
def Qi(t):
    Q=(1-a)*np.eye(4)+a*tanhm(t*N)+tanhm(t*(S @ N @ S-l*np.eye(4))); q=U @ Q @ U.T; assert np.linalg.eigvalsh(q)[0]>0; return U.T @ np.linalg.inv(q) @ U
for t in (0.09,0.095,0.1):
    h=1e-4; D=(Qi(t+h)+Qi(t-h)-2*Qi(t))/h**2; ww,VV=eigh(D); print("sigma=%.3f eigenvalues of (Q^{-1})'':"%t,np.array2string(ww,precision=4)); g=VV[:,0]
g=g/np.sqrt(np.mean(g*g)); g*=np.sign(g[0]); print("direction g =",np.round(g,6)," mean",g.mean())
for eps in (0.002,0.004,0.006):
    f=s*(1+eps*g)
    for t,h in ((0.095,0.003),(0.097,0.002)):
        r=[Mglob(f,x,starts) for x in (t-h,t,t+h)]
        print("eps=%.3f sigma=%.3f h=%.3f second difference = %.4e  (predicted %.4e)  u=%s"%(eps,t,h,r[0][0]+r[2][0]-2*r[1][0],eps**2*np.mean(g*((Qi(t+h)+Qi(t-h)-2*Qi(t)) @ g)),np.round(r[1][1],4)))
