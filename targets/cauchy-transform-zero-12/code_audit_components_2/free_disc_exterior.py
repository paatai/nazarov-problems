# Curated by Paata Ivanisvili
# Audit of constructor_B_components, (0.2) (Theorem H3 (d)) on a surface without ends: X = {|z-10| > 1} with x_0 = oo, zeta = z-10.  EMB = {zeta+10+sum b_k zeta^-k injective};
# A free disc with the centre w_0 and the radius del exists if and only if |w_0-10| <= 2-2del: 1/(t-w_0) = u-(10-w_0)u^2+..., u = 1/zeta, is a function of class S bounded by 1/del,
# so |10-w_0| <= 2(1-del) by Pick's inequality, with equality for disc + radial slit.  del = 0.3: border 1.4.
# Below: minimum over the b_k of the largest quotient of (0.2); solvable iff <= 1.
import numpy as np
from math import comb
from scipy.linalg import eigh
from scipy.optimize import minimize
def quot(b,N,w0,de):
    n0=3*N+2; S=[];A=[];F=[]; base=np.zeros(2*n0+1,complex); base[n0+1]=1; base[n0]=10
    for k,v in enumerate(b,1): base[n0-k]=v
    P=np.zeros(2*n0+1,complex); P[n0]=1
    for d in range(1,N+1):
        P=np.convolve(P,base)[n0:3*n0+1]; S.append([P[n0+n] for n in range(1,N+1)]); A.append([P[n0-n] for n in range(1,N+1)]); F.append([comb(d,k)*w0**(d-k)*de**k if k<=d else 0 for k in range(1,N+1)])
    S,A,F=[np.array(x)*np.sqrt(np.arange(1,N+1.)) for x in (S,A,F)]
    return eigh(A.conj() @ A.T+F.conj() @ F.T,S.conj() @ S.T,eigvals_only=True)[-1]
if __name__=='__main__':
    rng=np.random.default_rng(0)
    for w0 in (10.,8.9,8.7,8.5,8.2,0.):
        out=[]
        for N in (1,2,3,4,5):
            f=lambda x:quot(x,N,w0,.3); best=np.inf                      # w_0 real: b_k real (complex b_k gave the same minima for N <= 3)
            for sc in (0,.1,.3):
                x=sc*rng.normal(size=2*N-1)
                for _ in range(4): x=minimize(f,x,method='BFGS',options={'maxiter':500}).x; x=minimize(f,x,method='Nelder-Mead',options={'maxiter':3000,'xatol':1e-10,'fatol':1e-12}).x
                best=min(best,f(x))
            out.append(best)
        print('w_0=%g del=0.3 (|w_0-10| %s 1.4): N=1..5:'%(w0,'<' if abs(w0-10)<1.4 else '>'),' '.join('%.4f'%q for q in out),flush=True)
