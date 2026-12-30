# Curated by Paata Ivanisvili
# Theorem 1.6(b): the exponent and both forces by quadrature; (9.3) and the entropy estimates for lattices.
import mpmath as mp
# (2) Theorem 1.6(b): solution and the zero of the force
for k,N in ((1,2),(1,3),(2,2),(3,2),(2,5)):
    f=lambda e: e*mp.gamma(.5-e)*mp.gamma(mp.mpf(k)/2)-(N-1)*mp.gamma(1-e)*mp.gamma(mp.mpf(k+1)/2)
    e=mp.findroot(f,(0.01,0.49),solver='anderson',tol=1e-20); print("k,N=",k,N," s=",mp.nstr(k+2*e,10))
s=1+2*mp.findroot(lambda e: e*mp.gamma(.5-e)*mp.gamma(.5)-mp.gamma(1-e),(0.01,0.49),solver='anderson',tol=1e-20)
# direct principal value on the line at x=1: PV int (1-y)|1-y|^{-s-1}|y|^{s-1} dy + int_{P'} 1/(1+y^2)^{(s+1)/2}|y|^{s-1} dy
g=lambda y: abs(y)**(s-1)
pv=mp.quad(lambda u:(g(1-u)-g(1+u))*u**(-s),[0,1e-6,.01,.5,1,2,10,1e3,1e6,mp.inf])
oth=2*mp.quad(lambda y:y**(s-1)*(1+y*y)**(-(s+1)/2),[0,1,10,1e3,1e6,mp.inf])
print("PV own plane, other plane, sum:",mp.nstr(pv,10),mp.nstr(oth,10),mp.nstr(pv+oth,5))
import numpy as np, mpmath as mp
from scipy import integrate, special
# (A) Theorem 1.6(b), k=2: PV over the own plane at x=e1 in R^2 of (x-y)_1|x-y|^{-s-1}|y|^{s-2}
def own2(s):
    # polar coordinates around x: y=x-u, u=r(cos t, sin t): int_0^inf r^{-s} r dr int_0^{2pi} cos t |x-u|^{s-2} dt ; odd leading term cancels in the angular integral
    def ang(r):
        f=lambda t: np.cos(t)*(1-2*r*np.cos(t)+r*r)**((s-2)/2); return 2*integrate.quad(f,0,np.pi,limit=400,points=[0.0,1e-3,1e-2,.1])[0]
    I=0
    for a,b in ((1e-7,1e-3),(1e-3,.1),(.1,.9),(.9,1),(1,1.1),(1.1,10),(10,1e3),(1e3,1e6)): I+=integrate.quad(lambda q: ang(np.exp(q))*np.exp(q*(2-s)),np.log(a),np.log(b),limit=400)[0]
    # tail r>1e6: ang ~ -(s-2) pi r^{s-3}: integral of r^{1-s} * that = -(s-2)pi r^{-2}
    return I
oth=lambda s,k: 2*np.pi**(k/2)/special.gamma(k/2)*0.5*special.beta(s/2,.5)
s=2.55055392; print("k=2,N=2: own %.6f other %.6f; formula own %.6f"%(own2(s),oth(s,2),-((s-2)/2)*np.pi**1.5*special.gamma(.5-(s-2)/2)*special.gamma(s/2)/(special.gamma(1-(s-2)/2)*special.gamma(1.5)*special.gamma((s+1)/2))))
s=2.3; print("k=2, s=2.3 (check of the own-plane formula): %.6f vs %.6f"%(own2(s),-((s-2)/2)*np.pi**1.5*special.gamma(.5-(s-2)/2)*special.gamma(s/2)/(special.gamma(1-(s-2)/2)*special.gamma(1.5)*special.gamma((s+1)/2))))
# (B) (9.3) for the lattice alpha Z, a=1 (invariant)
for al in (.7,1.5,2.5,4):
    y=al*np.arange(-60,61); lhs=np.sqrt(np.pi/2)*((1-y**2)*np.exp(-y**2/2)).sum()
    W=lambda x: np.exp(-(x-y)**2).sum(); dW=lambda x: (-2*(x-y)*np.exp(-(x-y)**2)).sum()
    rhs=integrate.quad(lambda x: np.exp(-x*x)*dW(x)**2/W(x),-12,12,limit=2000,points=list(np.arange(-6,6.1,.5)))[0]
    print("(9.3), lattice %.1f Z: %.10f %.10f"%(al,lhs,rhs), " s1=",round(((y**2)*np.exp(-y**2/2)).sum()/np.exp(-y**2/2).sum(),6))
# (C) Entropy bounds on a lattice alpha Z: sum_{n<=N} I_n <= log e(N)/e(1); n I_n -> 1/2
al=2.5; M=4000; y=al*np.arange(-M,M+1); p1=np.exp(-y**2/2); p1/=p1.sum(); F=np.fft.fft(np.fft.ifftshift(p1)); H=[]; 
pn=[None,p1]
for n in range(2,201): pn.append(np.maximum(np.fft.fftshift(np.fft.ifft(F**n).real),1e-300))
ent=[-(p*np.log(np.maximum(p,1e-300)))[p>1e-18].sum() for p in pn[1:]]
e=lambda r: np.exp(-y**2/(2*r)).sum()
I=np.diff(ent); print("lattice: sum I_n (n<=200)=%.5f  log e(200)/e(1)=%.5f ; n I_n at n=200: %.4f ; s1=%.4f"%(I.sum(),np.log(e(200)/e(1)),200*I[-1],(y**2*p1).sum()))
