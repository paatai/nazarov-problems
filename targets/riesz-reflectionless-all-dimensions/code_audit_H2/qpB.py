# Curated by Paata Ivanisvili
# Theorem H2, direct test without test charges: minimize Q_x[m]/u(x)^2 over m>=0 with u(x)=1 and c'=lam fixed (convex quadratic program for each lam); rings = infinite dimension.
# Compare with the lower bound of Proposition B from own matrices (matB). Also the smallest eigenvalue of the new matrix A.
import numpy as np, sys
from scipy.optimize import nnls
L=np.longdouble
def pts(dl,na,l1,l0,l9):
    P=[];th=np.pi*(np.arange(na)+.5)/na
    for l in np.arange(l1,-1+1e-9,dl): r=2.**l; P+=[(1,r*np.cos(t),(r*np.sin(t))**2) for t in th]
    for l in np.arange(l0,l9+1e-9,dl):
        r=2.**l
        for t in th:
            c,s=r*np.cos(t),r*np.sin(t)
            if (c-1)**2+s*s>.25: P.append((0,c,s*s))
    return np.array(P,dtype=L)
def form(P,s,H):
    s=L(s);p=(s+1)/2;q=(3-s)/2;e=(3*s-4)/2;n0=p-q;Q=2-s;dl=1-s;c,u,a=P.T;xi=(c-1)+u;X=xi**2+a;y1=c+u;W=y1**2+a;f=X**-p;Xq=X**-q
    dz=(c[:,None]-c[None,:])+(u[:,None]-u[None,:]);D=dz**2+a[:,None]+a[None,:];Dq=D**-q;k=sum(L(C)*(((c-L(A))+u)**2+a+L(t))**-Q for C,A,t in H);wd=W**(dl/2)
    A=(f[:,None]-f[None,:])*(X[:,None]-X[None,:])*Dq/D/4+(p/(4*q))*(f[:,None]+f[None,:])*Dq-(n0/(4*q))*(f[:,None]*Xq[None,:]+Xq[:,None]*f[None,:])+(k[:,None]+k[None,:])*wd[:,None]*wd[None,:]*D**-Q/2
    ks=W**(-s/4)*sum(L(C)*((1-L(A)*y1)**2+L(A)**2*a+L(t)*W)**-Q for C,A,t in H);return A,n0*np.expm1(e/2*np.log(W))*f,ks,Xq/(2*q),wd*X**-Q
H=[(.075,1.,4.)]
# own matrices (output of matB): s -> M(1,2) entries for the interval [0.9,2], M(0,1), M(2,3)
def low(lam,Ms):
    G=[(1,0),(1,.9),(1,2),(0,1)]
    for i in range(3):
        a,b=G[i],G[i+1];d=a[0]*b[1]-a[1]*b[0];al=(b[1]-lam*b[0])/d;be=(a[0]*lam-a[1])/d
        if al>=-1e-12 and be>=-1e-12: m=Ms[i];return m[0]*al*al+2*m[1]*al*be+m[2]*be*be
if __name__=="__main__":
    import re
    T=open('mat.txt').read().split('\n');MM={}
    for l in T:
        m=re.match(r'(B\d) s=([\d.]+)',l)
        if m: key=(m[1],float(m[2]));MM[key]=[]
        m=re.match(r'\s+M\(\d,\d\) = \[(\S+) (\S+); (\S+)\]',l)
        if m: MM[key].append([float(x) for x in m.groups()])
    for key in [k for k in MM if k in (('B2',1.3712),('B2',1.3812),('B3',1.3962),('B3',1.4012))]:
        s=key[1];P=pts(.45,11,-16,-16,15);A,g0,ks,ph,ps=form(P,s,H);d=1/np.sqrt(np.diag(A));B=(A*d[:,None]*d[None,:]).astype(float);ev=np.linalg.eigvalsh(B);g0,ks,ph,ps=[(v*d).astype(float) for v in (g0,ks,ph,ps)];n=len(P);C=np.linalg.cholesky(B+1e-11*np.eye(n));out=[]
        for lam in (.3,.9,1.2,1.35,1.5,1.7,2.,3.):
            b=np.linalg.solve(C,(g0+lam*ks)/2);K=1e4;x,_=nnls(np.vstack([C.T,K*ph[None,:],K*ps[None,:]]),np.concatenate([b,[K,K*lam]]),maxiter=20000);Q=x @ B @ x-(g0+lam*ks) @ x;out.append('%.2f: %.5f >= %.5f'%(lam,Q,low(lam,MM[key]))+(' (constraints off %.0e)'%max(abs(ph @ x-1),abs(ps @ x-lam)) if max(abs(ph @ x-1),abs(ps @ x-lam))>1e-4 else ''))
        print('%s s=%.4f, %d rings, eigenvalues of A in [%.1e,%.0f]; c\'/c: min Q_x/u^2 >= bound of Prop. B: '%(key[0],s,n,ev[0],ev[-1])+'; '.join(out),flush=True)
