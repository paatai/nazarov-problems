# Remark 7.3(c) for n = 3: log rho_K = eps * P_4(cos phi).  Quotient D(IK)/D(K,(IK)^o) -> 6/((n+3)(n+4)) = 1/7.  Gauss-Legendre in t = cos phi.
import numpy as np
from numpy.polynomial import legendre as L
n=3; t,w=L.leggauss(400); w=w/2; s=np.sqrt(1-t*t)
def val(c,x): return L.legval(x,c)
def proj(f,K=40): return np.array([(2*k+1)*np.sum(w*f*L.legval(t,np.eye(K+1)[k])) for k in range(K+1)])
for eps in (1e-2,3e-3,1e-3):
    c4=np.eye(5)[4]; lr=eps*val(c4,t); dlr=eps*val(L.legder(c4),t)*(-s); rho=np.exp(lr); drho=rho*dlr
    a=proj(rho**2); mu=np.array([L.legval(0.0,np.eye(41)[k]) if k%2==0 else 0 for k in range(41)]); g=a*mu   # A_K/pi = sum mu_k (rho^2)_k
    G=val(g,t); G1=val(L.legder(g),t); G2=val(L.legder(g,2),t)
    h=1/G; ht=-G1/G**2; htt=2*G1**2/G**3-G2/G**2                 # derivatives in t
    hp=-s*ht; hpp=s*s*htt-t*ht                                    # derivatives in phi
    volM=np.sum(w*h*(hpp+h)*(h-t*ht)); volIK=np.sum(w*G**3)       # |M|/kappa_3, |M^o|/kappa_3
    DIK=-np.log(volM*volIK)
    # V_1(K,M): h_M(rho u - grad rho) rho ; vector in the (u,e_phi) plane
    r1=rho; r2=-drho; R=np.hypot(r1,r2); ang=np.arctan2(r2,r1); ph=np.arccos(t)+ang; hM=1/val(g,np.cos(ph))
    V1=np.sum(w*R*hM*rho); volK=np.sum(w*rho**3)
    DKM=np.log(V1**3/(volK**2*volM))
    print(eps,DIK,DKM,'quotient',DIK/DKM,' 1/7 =',1/7)
