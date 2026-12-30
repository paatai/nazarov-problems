# Curated by Paata Ivanisvili
# N213, integrator: test of the printed formulas (Propositions 3.1 and 3.4, first derivative in Prop. 3.1, inequality (4.1)) of
# paper/heat-smoothing-iterated-averages in dimension one, m = 2, example (B), against finite differences of log F.
import numpy as np
from numpy.polynomial import hermite_e as He
N=44; z,wt=He.hermegauss(N); wt=wt/wt.sum()
from math import factorial
def setup(coef,T0,ell,rho,r,s):
    # u = P_s f, f = sum coef[k] He_k ; returns value functions
    m=len(rho)-1; k=np.arange(len(coef)); u=coef*np.exp(-k*s)
    p=lambda c:He.herme2poly(c); U=np.polynomial.Polynomial(p(u)); U1=U.deriv(); U2=U1.deriv()
    def P(poly,T): # Ornstein-Uhlenbeck on polynomials
        c=He.poly2herme(poly.coef); return np.polynomial.Polynomial(He.herme2poly(c*np.exp(-T*np.arange(len(c)))))
    T=T0+ell*s; K0=P(U*U,T); J=P(U1*U1,T); J2=P(U2*U2+U1*U1,T)
    e=[1]+[np.exp(-rho[j]*s) for j in range(1,m+1)]; sg=[0]+[np.sqrt(1-e[j]**2) for j in range(1,m+1)]
    x2=z[:,None,None]; x1=e[2]*x2+sg[2]*z[None,:,None]; x0=e[1]*x1+sg[1]*z[None,None,:]
    w0,w1,w2=wt[None,None,:],wt[None,:,None],wt[:,None,None]
    k0=K0(x0); h0=k0**r; d0=K0.deriv()(x0)/k0; dd0=K0.deriv(2)(x0)/k0-d0**2
    k1=(w0*h0).sum(2,keepdims=True); q0=w0*h0/k1
    E1=lambda f:(q0*f).sum(2,keepdims=True)
    d1=e[1]*E1(r*d0); dd1=e[1]**2*E1(r*dd0+r*r*d0**2)-d1**2
    h1=k1**r; k2=(w1*h1).sum(1,keepdims=True); q1=w1*h1/k2
    E2=lambda f:(q1*(E1(f) if f.shape[2]>1 else f)).sum(1,keepdims=True)
    d2=e[2]*E2(r*d1); dd2=e[2]**2*E2(r*dd1+r*r*d1**2)-d2**2
    F=(w2*k2**r).sum(); q2=w2*k2**r/F
    E=lambda f:float((q2*(E2(f) if f.shape[1]>1 or f.shape[2]>1 else f)).sum())
    return dict(F=F,x=[x0,x1,x2],xi=[d0,d1,d2],S=[dd0,dd1,dd2],e=e,E=E,E1=E1,E2=E2,th=J(x0)/k0,n2=J2(x0)/k0,K0=K0,J=J)
def rhs(coef,T0,ell,lam,r,s):
    m=2; rho=[(1+ell)*lam**j for j in range(3)]; D=setup(coef,T0,ell,rho,r,s); a=r-1
    x,xi,S,e,E,E1,E2=[D[k] for k in('x','xi','S','e','E','E1','E2')]
    el=lambda i,l:np.prod([e[k] for k in range(min(i,l)+1,max(i,l)+1)]) if i!=l else 1.
    ip=lambda A,B,k,G:sum(el(i,l)**k*A[i]*B[l]*G[i]*G[l] for i in range(3) for l in range(3) if A[i]!=0 and B[l]!=0)
    G={1:xi,2:S}; tau=np.cumsum(rho); taum=[0,tau[0],tau[1]]
    om=[0]*3; oh=[0]*3
    for j in range(3): om[j]=(1-a)*rho[j]+oh[j]; 
    # sequential recursion
    oh[0]=0; om[0]=(1-a)*rho[0]
    for j in range(2): oh[j+1]=om[j]/r-a*tau[j]; om[j+1]=(1-a)*rho[j+1]+oh[j+1]
    unit=lambda j:[1. if i==j else 0. for i in range(3)]; phi=lambda j:[a if i>j else 0. for i in range(3)]
    comb=lambda *t:[sum(c*v[i] for c,v in t) for i in range(3)]
    Psi=[comb((om[j],unit(j)),(-tau[j],phi(j))) for j in range(3)]; Ph=[comb((oh[j],unit(j)),(-taum[j],phi(j))) for j in range(3)]
    psi=[comb((1-a,unit(j)),(-1,phi(j))) for j in range(3)]; v=[comb((r,unit(j)),(1,phi(j))) for j in range(3)]
    Lw=[S[j]-x[j]*xi[j] for j in range(3)]; dop=lambda A,j:sum(A[i]*Lw[i] for i in range(3) if A[i]!=0)+ip(A,v[j],1,G[1])
    nu=[Lw[j]+xi[j]**2 for j in range(3)]; th=D['th']
    ka=[rho[0]*nu[0]-2*th]; ka.append(rho[1]*nu[1]+r*E1(ka[0])); ka.append(rho[2]*nu[2]+r*E2(ka[1]))
    Gj=[dop(Psi[j],j) for j in range(3)]; Z=[r*ka[j]-Gj[j] for j in range(3)]
    one=np.ones_like(x[0]); b1=sum(r**(3-j)*rho[j]*E(nu[j]) for j in range(3))-2*r**3*E(th)
    var=E(Z[2]**2)-E(Z[2])**2+r*(E(Z[1]**2)-E(E2(Z[1])**2))+r*r*(E(Z[0]**2)-E(E1(Z[0])**2))
    tot=0
    for j in range(3):
        for k in(1,2):
            A=comb((rho[j]**2,psi[j]),(2*rho[j],Ph[j])); B=comb((2*a,unit(j)),(1,phi(j)))
            if any(A): tot+=r**(2-j)*E(ip(A,B,k,G[k])*1.)
            if any(Ph[j]): tot+=r**(2-j)*a*E(ip(Ph[j],Ph[j],k,G[k])*1.)
    for i in range(2):
        cm=(E1 if i==0 else E2)(S[i])
        for l in range(i+1,3): tot+=r**(2-i)*a*(om[i]/r)**2*el(i+1,l)**2*E(S[l]*(S[i+1]-r*e[i+1]**2*cm))
    return b1,var+tot+4*r**3*E(D['n2']-th**2),tot,var
logF=lambda c,T0,ell,lam,r,s:np.log(setup(c,T0,ell,[(1+ell)*lam**j for j in range(3)],r,s)['F'])
for c,T0,ell,lam,r,s in [(np.array([0,.3,1,.4]),.5,1.2,1.7,1.5,.21),(np.array([0,0,1,-.6]),.8,.7,2.3,1.7,.15),(np.array([0,1.,.5]),.4,1.5,.6,1.3,.3)]:
    H=1e-3; f=[logF(c,T0,ell,lam,r,s+i*H) for i in(-2,-1,0,1,2)]
    fd1=(f[0]-8*f[1]+8*f[3]-f[4])/(12*H); fd2=(-f[0]+16*f[1]-30*f[2]+16*f[3]-f[4])/(12*H*H); b1,b2,tot,var=rhs(c,T0,ell,lam,r,s)
    print(f"(log F)': {fd1:.8f} {b1:.8f}   (log F)'': {fd2:.6f} {b2:.6f}   form {tot:.4f} variances {var:.4f}")
