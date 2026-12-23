# Curated by Paata Ivanisvili
# Constant in (R2) (windows of two standard deviations) in the self-similar Gaussian limit (interior point, beta=0), 61 dyadic scales.
# Rule: at every dyadic time stop if the normalized mean is within w standard deviations of the centre; one-sided start: also the whole left side is stopped at the first time.
# Floating point, control only.
import numpy as np
h=0.02; x=np.arange(-14,14+h/2,h); phi=lambda z: np.exp(-z*z/2)/np.sqrt(2*np.pi)
Ker=np.exp(-(x[None,:]-x[:,None]/np.sqrt(2))**2)/np.sqrt(np.pi)*h
Ker/=Ker.sum(1,keepdims=True)
eta=np.arange(-9,9.01,0.1); Phi=np.array([phi(x-e) for e in eta])*h
def run(w,gam,J,start):
    al=start(x)*1.0; R=[]; res=[]; keep=(np.abs(x)>w+1e-9)*1.0
    for j in range(J+1):
        if j>0: al=Ker@al
        al=al*keep; R.append(Phi@al)
        rho=np.zeros_like(eta)
        for i in range(j+1): rho+=2.0**(-gam*i)*np.interp(eta*2**(-i/2),eta,R[j-i])
        rho+=2.0**(-gam*(j+1))/(1-2.0**-gam)
        M=(1-2.0**-gam)*rho+2.0**(-gam*j)
        near=np.abs(eta[:,None]-eta[None,:])<=2.0+1e-9
        rat=(M[:,None]/M[None,:])*near; a,b=np.unravel_index(np.argmax(rat),rat.shape); res.append((round(float(rat.max()),2),round(float(eta[a]),1),round(float(eta[b]),1)))
    return res
for w in (1.2,2.0,3.0):
    for gam in (2.,3.):
        for nm,st in (("two-sided",lambda x:np.ones_like(x)),("one-sided",lambda x:(x>0)*1.0)):
            r=run(w,gam,60,st); print("w",w,"gamma",gam,nm,"(const,eta,eta') at j=2,4,8,16,32,48,60:",[r[k] for k in (2,4,8,16,32,48,60)]," max over j:",max(q[0] for q in r),flush=True)
