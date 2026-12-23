# Curated by Paata Ivanisvili
# Audit A, (S3),(S4): profile of [S] (7.1) with fronts of width e0.  lambda_c, positivity for |k|>=2, evolution norm at |k|=1,
# sign of the 21 entry.  Kernel of (kappa^2-d_y^2)^{-1/2} is K_0(kappa|v|)/pi; log singularity by product integration.
import numpy as np
from scipy.special import k0
from scipy.linalg import expm,eigh
from scipy.optimize import brentq
e0,n=.3,120
x,w=np.polynomial.legendre.leggauss(n); t=(x+1)/2; w=w/2
phi=np.exp(-1/(t*(1-t))); phi/=np.sum(w*phi)
y=1+e0*t; W=e0*w; p=phi/e0
def logint(y0):            # int_1^{1+e0} log|y0-z| p dz with subtraction
    g=np.interp(y0,y,p); a=y0-1; b=1+e0-y0
    f=np.where(np.abs(y0-y)>1e-14,np.log(np.maximum(np.abs(y0-y),1e-300))*(p-g),0.)
    return np.sum(W*f)+g*(a*np.log(a)+b*np.log(b)-e0)
def Gmat(kap):             # matrix of G_kap on functions on E_+, and the reflected part
    r=np.abs(y[:,None]-y[None,:]); np.fill_diagonal(r,1.)
    S=(k0(kap*r)+np.log(r))/np.pi; np.fill_diagonal(S,(-np.log(kap/2)-np.euler_gamma)/np.pi)
    a=y-1; b=1+e0-y; full=a*np.log(a)+b*np.log(b)-e0
    Lg=np.log(r); Lg=Lg*W[None,:]; np.fill_diagonal(Lg,0.); np.fill_diagonal(Lg,full-Lg.sum(1))
    return S*W[None,:]-Lg/np.pi,k0(kap*(y[:,None]+y[None,:]))/np.pi*W[None,:]
U=np.array([-(logint(a)-np.sum(W*np.log(a+y)*p))/np.pi for a in y])      # U on E_+, odd profile p
f=np.sqrt(p); q=np.sqrt(W)
def forms(kap):
    A,B=Gmat(kap); sym=lambda M:(lambda N:(N+N.T)/2)(q[:,None]*M/q[None,:])
    DD=np.diag(U)-sym(f[:,None]*(A+B)*f[None,:]); KK=np.diag(U)-sym(f[:,None]*(A-B)*f[None,:]); return DD,KK
low=lambda M:eigh(M,eigvals_only=True)[0]
lc=brentq(lambda k:low(forms(k)[0]),.2,1.5,xtol=1e-12)
if __name__=='__main__': print('lambda_c = %.5f'%lc)
if __name__=='__main__': print('lowest eigenvalues of the form at k=2,3,5 (kappa=k lambda_c):',['%.3f'%min(map(low,forms(k*lc))) for k in (2,3,5)],' of K at k=1: %.3f'%low(forms(lc)[1]))
def zz(k):                 # H=K^{1/2} D K^{1/2}, lowest eigenvalue -z^2
    DD,KK=forms(k); v,Q=eigh(KK); R=Q*np.sqrt(v)@Q.T; return low(R@DD@R)
gr=np.linspace(.1,lc,40); kb=gr[np.argmin([zz(k) for k in gr])]      # the upper branch is (kb,lambda_c)
if __name__=='__main__': print('largest z = %.3f at kappa = %.3f'%(np.sqrt(-zz(kb)),kb))
if __name__=='__main__': print('mu, lambda_c-lambda_f over mu^2, sup over t of |S(t)| e^{-ht}/(1+min(t,1/mu)), G(pF)(0)')
for mu in ((.1,.05,.02,.01) if __name__=='__main__' else ()):
    lf=brentq(lambda k:zz(k)+mu**2,kb,lc,xtol=1e-14); DD,KK=forms(lf); h=lf*mu
    A=np.block([[np.zeros((n,n)),-1j*lf*KK],[-1j*lf*DD,np.zeros((n,n))]])
    ev,X=np.linalg.eig(A); Xi=np.linalg.inv(X)
    T=np.concatenate([np.linspace(.2,3/mu,60),np.linspace(4/mu,12/mu,20)])
    sup=max(np.linalg.norm((X*np.exp(ev*s-h*s))@Xi,2)/(1+min(s,1/mu)) for s in T)
    i=np.argmin(abs(ev-h)); v=X[:,i]; e,ff=v[:n]/q,v[n:]/q      # v_+=e+j f ; on E_+: e+f
    e=e/np.sqrt(np.sum(W*abs(e)**2)*2); e=e*np.exp(-1j*np.angle(np.sum(W*e*f)))
    val=2*np.sum(k0(lf*y)/np.pi*W*f*e)                          # even part only contributes at y=0
    print('%.2f  %.3f  %.3f  %.4f%+.1ei  growth rate error %.1e'%(mu,(lc-lf)/mu**2,sup,val.real,val.imag,abs(ev[i]-h)))
