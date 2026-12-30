# Curated by Paata Ivanisvili
# Integrator's check of Proposition 11.1, Step 2 (paper/simon-one-critical-point):
# alpha_n = eps*(phi1(eps n) e^{-i w1 n} + phi2(eps n) e^{-i w2 n}), w* = 2 w1 - w2;
# claim: |b(e^{i(w*+eps*lam)})| = eps^2 |int beta(x) e^{i lam x} dx| + O(eps^3),
# beta = phi1^2 phi2/|1-e^{iD}|^2, D = w1-w2, plus phi1 phi2^2/|1-e^{iD}|^2 if 3D = 0 mod 2 pi.
import numpy as np
f1=lambda x: np.exp(-x*x); f2=lambda x: 0.8*np.exp(-(x-0.5)**2)
xg=np.linspace(-7,7,2801); dx=xg[1]-xg[0]
for name,w1,w2 in (("D=-pi/2 (0 and pi/2)",0.0,np.pi/2),("D=0.9",1.3,0.4),("D=2pi/3",2*np.pi/3,0.0)):
    D=w1-w2; third=abs(np.exp(3j*D)-1)<1e-12
    for lam in (0.0,0.7):
        beta=f1(xg)**2*f2(xg)/abs(1-np.exp(1j*D))**2+(f1(xg)*f2(xg)**2/abs(1-np.exp(1j*D))**2 if third else 0)
        lim=abs(np.sum(beta*np.exp(1j*lam*xg))*dx); out=[]
        for eps in (0.1,0.05,0.025,0.0125):
            n=np.arange(-int(7/eps),int(7/eps)+1)
            al=eps*(f1(eps*n)*np.exp(-1j*w1*n)+f2(eps*n)*np.exp(-1j*w2*n)); z=np.exp(1j*(2*w1-w2+eps*lam))
            b,a=0j,1+0j
            for al_n in al[::-1]:
                r=1/np.sqrt(1-abs(al_n)**2); b,a=r*(z*b+al_n*a), r*(np.conj(al_n)*z*b+a)
            out.append(abs(b)/eps**2)
        print(f"{name:22s} lambda={lam}: |b|/eps^2 for eps=0.1,0.05,0.025,0.0125: "+" ".join(f"{v:.4f}" for v in out)+f"   limit {lim:.4f}")
