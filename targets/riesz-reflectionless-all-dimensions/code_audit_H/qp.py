# Curated by Paata Ivanisvili
# Hostile test of the final inequality Q_x[m] >= (kap-A[sigma]) u(x)^2, m >= 0: direct minimization of Q_x[m] over nonnegative ring charges m with u(x)=1 (convex quadratic program, NNLS),
# without using sigma. If the minimum were below kap-A[sigma], the certificate or Lemmas 1-4 would be wrong. Also: smallest eigenvalue of the matrix A(zeta_i,zeta_j) (Lemmas 1-3).
import numpy as np, sys
from scipy.optimize import nnls
L=np.longdouble
def cert(fn):
    T=[l for l in open(fn) if l[0]!='#']; sm,hw=map(float,T[0].split()); v=list(map(float,T[1].split())); nh=int(T[2]); H=[tuple(map(float,l.split())) for l in T[3:3+nh]]; return sm,hw,v,H
def pts(dl,na,l1,l0,l9):
    P=[]
    th=np.pi*(np.arange(na)+.5)/na
    for l in np.arange(l1,-1+1e-9,dl): r=2.**l; P+=[(1,r*np.cos(t),(r*np.sin(t))**2) for t in th]
    for l in np.arange(l0,l9+1e-9,dl):
        r=2.**l
        for t in th:
            c,s=r*np.cos(t),r*np.sin(t)
            if (c-1)**2+s*s>.25: P.append((0,c,s*s))
    return np.array(P,dtype=L)
def form(P,s,H):
    s=L(s);p=(s+1)/2;q=(3-s)/2;e=(3*s-4)/2;n0=p-q;c,u,a=P.T; xi=(c-1)+u; X=xi**2+a; y1=c+u; W=y1**2+a; f=X**-p; Xq=X**-q
    dz=(c[:,None]-c[None,:])+(u[:,None]-u[None,:]); D=dz**2+a[:,None]+a[None,:]; Dq=D**-q; Hy=sum(L(C)*(((c-L(A))+u)**2+a+L(t))**-q for C,A,t in H)
    A=(f[:,None]-f[None,:])*(X[:,None]-X[None,:])*Dq/D/4+(p/(4*q))*(f[:,None]+f[None,:])*Dq-(n0/(4*q))*(f[:,None]*Xq[None,:]+Xq[:,None]*f[None,:])+(Hy[:,None]+Hy[None,:])*Dq/(4*q)
    Hs=W**(-s/4)*sum(L(C)*((1-L(A)*y1)**2+L(A)**2*a+L(t)*W)**-q for C,A,t in H); g=n0*np.expm1(e/2*np.log(W))*f+Hs; return A,g,Xq/(2*q)
if __name__=="__main__":
  for fn,s in (('cert_a.txt',4/3),('cert_a.txt',1.3432),('cert_c.txt',1.3582),('cert_d.txt',1.3672),('cert_d.txt',1.3712)):
      sm,hw,v,H=cert(fn); P=pts(.5,10,-16,-14,14); A,g,ph=form(P,s,H); d=1/np.sqrt(np.diag(A)); B=(A*d[:,None]*d[None,:]).astype(float); ev=np.linalg.eigvalsh(B); gg=(g*d).astype(float); pp=(ph*d).astype(float); n=len(P)
      C=np.linalg.cholesky(B+1e-11*np.eye(n)); b=np.linalg.solve(C,gg/2); K=1e4; M=np.vstack([C.T,K*pp[None,:]]); rhs=np.concatenate([b,[K]]); x,_=nnls(M,rhs,maxiter=20000); c=pp @ x; x/=c; Q=x @ B @ x-gg @ x
      print('%s s=%.6f: %d rings, eigenvalues of the normalized matrix A in [%.2e, %.2f]; min over m>=0 of Q_x[m]/u(x)^2 = %.6f (kap=%.5f); active %d; mass centre of u(x): near x %.2f, |y|<1/4 %.2f'%(fn,s,n,ev[0],ev[-1],Q,v[1],(x>0).sum(),(pp*x)[P[:,0]==1].sum(),(pp*x)[(P[:,0]==0)&(P[:,1]**2+P[:,2]<1/16)].sum()),flush=True)
