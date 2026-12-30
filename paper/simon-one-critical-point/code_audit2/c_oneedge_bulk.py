# Curated by Paata Ivanisvili
# Second paper audit N149 (paper III), Proposition 11.2, Step 1: eigenvalues of the block of J_x on the sites 1..Lam-2 (Dirichlet),
# i.e. only what the test functions of the proof see; and the quadratic form for the test function g(1+tau U) itself.
import numpy as np
from scipy.linalg import eigh_tridiagonal
print('   mu     eta     Lam*eta*mu   (-2-E_min)/(eta^2 mu^2/32)   #{E<-2-delta/3}   ratio #/(Lam eta mu)')
for mu,eta,K in ((0.2,0.1,500),(0.2,0.1,2000),(0.1,0.1,500),(0.1,0.1,2000),(0.1,0.02,1000),(0.05,0.0025,300)):
    Lam=int(K/(eta*mu))
    j=np.arange(0,2*Lam+2); x=eta*np.cos(mu*j)
    n=np.arange(1,Lam-1)
    q=x[2*n+1]; p=1+0.5*x[2*n]
    th=1-np.cos(mu); delta=eta**2*th**2/(8*mu**2)
    ev=eigh_tridiagonal(q,p[1:],eigvals_only=True,select='v',select_range=(-3,-2-delta/3))
    print(f'  {mu:5.3f} {eta:6.4f}  {K:8d}   {(-2-ev.min())/(eta**2*mu**2/32):8.4f}   {len(ev):6d}   {len(ev)/K:8.4f}')
print('test function g(1+tau U): (-<Ju,u>-2|u|^2)/(delta |u|^2) for tents of length C1/(eta mu)')
for mu,eta in ((0.1,0.01),(0.05,0.0025),(0.02,0.0004)):
    row=[]
    for C1 in (10,20,40,80,160):
        ell=int(np.ceil(C1/(eta*mu)))
        n=np.arange(1,ell+3)
        x=lambda j: eta*np.cos(mu*j)
        th=1-np.cos(mu); delta=eta**2*th**2/(8*mu**2); tau=1/(4*mu**2)
        U=0.5*(x(2*n)-2*x(2*n+1)+x(2*n+2))
        g=np.maximum(0,1-np.abs(n-(ell+3)/2)/(ell/2))
        v=g*(1+tau*U); u=(-1.0)**n*v
        Ju=x(2*n+1)*u; Ju[1:]+=(1+0.5*x(2*n[1:]))*u[:-1]; Ju[:-1]+=(1+0.5*x(2*n[1:]))*u[1:]
        row.append((-np.dot(Ju,u)-2*np.dot(u,u))/(delta*np.dot(u,u)))
    print(f'  mu={mu} eta={eta}: C1=10,20,40,80,160 ->',' '.join(f'{r:8.4f}' for r in row))
