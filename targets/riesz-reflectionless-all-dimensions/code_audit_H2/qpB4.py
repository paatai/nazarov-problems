# Curated by Paata Ivanisvili
# as qpB.py, but in the true dimension d=4: m = sum of uniform measures on the 2-spheres {y_1=a,|y_perp|=rho}; averages over y_perp.z_perp in closed form
import numpy as np
from scipy.optimize import nnls
from qpB import pts,H
L=np.longdouble
def av(al,be,pl,mi,q):
    small=be<1e-3*al; return np.where(small,al**-q*(1+q*(q+1)/6*(be/al)**2),(pl**(1-q)-mi**(1-q))/(2*np.where(be>0,be,1)*(1-q)))
def form4(P,s):
    s=L(s);p=(s+1)/2;q=(3-s)/2;e=(3*s-4)/2;n0=p-q;Q=2-s;dl=1-s;c,u,a=P.T;xi=(c-1)+u;X=xi**2+a;y1=c+u;W=y1**2+a;f=X**-p;Xq=X**-q
    dz=(c[:,None]-c[None,:])+(u[:,None]-u[None,:]);al=dz**2+a[:,None]+a[None,:];be=2*np.sqrt(a[:,None]*a[None,:]);mi=dz**2+(np.sqrt(a)[:,None]-np.sqrt(a)[None,:])**2;pl=al+be
    Dq=av(al,be,pl,mi,q);DQ=av(al,be,pl,mi,Q);m2=np.where(mi>0,mi,1);D1=np.where(be<1e-3*al,al**(-q-1)*(1+(q+1)*(q+2)/6*(be/al)**2),(m2**-q-pl**-q)/(2*np.where(be>0,be,1)*q));np.fill_diagonal(D1,0)
    k=sum(L(C)*(((c-L(A))+u)**2+a+L(t))**-Q for C,A,t in H);wd=W**(dl/2)
    A=(f[:,None]-f[None,:])*(X[:,None]-X[None,:])*D1/4+(p/(4*q))*(f[:,None]+f[None,:])*Dq-(n0/(4*q))*(f[:,None]*Xq[None,:]+Xq[:,None]*f[None,:])+(k[:,None]+k[None,:])*wd[:,None]*wd[None,:]*DQ/2
    ks=W**(-s/4)*sum(L(C)*((1-L(A)*y1)**2+L(A)**2*a+L(t)*W)**-Q for C,A,t in H);return A,n0*np.expm1(e/2*np.log(W))*f,ks,Xq/(2*q),wd*X**-Q
for s in (1.3712,1.4012):
    P=pts(.5,11,-16,-15,14);A,g0,ks,ph,ps=form4(P,s);d=1/np.sqrt(np.diag(A));B=(A*d[:,None]*d[None,:]).astype(float);ev=np.linalg.eigvalsh(B);g0,ks,ph,ps=[(v*d).astype(float) for v in (g0,ks,ph,ps)];n=len(P);C=np.linalg.cholesky(B+1e-12*np.eye(n));out=[]
    for lam in (.9,1.2,1.4,1.5,1.7,2.):
        b=np.linalg.solve(C,(g0+lam*ks)/2);K=1e4;x,_=nnls(np.vstack([C.T,K*ph[None,:],K*ps[None,:]]),np.concatenate([b,[K,K*lam]]),maxiter=20000);out.append('%.2f: %.4f'%(lam,x @ B @ x-(g0+lam*ks) @ x))
    print('d=4 s=%.4f: %d spheres, eigenvalues of A in [%.2f,%.0f]; min Q_x/u^2 for c\'/c = '%(s,n,ev[0],ev[-1])+'; '.join(out),flush=True)
