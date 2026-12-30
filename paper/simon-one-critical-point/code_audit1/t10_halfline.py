# Curated by Paata Ivanisvili
# Audit check 10: conventions of Section 1.2. (i) (1.7): J(alpha) is the Jacobi matrix of the image of mu under 2cos(theta) (moments);
# (ii) (9.1) with the integral side computed from w=(1-|f|^2)/|1-zf|^2; (iii) Lambda_A(J(n)) = sum t_k(J(n)) for half-line matrices (formula (10) of the source).
import os; HERE=os.path.dirname(os.path.abspath(__file__))
import numpy as np
from numpy.polynomial import polynomial as P
rng=np.random.default_rng(3); al=np.concatenate([0.8*rng.uniform(-1,1,9),np.zeros(400)]); a=lambda n:-1.0 if n==-1 else (0.0 if n<-1 or n>=len(al) else al[n])
N=2**14; th=2*np.pi*(np.arange(N)+.5)/N; z=np.exp(1j*th); f=0*z
for c in al[8::-1]: f=(c+z*f)/(1+c*z*f)
w=(1-abs(f)**2)/abs(1-z*f)**2
print("total mass",np.mean(w))
M=60; J=np.zeros((M,M))
for n in range(M):
    J[n,n]=(1-a(2*n-1))*a(2*n)-(1+a(2*n-1))*(a(2*n-2) if n>=1 else 0.0)
    if n+1<M: J[n,n+1]=J[n+1,n]=np.sqrt((1-a(2*n-1))*(1-a(2*n)**2)*(1+a(2*n+1)))
v=np.eye(M)[0]; 
for k in range(1,9):
    v=J@v if k==1 else J@v
    print(f"  moment {k}: <J^k e0,e0> = {v[0]: .12f}, int (2cos)^k dmu = {np.mean((2*np.cos(th))**k*w): .12f}")
src=open(HERE+'/t1_sumrule.py').read().split("def J_from_x")[0]; ns={}; exec(src,ns); phi=ns['phi_poly']
def polym(c,X):
    R=0*X
    for t in c[::-1]: R=R@X+t*np.eye(len(X))
    return R
J0=np.diag(np.ones(M-1),1)+np.diag(np.ones(M-1),-1)
for name,A in [('1',[1.]),('(4-y^2)^2',P.polypow([4,0,-1],2)),('(y(4-y^2))^2',P.polypow([0,4,0,-1],2))]:
    A=np.array(A,float); Phi,cA=phi(A)
    lhs=np.trace(polym(Phi,J)-polym(Phi,J0))-cA*np.sum(np.log(np.diag(J,1)))
    WA=4*np.sin(th)**2*P.polyval(2*np.cos(th),A); rhs=np.mean(np.log(2*np.sin(th)**2/w)*WA)/2
    print(f"  A={name:13s}: sum of t_k(J) = {lhs: .10f},  right side of (9.1) = {rhs: .10f}")
