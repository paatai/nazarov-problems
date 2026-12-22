# Curated by Paata Ivanisvili
# Constant in (R2) in the self-similar Gaussian limit (interior point, beta=0), 61 dyadic scales. Floating point, control only.
# Gaussian model (Brownian motion with drift), dyadic times t_j=2^j, x=X_t/sqrt t. alpha_j(x)= alive fraction given x.
# rule: kill if |x|<=w ("kill inside tube"), or alive only if |x|<=w ("tube").  drift eta/sqrt(t_j).
import numpy as np
h=0.02; x=np.arange(-14,14+h/2,h); phi=lambda z: np.exp(-z*z/2)/np.sqrt(2*np.pi)
Ker=np.exp(-(x[None,:]-x[:,None]/np.sqrt(2))**2)/np.sqrt(np.pi)*h     # Y given x_{j+1}=x : N(x/sqrt2,1/2)
Ker/=Ker.sum(1,keepdims=True)
eta=np.arange(-9,9.01,0.1); Phi=np.array([phi(x-e) for e in eta])*h
def run(kind,w,gam,J):
    al=np.ones_like(x); R=[]; res=[]
    keep=(np.abs(x)>w+1e-9)*1.0 if kind=="hole" else (np.abs(x)<=w+1e-9)*1.0
    for j in range(J+1):
        if j>0: al=Ker@al
        al=al*keep; R.append(Phi@al)
        rho=np.zeros_like(eta)
        for i in range(j+1): rho+=2.0**(-gam*i)*np.interp(eta*2**(-i/2),eta,R[j-i])
        rho+=2.0**(-gam*(j+1))/(1-2.0**-gam)
        E=np.minimum(1.0,1.0)*2.0**(-gam*j)
        M=rho+E
        near=np.abs(eta[:,None]-eta[None,:])<=2.0+1e-9; core=(np.abs(eta)<=5)
        rat=(M[:,None]/M[None,:])*near; rat=rat[np.ix_(core,core)]; res.append(round(float(rat.max()),2))
    return res,[round(float(R[k+1][len(eta)//2]/R[k][len(eta)//2]),4) for k in (J-2,J-1)]
for kind,w in (("hole",2.0),("hole",1.2),("tube",2.0),("tube",1.0)):
    for gam in (2.,3.):
        r,l=run(kind,w,gam,60); print(kind,w,"gamma",gam,"R_{j+1}/R_j at center",l,"2^-gamma",2**-gam," (R2) const at j=10,20,...,60:",r[10::10],flush=True)
