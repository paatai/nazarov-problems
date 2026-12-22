# Curated by Paata Ivanisvili
# check: for ANY symmetric body K in R^3 with smooth gauge p and any M:  int_{S^2} h_PiK * Lap_M(p^-2) = 2 int A_K |v|_M^2 dS_K  and  int p*Lap_M(p^-2) = 2 int |v|_M^2/h_K dS_K
# so  int psi*Lap_M(p^{-2}) = 2 int |v|_M^2 (A_K - C/h_K) dS_K, which vanishes for solutions.
import numpy as np
rng=np.random.default_rng(3)
Q=[np.diag([1.,1.3,.8]),np.array([[1.2,.3,0],[.3,.9,.1],[0,.1,1.1]]),np.array([[.7,0,.2],[0,1.5,0],[.2,0,1.]])]
def p(x): return sum((np.einsum('...i,ij,...j',x,q,x))**2 for q in Q)**.25     # smooth norm (sum of 4th powers of Euclidean norms)
h=1e-3
def grad(f,x): return np.stack([(f(x+h*e)-f(x-h*e))/(2*h) for e in np.eye(3)],-1)
def hess(f,x):
    E=np.eye(3); H=np.empty(x.shape[:-1]+(3,3))
    for i in range(3):
        for j in range(3): H[...,i,j]=(f(x+h*E[i]+h*E[j])-f(x+h*E[i]-h*E[j])-f(x-h*E[i]+h*E[j])+f(x-h*E[i]-h*E[j]))/(4*h*h)
    return H
nt,nf=40,80; t,w=np.polynomial.legendre.leggauss(nt); f=2*np.pi*np.arange(nf)/nf
T,Fh=np.meshgrid(t,f,indexing='ij'); W=np.repeat(w[:,None],nf,1)*2*np.pi/nf
X=np.stack([np.sqrt(1-T**2)*np.cos(Fh),np.sqrt(1-T**2)*np.sin(Fh),T],-1).reshape(-1,3); W=W.ravel()
P=p(X); G=grad(p,X); HP=hess(p,X); rho=1/P
# point of dK over theta: y=rho*theta, nu_K density rho^3, v=G (degree 0), h_K(n)=1/|G|, dS_K = |G| dnu_K
nu=rho**3*W; Gn=np.linalg.norm(G,axis=1); N=G/Gn[:,None]; hK=1/Gn; dS=nu*Gn
def A(u):   # section area
    a=np.where(abs(u[:,:1])<.6,np.array([[1.,0,0]]),np.array([[0,1.,0]])); e1=np.cross(u,a); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(u,e1)
    ph=np.pi*np.arange(120)/120; pts=np.cos(ph)[None,:,None]*e1[:,None,:]+np.sin(ph)[None,:,None]*e2[:,None,:]; return np.sum(p(pts)**-2.,axis=1)*np.pi/120
AK=A(N); hPi=np.array([.5*np.sum(abs(N@x)*dS) for x in X])
for M in (np.eye(3),np.array([[2.,.5,0],[.5,1.,.3],[0,.3,.7]])):
    L=-2*P**-3*np.einsum('kij,ij->k',HP,M)+6*P**-4*np.einsum('ki,ij,kj->k',G,M,G)
    vm=np.einsum('ki,ij,kj->k',N,M,N)
    print('int h_PiK Lap = %.6f   2 int A|v|^2 dS = %.6f |  int p Lap = %.6f   2 int |v|^2/h dS = %.6f | min Lap_M(p^-2) on S^2 = %.4f'%(np.sum(hPi*L*W),2*np.sum(AK*vm*dS),np.sum(P*L*W),2*np.sum(vm/hK*dS),L.min()))
