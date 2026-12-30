# Curated by Paata Ivanisvili
# Numerical test of the formulas of the paper "Two intervals of equal length against an arbitrary set in the uncertainty principle"
# (double precision; evidence only, no part of the proof). c = 1/2; T = |J||I| = 2 beta.
import numpy as np
c=0.5; gl=np.polynomial.legendre.leggauss
def nodes(a,b,n): x,w=gl(n); return (a+b)/2+(b-a)/2*x,(b-a)/2*w
e=lambda x: np.exp(2j*np.pi*x)
for T in (0.3,1.0,2.5):
    be=T/2; om=2*np.pi*be; t,w=nodes(-c,c,70); d=t[:,None]-t[None,:]; K=2*be*np.sinc(2*be*d); q=np.sqrt(w); ev,V=np.linalg.eigh(q[:,None]*K*q); lam=ev[-1]; ps0=V[:,-1]/q; ps0*=np.sign(ps0.sum())
    y1,wy=nodes(-be,be,70); Psi=lambda y: (e(-np.outer(np.atleast_1d(y),t)) @ (w*ps0)); Py=Psi(y1).real
    psi=lambda s,k=0: ((2j*np.pi*y1)**k*e(np.outer(np.atleast_1d(s),y1)) @ (wy*Py)).real/lam                  # k-th derivative, Lemma 3.1(d)
    s,ws=nodes(0,c,70); M=(ws*s**2*psi(s)).sum()/(ws*psi(s)).sum(); u=np.linspace(-1,1,9); R={}
    R['3.1a']=np.max(abs((c*c-u*u)*psi(u,2)-2*u*psi(u,1)+om**2*(M-u*u)*psi(u))); nu=(w*ps0).sum()/psi(0)[0]; R['3.1c']=np.max(abs(Psi(u)-nu*psi(c*u/be))); R['lam=beta nu^2/c']=abs(lam-be*nu**2/c)
    b=lambda z,k=0: ((-2j*np.pi*s)**k*e(-np.outer(np.atleast_1d(z),s))) @ (ws*psi(s)); bs=lambda z: np.conj(b(np.conj(z)))
    z=np.array([0.3-0.2j,-1.1-0.7j,2.0-0.05j,0.9+0j]); R['4.2']=np.max(abs(2j*np.pi*z*b(z)-(psi(c)*(1-e(-c*z))+(1-e(-np.outer(z,s))) @ (ws*abs(psi(s,1))))))
    bt=lambda z: ((e(-c*(z[:,None]-y1))/(z[:,None]-y1)) @ (wy*Py))/(2j*np.pi*lam); zz=np.array([0.2-0.5j,-1.5-0.4j,3-1j]); S2,W2=nodes(c,c+14,900); R['4.1']=np.max(abs(bt(zz)-e(-np.outer(zz,S2)) @ (W2*psi(S2))))
    def btr(y):                                     # boundary values from below, subtraction of the singularity
        y=np.atleast_1d(y).astype(float); g=lambda v: Psi(v).real*e(c*v); D=y[:,None]-y1; I=(abs(y)<be); N=(g(y1)[None,:]-g(y)[:,None])/np.where(abs(D)<1e-13,1,D); return e(-c*y)*(N @ wy+g(y)*(np.log(abs((y+be)/(y-be)))+1j*np.pi*I))/(2j*np.pi*lam)
    y=np.concatenate([np.linspace(-.97,.97,8)*be,be*np.array([1.05,1.5,3,9.3])]); I=(abs(y)<be)*1.0; B=b(y);Bt=btr(y);X=B.real;S=-B.imag;Rr=-Bt.imag; th=np.conj(B)/B; D=lam-I+2*lam*(Bt/B).real; Ph=lam*(1+Bt/B-np.conj(B)*Bt/B**2)
    R['4.2(iii)']=np.max(abs(Bt.real-(I-lam)*X/lam)); R['4.3']=np.max(abs(I-Ph-D*th)); R['5.1']=np.max(abs(D-(lam*(abs(B+Bt)**2-abs(Bt)**2)/abs(B)**2-I))); k=I>0; R['5.2']=np.max(abs(D-(1-lam)-2*S*(lam*Rr-(1-lam)*S)/abs(B)**2)[k])
    yi=np.linspace(-.8,.8,7)*be; ode=lambda f0,f1,f2: (be**2-yi**2)*f2-2*yi*f1+(om**2*M-4*np.pi**2*c*c*yi**2)*f0; R['ode b']=np.max(abs(ode(b(yi),b(yi,1),b(yi,2))-2j*np.pi*c*c*psi(0)*yi)); h=1e-3*be; f=[btr(yi+j*h) for j in (-2,-1,0,1,2)]
    R['ode b_t (differences)']=np.max(abs(ode(f[2],(f[0]-8*f[1]+8*f[3]-f[4])/(12*h),(-f[0]+16*f[1]-30*f[2]+16*f[3]-f[4])/(12*h*h)))); L=lambda x: bt(np.array([-1j*x/(2*np.pi)]))[0].real; r=[]
    for x in (2.0,5.0,12.0): hh=1e-3; g=[L(x+j*hh) for j in (-2,-1,0,1,2)]; r.append(((om**2+x*x)*(-g[0]+16*g[1]-30*g[2]+16*g[3]-g[4])/(12*hh*hh)+2*x*(g[0]-8*g[1]+8*g[3]-g[4])/(12*hh))/((c*c*x*x+om**2*M)*g[2])-1)
    R['5.6 (relative, differences)']=np.max(np.abs(r)); L0=(1-lam)/lam*(ws*psi(s)).sum(); h=1e-3; Rp=-(btr(h)-btr(-h)).imag[0]/(2*h); R['L(0)']=abs(btr(0.0)[0]-L0); print("T=%.1f lambda=%.8f M/c^2=%.4f R'(0)/S'(0)*lambda/(1-lambda)=%.4f > 1; errors: "%(T,lam,M/c**2,Rp/(2*np.pi*(ws*s*psi(s)).sum())*lam/(1-lam))+", ".join("%s %.0e"%(a,v) for a,v in R.items()))
