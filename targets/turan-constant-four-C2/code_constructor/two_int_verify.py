# Curated by Paata Ivanisvili
# Verification for unions of two intervals E = [a,b] u [c,1], base point 0, |E| = delta in [3/4,0.87], beta = |E_+|/delta, g' = gap/(1-delta).
# On every box all quantities are bounded by their values at corners (they are monotone in each variable, see the text), so only finitely many
# values of elementary functions are needed; required margin 1e-3 (rounding errors of double precision are < 1e-12).
import numpy as np
phi=lambda r:2*np.log((1+np.sqrt(1-r))/np.sqrt(r))         # = arccosh(2/r-1), decreasing in r
ND,NB,NG=120,500,500; mn=9.
for i in range(ND):
    d0=.75+.12*i/ND; d1=.75+.12*(i+1)/ND; b0=np.arange(NB)/NB; b1=b0+1/NB; g0=np.arange(NG)/NG; g1=g0+1/NG
    B0,Gl=np.meshgrid(b0,g0,indexing='ij'); B1,Gh=np.meshgrid(b1,g1,indexing='ij')
    T1=np.log(4/d1)
    with np.errstate(all='ignore'):
        rho=np.minimum(d0*(1-B1)/(1-d0*B1-(1-d0)*Gl),1); D1=np.where(rho>0,T1-phi(rho),-9.)       # discard E_+
        D2=np.where(B0>0,T1-phi(np.where(B0>0,d0*B0,1.)),-9.)                                        # discard E_-
        a=(1-d1)*(1-Gh); X=d0*B0/(1-d0*B0)*a/(1-a); w=1-2/np.pi*np.arcsin(np.sqrt(X)); u=2*Gh*(1-d0)/d0; c=np.log(1+u+np.sqrt(u*(u+2)))
        LS=np.log(4)-2*np.log(1+np.sqrt(1-d0))-w*c                                                    # leak and sweep
    M=np.maximum(np.maximum(D1,D2),LS); mn=min(mn,M.min())
print("smallest guaranteed margin log(4/delta)-bound over all boxes: %.5f"%mn)
d=.87; print("delta=.87: arccosh(2/d-1)=%.6f < sigma=%.6f"%(phi(d),np.log(4)-2*np.log(1+np.sqrt(1-d))))
