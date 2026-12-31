# Curated by Paata Ivanisvili
# The same test in the true dimension d=4: m = sum m_i x (uniform probability measure on the 2-sphere {y_1=a_i,|y_perp|=rho_i}); finite energies since 2q<2; averages over y_perp.z_perp in closed form.
import numpy as np
from scipy.optimize import nnls
from qp import cert,pts
L=np.longdouble
def form4(P,s,H):
    s=L(s);p=(s+1)/2;q=(3-s)/2;e=(3*s-4)/2;n0=p-q;c,u,a=P.T;xi=(c-1)+u;X=xi**2+a;y1=c+u;W=y1**2+a;f=X**-p;Xq=X**-q
    dz=(c[:,None]-c[None,:])+(u[:,None]-u[None,:]);al=dz**2+a[:,None]+a[None,:];be=2*np.sqrt(a[:,None]*a[None,:]);mi=dz**2+(np.sqrt(a)[:,None]-np.sqrt(a)[None,:])**2;pl=al+be
    small=be<1e-3*al; Dq=np.where(small,al**-q*(1+q*(q+1)/6*(be/al)**2),(pl**(1-q)-mi**(1-q))/(2*be*(1-q)))
    mi2=np.where(mi>0,mi,1);Dq1=np.where(small,al**(-q-1)*(1+(q+1)*(q+2)/6*(be/al)**2),(mi2**-q-pl**-q)/(2*be*q));np.fill_diagonal(Dq1,0)
    Hy=sum(L(C)*(((c-L(A))+u)**2+a+L(t))**-q for C,A,t in H)
    A=(f[:,None]-f[None,:])*(X[:,None]-X[None,:])*Dq1/4+(p/(4*q))*(f[:,None]+f[None,:])*Dq-(n0/(4*q))*(f[:,None]*Xq[None,:]+Xq[:,None]*f[None,:])+(Hy[:,None]+Hy[None,:])*Dq/(4*q)
    Hs=W**(-s/4)*sum(L(C)*((1-L(A)*y1)**2+L(A)**2*a+L(t)*W)**-q for C,A,t in H);g=n0*np.expm1(e/2*np.log(W))*f+Hs;return A,g,Xq/(2*q)
if __name__=="__main__":
    for fn,s,low in (('cert_a.txt',4/3,.0036),('cert_b.txt',1.3482,.0033),('cert_d.txt',1.3712,.0014)):
        sm,hw,v,H=cert(fn);P=pts(.5,12,-16,-14,14);A,g,ph=form4(P,s,H);d=1/np.sqrt(np.diag(A));B=(A*d[:,None]*d[None,:]).astype(float);ev=np.linalg.eigvalsh(B);gg=(g*d).astype(float);pp=(ph*d).astype(float);n=len(P)
        C=np.linalg.cholesky(B+1e-11*np.eye(n));b=np.linalg.solve(C,gg/2);K=1e4;M=np.vstack([C.T,K*pp[None,:]]);x,_=nnls(M,np.concatenate([b,[K]]),maxiter=20000);x/=pp @ x;Q=x @ B @ x-gg @ x
        print('d=4, %s s=%.6f: %d spheres, eigenvalues of the normalized A in [%.2e, %.1f]; min over m>=0 of Q_x[m]/u(x)^2 = %.6f; kap-A[sigma] about %.4f'%(fn,s,n,ev[0],ev[-1],Q,low),flush=True)
