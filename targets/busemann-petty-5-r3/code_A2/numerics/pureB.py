# Curated by Paata Ivanisvili
# flat-linear model: min over eta (degrees>=10) of  D_spec - R_b(p*), p* = grad(sum beta_j Z_j), j in the first J basis functions; unit: m6^2*42*a6^2
import numpy as np, sys
from scipy.optimize import minimize
from icobasis import *
K=int(sys.argv[1]);J=int(sys.argv[2])
P,W=tri_grid(max(44,K//2+14))
ks,B,_=basis(K,P,W)
m=np.array([mk(k) for k in ks]);L=ks*(ks+1.);n=len(ks)
# basis for psi: psi = sum b_j Z_j ; D_spec = sum m^-2 L b^2
g1,g2,h11,h12,h22=(B[:,i] for i in range(1,6))
# cubic tensors with the first J functions
T=np.array([ (g1*(W*(-L[j]*B[j,0])))@g1.T+(g2*(W*(-L[j]*B[j,0])))@g2.T for j in range(J)])     # E div(p*_j) <grad Zi,grad Zk>
S=np.array([[ (h11*W)@(g1[i]*g1[j])+(h12*W)@(g1[i]*g2[j]+g2[i]*g1[j])+(h22*W)@(g2[i]*g2[j]) for j in range(J)] for i in range(J)]) # E Hess Z_k [p_i,p_j]
def slack(b6,beta):
    # D_spec-R_b = b'(diag(L/m^2) -3 diag L - 2 sum beta_j T_j) b + 4 sum L_j beta_j b_j - 2 sum L_j beta_j^2 - 2 sum_k b_k beta_i beta_j S_ijk
    M=np.diag(L/m**2-3*L)-2*np.tensordot(beta,T,axes=1)
    l=np.zeros(n);l[:J]=4*L[:J]*beta;l-=2*np.einsum('i,j,ijk->k',beta,beta,S)
    c0=-2*(L[:J]*beta**2).sum()
    q=M[1:,1:];ev=np.linalg.eigvalsh(q)[0]
    if ev<=0: return -1e3+ev,None
    lin=2*M[0,1:]*b6+l[1:]
    eta=-.5*np.linalg.solve(q,lin)
    val=M[0,0]*b6**2+l[0]*b6+c0+.5*lin@eta
    return val/(42*b6**2),eta
if __name__=='__main__':
    print('K',K,'n',n,'J',J)
    for a6 in [float(s) for s in sys.argv[3].split(',')]:
        b6=.625*a6
        best=None
        for f0 in (.2,.4,.7,1.):
            x0=np.zeros(J);x0[0]=f0
            r=minimize(lambda f: -slack(b6,f*b6)[0],x0,method='Nelder-Mead',options=dict(maxiter=600,xatol=1e-3,fatol=1e-5))
            if best is None or r.fun<best.fun: best=r
        s,eta=slack(b6,best.x*b6)
        s1=max((slack(b6,np.array([f]+[0]*(J-1))*b6)[0],f) for f in np.arange(.05,1.3,.05))
        print('a6=%.4f best slack %.3f f=%s ; f6 only: %.3f (f=%.2f) ; eta/b6 %s'%(a6,s,np.round(best.x,2),s1[0],s1[1],np.round(eta[:5]/b6,2)),flush=True)
