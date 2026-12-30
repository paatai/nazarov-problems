# Curated by Paata Ivanisvili
# Hostile audit of Theorem Z1: independent numerical checks of the algebra.
import numpy as np
from scipy.special import ive, gammaln
from scipy.integrate import quad
rng=np.random.default_rng(2)
def gh(n): x,w=np.polynomial.hermite_e.hermegauss(n); return x,w/np.sqrt(2*np.pi)
X1,W1=gh(80)
# (5.3) J_tau[F,delta_y] by 2d quadrature, k=2 ; F=(2pi)^{-1}H^2 on V
def J_F_y(tau,yt,yn):
    k=2; t=1+tau
    # integrate over x in V with the Gaussian weight exp(-|x|^2/2)/(2pi)
    x=np.stack(np.meshgrid(X1,X1,indexing='ij'),-1); w=np.outer(W1,W1)
    f=((x-yt)*x).sum(-1)*np.exp(-((x-yt)**2).sum(-1)/(2*tau)-yn @ yn/(2*tau))
    return tau**(-k/2-1)*np.sum(w*f)
print('(5.3):')
for _ in range(4):
    tau=rng.uniform(0.8,5);yt=rng.normal(size=2);yn=rng.normal(size=2)*0.5;k=2;t=1+tau
    a=J_F_y(tau,yt,yn);b=t**(-k/2-1)*(k-yt @ yt/t)*np.exp(-yt @ yt/(2*t)-yn @ yn/(2*tau))
    # (5.4)
    y2=yt @ yt+yn @ yn; D=t**(-k/2-1)*(k-y2/t)*np.exp(-y2/(2*t)); N=t**(-k/2-2)*(yn @ yn)*np.exp(-y2/(2*t))
    Np=t**(-k/2-1)*(k-yt @ yt/t)*np.exp(-yt @ yt/(2*t))*(np.exp(-yn @ yn/(2*t))-np.exp(-yn @ yn/(2*tau)))
    print('  %.10f %.10f | (5.4) %.1e'%(a,b,abs(b-(D+N-Np))))
# A_tau(z), k=2
print('A_tau:')
X0=lambda x:x*np.exp(-(x**2).sum(-1,keepdims=True)/2)
for _ in range(3):
    tau=rng.uniform(0.05,0.5);z=rng.normal(size=2);k=2
    e=np.stack(np.meshgrid(X1,X1,indexing='ij'),-1); w=np.outer(W1,W1); y=z+np.sqrt(tau)*e
    q=((z-y)*(X0(z[None,None,:])-X0(y))).sum(-1); a=np.sum(w*q)/tau
    b=(1+tau)**(-k/2-1)*(k-z @ z/(1+tau))*np.exp(-z @ z/(2*(1+tau))); print('  %.10f %.10f'%(a,b))
# covariance matrices
for tau in (0.01,0.1,0.25):
    P=np.array([[0.5+1/tau,-1/tau],[-1/tau,1/tau]]);S=np.linalg.inv(P)-tau/4*np.eye(2); P2=np.array([[0.25+1/tau,-1/tau],[-1/tau,0.25+1/tau]]);S2=np.linalg.inv(P2)-tau/4*np.eye(2)
    print('Sig: det %.6f = tau-3tau^2/16 %.6f ; third Gaussian eigenvalues'%(np.linalg.det(S),tau-3*tau**2/16),np.linalg.eigvalsh(S2))
for t0 in (0.01,0.05):
    for tau in (t0,1,30):
        S=np.array([[1,1],[1,1+tau]])-t0/8*np.eye(2); print('7.3: tau0 %.2f tau %.2f eig'%(t0,tau),np.linalg.eigvalsh(S))
