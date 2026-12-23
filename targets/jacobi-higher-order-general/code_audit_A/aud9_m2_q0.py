# Curated by Paata Ivanisvili
# Special case m=2, q=0 (auditor's independent route).  J^2-2 = J' (even sites) + J'' (odd sites):
#   J': p'_k=p_{2k-1}p_{2k}, q'_k=p_{2k}^2+p_{2k+1}^2-2 (p_0=0);   J'': p''_k=p_{2k}p_{2k+1}, q''_k=p_{2k+1}^2+p_{2k+2}^2-2.
# With y=x^2-2 the weight 2x^2(x^2-2)^4 sqrt(4-x^2)dx becomes y^4 sqrt(4-y^2)dy and sigma' changes by a factor with integrable logarithm, so
# Lambda_{A_2}(J)<infinity iff Lambda_{y^4}(J')<infinity, which is Theorem 8.  Checks: (i) blocks of T_2(J) are diagonal and M, Sigma add up;
# (ii) for finite perturbations H_{A_2}(J)=H_{x^4}(J')+H_{x^4}(J'') (two-sided); (iii) the half-line identity for the spectral integrals.
import numpy as np
from aud_blocks import quantities,MS,F_direct
from scipy.integrate import quad
rng=np.random.default_rng(9); worst=[0,0]
for t in range(20):
    n=12; u=np.zeros(n+20); u[8:8+n]=.12*rng.uniform(-1,1,n); p=1+u; k=np.arange(1,(n+16)//2)
    pe,qe=p[2*k+1]*p[2*k+2],p[2*k]**2+p[2*k+1]**2-2; po,qo=p[2*k+2]*p[2*k+3],p[2*k+1]**2+p[2*k+2]**2-2      # couplings to the right, two-sided
    A=np.array([np.diag([a,b]) for a,b in zip(pe,po)]); B=np.array([np.diag([a,b]) for a,b in zip(qe,qo)])
    N=len(p); J=np.diag(p[1:],1)+np.diag(p[1:],-1); G=J@J-2*np.eye(N); blk=max(max(abs(G[2*i:2*i+2,2*i:2*i+2]-B[i-1]).max(),abs(G[2*i:2*i+2,2*i+2:2*i+4]-A[i-1]).max()) for i in k[:-1])
    M,S=MS(quantities(A,B)); parts=[MS(quantities(a[:,None,None],b[:,None,None])) for a,b in ((pe,qe),(po,qo))]; F=F_direct(A,B); Fs=[F_direct(a[:,None,None],b[:,None,None]) for a,b in ((pe,qe),(po,qo))]
    worst[0]=max(worst[0],blk,abs(M-parts[0][0]-parts[1][0]),abs(S-parts[0][1]-parts[1][1])); worst[1]=max(worst[1],abs(F-sum(Fs)))
print(f"(i) blocks diagonal, M and Sigma additive: max error {worst[0]:.1e}; (ii) F additive: {worst[1]:.1e}")
def dens(p,q,x):                       # sigma'_ac of a half-line finite perturbation: p[1..n-1], q[0..n-1]
    z=(x-1j*np.sqrt(4-x*x))/2; n=len(q); a,b=0.,1.
    for k in range(n): a,b=b,((x-q[k])*b-(p[k] if k else 0)*a)/(p[k+1] if k+1<n else 1.)
    return np.sqrt(4-x*x)/(2*np.pi)/abs(b-np.conj(z)*a)**2
for t in range(3):
    n=9; p=np.ones(n+3); p[1:n]=1+.2*rng.uniform(-1,1,n-1); p[0]=0; K=(n+1)//2
    qe=np.array([p[2*k]**2+p[2*k+1]**2-2 for k in range(K)]); pe=np.ones(K+1); pe[1:]=[p[2*k-1]*p[2*k] for k in range(1,K+1)]
    L1=quad(lambda x:np.log(np.sqrt(4-x*x)/(2*np.pi*dens(p[:n],np.zeros(n),x)))*2*x**2*(x*x-2)**4*np.sqrt(4-x*x),-2,2,limit=400)[0]
    L2=quad(lambda y:np.log(np.sqrt(4-y*y)/(2*np.pi*dens(np.r_[0,pe[1:K+1]],np.r_[qe,0*qe[:1]],y))/1.)*y**4*np.sqrt(4-y*y)*2,-2,2,limit=400)[0]; c=quad(lambda y:np.log(2+y)*y**4*np.sqrt(4-y*y)*2,-2,2,limit=400)[0]
    print(f"(iii) spectral integral for J, weight 2x^2(x^2-2)^4: {L1:.8f};  for J', weight 2y^4, minus the constant int 2 y^4 sqrt(4-y^2) log(2+y): {L2-c:.8f}")
