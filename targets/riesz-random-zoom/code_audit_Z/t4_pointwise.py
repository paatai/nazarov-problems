# Curated by Paata Ivanisvili
# T4: pointwise lower bound Q_x(rho) >= c for x in B(0,1) (replacement for Lemmas 6 and 7). For psi in C_c^inf with int psi = 0,
# psi = phi - phi(.-4), one has (int psi dh)^2 <= M*int beta_0 |h^|^2 with M = (2pi)^{-2} int |psi^|^2/beta_0. M must stay bounded on K.
import numpy as np, math
from scipy.special import loggamma as lg, gammaln
def beta0(xi,d,s,k):
    a=1-k/2; sg=s+k/2; sp=s+k; e=1j*xi/2
    L=lg(sg/2+e)+lg(-a/2-e+0j)-lg((d-sg)/2-e)-lg((d+a)/2+e)
    C=np.pi**(d/2-1)*np.exp(gammaln((d+1-sp)/2)-gammaln((sp-1)/2))/(2*(sp-1))
    return C*xi*np.exp(L.real)*np.sin(L.imag)
b=lambda u: np.where(u>0,np.exp(-1/np.maximum(u,1e-12)),0.)
st=lambda u: b(u)/(b(u)+b(1-u))
t=np.linspace(-3,7,20001); dt=t[1]-t[0]
phi=lambda t: st((t+math.log(8))/math.log(2))*st((math.log(6)-t)/math.log(2))   # 1 on [log 1/4, log 3], 0 for t<log 1/8, t>log 6
psi=phi(t)-phi(t-4)
xi=np.exp(np.linspace(math.log(1e-4),math.log(60),1500)); w=np.gradient(xi)
F=np.array([np.sum(psi*np.exp(-1j*x*t))*dt for x in xi])
S=lambda d: 2*np.pi**(d/2)/math.gamma(d/2)
print("smallest t with phi(t-4)>0:",round(4-math.log(8),3)," largest log|z-x|:",round(math.log(3),3)," int psi =",f"{np.sum(psi)*dt:.1e}")
for n,d in ((2,4),(2,6),(3,5),(4,7),(5,8),(9,11)):
    out=[]
    for ds,eps in ((1e-3,1e-3),(1e-2,1e-2),(.05,.05),(.1,.1),(.25,.25),(.25,.02)):
        s=n+ds; a=ds+eps; k=2-2*a                       # a=1-kappa/2=s-n+eps; the text uses eps=s-n
        M=2*np.sum(abs(F)**2/beta0(xi,d,s,k)*w)/(2*np.pi)**2
        low=(4.**(-0)*3.**(-(s+k/2))*(.5-4.**(-s)))**2/M/S(d)   # Q_x >= int beta_0 |h_00|^2, |h^|^2=|S||h_00|^2
        out.append(f"{M:.3g}/{low:.2g}")
    print((n,d),"M / lower bound for Q_x, (s-n, a) = (.001,.002),(.01,.02),(.05,.1),(.1,.2),(.25,.5),(.25,.27):",*out)
