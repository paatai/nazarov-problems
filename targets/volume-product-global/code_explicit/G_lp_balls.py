# Curated by Paata Ivanisvili
"""Floating point tests of the candidate inequality (G) of NOTE_explicit.md for the balls of l_p^n (Monte Carlo over u ~ r, one-dimensional Fourier integrals for the sections)."""
# test of (G): E_r[ Delta_S a ] <= (n-1) E_r[ a (1-rho/h) ],  u ~ r dsigma, r = rho^{n-1}/E
import numpy as np
rng=np.random.default_rng(3)
def lp_test(n,p,N=1500):
    # K = l_p^n unit ball, x with density exp(-|x|_p^p)
    q=np.inf if p==1 else p/(p-1)
    # sample generalized gaussian
    g=rng.gamma(1/p,1,(N,n))**(1/p)*rng.choice([-1,1],(N,n))
    R=np.linalg.norm(g,axis=1); w=1/R; w/=w.sum(); u=g/R[:,None]
    rho=(np.abs(u)**p).sum(1)**(-1/p)
    h=np.abs(u).max(1) if p==1 else (np.abs(u)**q).sum(1)**(1/q)
    # one-dim cf chi(s)=E cos(s X), X density c exp(-|x|^p); chi''=-E X^2 cos(sX)
    x=np.linspace(-1,1,4001)*(40 if p==1 else (45**(1/p)))
    dx=x[1]-x[0]; dens=np.exp(-np.abs(x)**p); dens/=dens.sum()*dx
    s=np.linspace(0,60,3001)
    if p==1:
        chi=1/(1+s**2); chi2=(6*s**2-2)/(1+s**2)**3
    else:
        C=np.cos(np.outer(s,x)); chi=C@dens*dx; chi2=-(C@(dens*x*x))*dx
    T=np.concatenate([np.linspace(0,12,241),np.linspace(12.1,60,200)])
    tw=np.zeros_like(T); tw[1:]+=np.diff(T)/2; tw[:-1]+=np.diff(T)/2
    A=np.zeros(N); L=np.zeros(N)
    for i in range(N):
        arg=np.abs(np.outer(T,u[i]))
        c=np.interp(arg,s,chi); c2=np.interp(arg,s,chi2)
        P=c.prod(1)
        A[i]=(tw*P).sum()/np.pi
        with np.errstate(divide='ignore',invalid='ignore'):
            tot=0
            for j in range(n):
                Pj=np.delete(c,j,1).prod(1); tot=tot+c2[:,j]*Pj
        L[i]=(tw*T*T*tot).sum()/np.pi
    lap=L+(n-3)*A
    Aav=(w*A).sum()
    lhs=(w*lap).sum()/Aav; rhs=(n-1)*(w*A*(1-rho/h)).sum()/Aav
    err=np.sqrt(((w*(lap-rhs/(n-1)*0-lhs*A))**2).sum())/Aav
    return lhs,rhs,err
for n in (3,4,6,8,12):
    for p in (1,1.3,2,3,6,20):
        l,r,e=lp_test(n,p)
        print("n=%d p=%.1f: E_r[Lap a]/E_r a = %.3f (+-%.3f)   (n-1)E_r[a(1-rho/h)]/E_r a = %.3f"%(n,p,l,e,r),flush=True)
