"""Curated by Paata Ivanisvili.
Hostile test of Theorem 20(c) (evidence only): F_s = sqrt(1-s) G_1 + sqrt(s) G_lam in the plane, nodal domains inside a square of side R.
Written from the statement only. Theorem 15 predicts that the part of N_R of order 2 is  -D int(G_1^2-1) + D int(G_lam^2-1),  D = s(1-s) nu'(s),
so (i) the two regression slopes are -D and +D, (ii) Var N_R = 2 D^2 int int (K_1^2 + K_lam^2) + O(R^2) with nu'(s) measured independently.
Exact Gaussian waves (equally spaced directions, number > lam*R/sqrt2 + 25), triangular (self-dual) connectivity for both signs."""
import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import sys, numpy as np
from scipy import ndimage
from scipy.special import j0
lam=float(sys.argv[1]); s=float(sys.argv[2]); R=float(sys.argv[3]); M=int(sys.argv[4]); seed=int(sys.argv[5]); ds=0.04
h=0.5/max(1,lam); n=int(round(R/h))+1; x=np.linspace(0,R,n); rng=np.random.default_rng(seed)
TRI=np.array([[1,1,0],[1,1,1],[0,1,1]])
def wave(k):
    J=int(k*R/np.sqrt(2)+30); th=np.pi*(np.arange(J)+rng.random())/J
    c=(rng.standard_normal(J)-1j*rng.standard_normal(J))/np.sqrt(J)
    return ((np.exp(1j*k*np.outer(x,np.cos(th)))*c)@np.exp(1j*k*np.outer(np.sin(th),x))).real
def count(F):
    tot=0
    for P in (F>0,F<=0):
        L,m=ndimage.label(P,structure=TRI)
        e=np.unique(np.concatenate([L[0],L[-1],L[:,0],L[:,-1]]))
        tot+=m-np.count_nonzero(e)
    return tot
w=np.full(n,h); w[0]=w[-1]=h/2
rows=[]
for i in range(M):
    G1=wave(1.0); G2=wave(lam)
    N=[count(np.sqrt(1-t)*G1+np.sqrt(t)*G2) for t in (s-ds,s,s+ds)]
    rows.append([N[1],(N[2]-N[0])/(2*ds)/R**2,w@(G1**2-1)@w,w@(G2**2-1)@w])
A=np.array(rows); D=s*(1-s)*A[:,1]; Dm,De=D.mean(),D.std(ddof=1)/np.sqrt(M)
X=np.column_stack([np.ones(M),A[:,2],A[:,3]]); beta,res,_,_=np.linalg.lstsq(X,A[:,0],rcond=None)
r=A[:,0]-X@beta; s2=r@r/(M-3); cov=s2*np.linalg.inv(X.T@X)
# int int K^2 over the square: distribution of the difference vector (triangular weights)
u=np.linspace(0,R,1501); du=u[1]-u[0]; U,V=np.meshgrid(u,u); W=(R-U)*(R-V)*4; W[0]*=.5; W[-1]*=.5; W[:,0]*=.5; W[:,-1]*=.5
rr=np.hypot(U,V); I1=(W*j0(rr)**2).sum()*du*du; I2=(W*j0(lam*rr)**2).sum()*du*du
var=A[:,0].var(ddof=1)
print("lam=%g s=%g R=%g M=%d: mean N/R^2=%.5f  D=s(1-s)nu'=%.4f(%.4f)  slopes G1: %.4f(%.4f)  G_lam: %.4f(%.4f)  Var N/R^2=%.3f (rel.err %.2f)  2D^2 iint/R^2=%.3f  residual var/R^2=%.3f  check Var int G^2: %.2f %.2f"
 %(lam,s,R,M,A[:,0].mean()/R**2,Dm,De,beta[1],cov[1,1]**.5,beta[2],cov[2,2]**.5,var/R**2,np.sqrt(2/M),2*Dm**2*(I1+I2)/R**2,s2/R**2,A[:,2].var()/(2*I1),A[:,3].var()/(2*I2)),flush=True)
