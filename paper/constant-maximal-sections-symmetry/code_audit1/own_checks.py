# Curated by Paata Ivanisvili. Independent checks for the paper audit of constant-maximal-sections-symmetry (floating point only).
import numpy as np
from scipy.special import ellipk, ellipe
from scipy.integrate import quad
rng=np.random.default_rng(5); r2,r6=np.sqrt(2),np.sqrt(6)
q=np.array([1,0,-1])/r2; qp=np.array([-1,2,-1])/r6; X=lambda t:np.cos(t)*q+np.sin(t)*qp
# (1) Monte Carlo over SU(3) and SO(3): E|<x(theta), g u_eps>| and P(X>tau)
def haar(n,cplx):
    Z=rng.normal(size=(n,3,3))+(1j*rng.normal(size=(n,3,3)) if cplx else 0); Q,R=np.linalg.qr(Z)
    d=np.einsum('nii->ni',R); return Q*(d/np.abs(d))[:,None,:]     # Haar on U(3) or O(3); phases do not matter for g x g*
def samp(n,cplx,x,u):
    g=haar(n,cplx); return np.einsum('i,nij,j->n',x,np.abs(g)**2 if cplx else g**2,u)
n=2_000_000
for cplx in (True,False):
    for th,ep,tau in ((0.3,0.1,0.0),(-0.2,0.05,0.1)):
        v=samp(n,cplx,X(th),X(ep)); m=np.mean(np.abs(v)); p=np.mean(v>tau)
        if cplx:
            c3=np.cos(3*th)*np.cos(3*ep); f=(-3+8*np.cos(2*th)*np.cos(2*ep)+2*np.cos(4*th)*np.cos(4*ep))/(24*c3)
            P=2/(3*c3)*sum(s*max(np.cos(a)-tau,0)**3 for s,a in ((1,th-ep),(-1,th-np.pi/3+ep),(-1,th+np.pi/3+ep)))
            print("SU(3) th=%.1f eps=%.2f: E|X| MC %.4f formula %.4f | P(X>%.1f) MC %.4f formula %.4f"%(th,ep,m,f,tau,p,P))
        else:
            if ep==0.1: v0=samp(n,False,X(th),q); print("SO(3) th=%.1f: mu MC %.4f"%(th,np.mean(np.abs(v0))),end=" ")
# (2) SO(3): own formulas for A, Psi, mu, h (scipy uses the parameter m=k^2)
def F(t):
    x=X(t); w=np.sqrt(x[0]-x[2]); m=(x[1]-x[2])/w**2; m1=(x[0]-x[1])/w**2; K,E,K1,E1=ellipk(m),ellipe(m),ellipk(m1),ellipe(m1)
    Im,Ip=2*K/w,2*K1/w; Jm=r6*(x[2]*Im+2*w*(K-E)); Jp=r6*(x[0]*Ip-2*w*(K1-E1)); C0=r2/(2*np.pi**2)
    return C0*Ip*Im, -C0/2*(Jp*Im+Ip*Jm), C0/3*(Ip*Im-Jp*Jm)
print("formula mu(0.3)=%.4f"%F(0.3)[2])
def quot(t,tp):                      # cD/b^2 with D from h and its exact derivative
    A,Ps,mu=F(t); s,c=np.sin(3*t),np.cos(3*t); al=tp-t; Ap=(s*A+Ps)/c; h=A-2*mu; hp=-Ap/3+2*s/c*mu; Ax=F(tp); hx=Ax[0]-2*Ax[2]
    cc=np.cos(al)*A-np.sin(al)*Ap; b=-1.5*np.sin(al)*mu/c; D=hx-np.cos(al)*h-np.sin(al)*hp; return cc*D/b**2, cc
best=9; mc=9
for t in np.linspace(-np.pi/6+1e-4,np.pi/6-1e-4,121):
    for tp in np.linspace(-np.pi/6+1e-4,np.pi/6-1e-4,121):
        if abs(tp-t)<1e-3: continue
        r,cc=quot(t,tp); mc=min(mc,cc)
        if r<best: best,arg=r,(t,tp)
print("min cD/b^2 on the grid: %.4f at theta=%.4f theta'=%.4f; min c %.3f"%(best,*arg,mc))
# (3) margin of (9.10): min over (kappa,a) of max_i LHS_i/RHS, kappa>=0.02; and J_i mu_0 <= J (numerical integral)
mu0=2/(np.sqrt(3)*np.pi); mg=9; bad=0
for k in np.concatenate([np.linspace(.02,.05,16),np.linspace(.05,np.pi/6-1e-6,40)]):
    t=np.pi/6-k; A,Ps,mu=F(t); B=-Ps
    for a in np.linspace(1e-3,np.pi/3-k-1e-6,60):
        L=np.log(1+a/k); T=a-2*k*L+k*a/(k+a); s,co=np.sin(a),np.cos(a)
        J=[(s/k-L*co-(s-a*co)/(k+a)-s/2*T)/9+5/18*(1-co), np.sqrt(3)/2*(1-co), np.cos(k+a)/np.sin(3*(k+a))**2*(1-co) if k+a<=np.pi/6 else -9]
        Nc=A*np.sin(3*k+a)-B*s; mg=min(mg,max(2*mu0*j*Nc*np.sin(3*k)/(mu**2*s**2) for j in J))
        if rng.random()<.03:
            I=quad(lambda x:np.sin(k+a-x)*F(np.pi/6-x)[2]/np.sin(3*x)**2,k,k+a,limit=200)[0]; bad+=max(mu0*j for j in J)>I*(1+1e-9)
print("min of max_i LHS/RHS in (9.10): %.4f (claim >= 1.035); violations of mu_0 J_i <= J: %d"%(mg,bad))
