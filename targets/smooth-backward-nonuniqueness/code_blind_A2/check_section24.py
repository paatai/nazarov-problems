# Curated by Paata Ivanisvili
# Theorem 5: the inequalities (2.7) (growth of the block solutions and adjoint solutions) and Lemma 3 (the gain),
# tested on a grid from the exact expressions.  Evidence only.
import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'.')
import numpy as np
import check_theorem5_bounds as M
eps=M.eps
for Gam0 in (1e5,1e7):
    kb=12
    N0=Gam0/M.T(0.0)
    N,tk,tau,n,epsk,al,Gam=M.setup(N0,kb)
    Ly=M.Ly
    logc=np.zeros(kb+1)
    for k in range(kb):
        logc[k+1]=logc[k]+(-N[k]*tau[k]+n[k]*Ly)-n[k+1]*Ly
    D=logc+np.array([n[k]*Ly for k in range(kb+1)])
    def logs(w,k):
        t=M.tt(w); z=t-tk[k]
        lu=logc[k]-N[k]*z.real+n[k]*M.logabs_y(-np.pi/4+al[k]*z)
        lvm=-logc[k]+N[k]*z.real+n[k]*M.logabs_adj(al[k]*z,-1)
        lvp=-logc[k]+N[k]*z.real+n[k]*M.logabs_adj(al[k]*(t-tk[k+1]),1)
        return lu,lvm,lvp
    r1=-np.inf; r2=-np.inf; r3=-np.inf
    c=4e-5; d=1/250
    for m in range(0,11):
        for xi in np.linspace(-0.5,0.5,9):
            for y in (-c,0,c):
                w=complex(m+xi,y)
                for k in range(kb):
                    j=abs(k-m); eta=(j+1)*2**j
                    lu,lvm,lvp=logs(w,k)
                    for v in (lu-D[m],lvm+D[m],lvp+D[m]):
                        r1=max(r1,v/(eta*Gam[k]))
                lu,lvm,_=logs(w,m)
                L=[lu-D[m],lvm+D[m]]
                if m>0:
                    lu,_,lvp=logs(w,m-1); L+=[lu-D[m],lvp+D[m]]
                r2=max(r2,max(L)/(Gam[m]*(abs(xi)+c)))
        if m>0:
            for s in np.concatenate([-np.linspace(0.05,1.59,30),np.linspace(0.05,1.59,30)]):
                for y in (-0.099,-0.05,0,0.05,0.099):
                    # choose zeta directly
                    zeta=M.T(float(m))*d*(s+1j*y*abs(s))
                    z=tk[m]+zeta
                    if s<0:
                        X=logc[m]-logc[m-1]-N[m]*zeta.real+n[m]*M.logabs_y(-np.pi/4+al[m]*zeta)+N[m-1]*(z-tk[m-1]).real+n[m-1]*M.logabs_adj(al[m-1]*zeta,1)
                    else:
                        X=logc[m-1]-logc[m]-N[m-1]*(z-tk[m-1]).real+n[m-1]*M.logabs_y(np.pi/4+al[m-1]*zeta)+N[m]*zeta.real+n[m]*M.logabs_adj(al[m]*zeta,-1)
                    r3=max(r3,X/(eps*N[m]*abs(zeta.real)))
    print('Gamma_0=%.0e'%Gam0,' max exponent/(eta_j Gamma_k) = %.3f (claim <= 7);  near: %.3f (claim <= 2.05);  Lemma 3: max log X/(eps N |Re zeta|) = %.3f (claim <= -0.4)'%(r1,r2,r3))
print('ratios: Gam', Gam[1]/Gam[0], ' eps_k/eps max', epsk.max()/eps)
