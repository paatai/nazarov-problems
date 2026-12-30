# Curated by Paata Ivanisvili
# T2: Fourier transform of alpha_l (CI, Section 3.2) by quadrature against -C_1 k_l/(s'-1), near s=n, kappa=2 (a small).
# Angular integral: q_l(t)=|S| (lam/2)_l/(d/2)_l rho^l 2F1(l+lam/2,(lam-d)/2+1;l+d/2;rho^2), rho=e^t<1, lam=s'-1; checked once by direct quadrature.
import mpmath as mp
mp.mp.dps=18
def ql(t,l,d,sp):
    lam=sp-1; S=2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2)
    if t>0: return mp.e**(-lam*t)*ql(-t,l,d,sp)
    r=mp.e**t; return S*mp.rf(lam/2,l)/mp.rf(mp.mpf(d)/2,l)*r**l*mp.hyp2f1(l+lam/2,(lam-d)/2+1,l+mp.mpf(d)/2,r*r)
def direct(t,l,d,sp):
    lam=mp.mpf(d-2)/2; c=2*mp.pi**(mp.mpf(d-1)/2)/mp.gamma(mp.mpf(d-1)/2)
    return c*mp.quad(lambda th:(1+mp.e**(2*t)-2*mp.e**t*mp.cos(th))**((1-sp)/2)*mp.gegenbauer(l,lam,mp.cos(th))/mp.gegenbauer(l,lam,1)*mp.sin(th)**(d-2),[0,.5,mp.pi])
print("angular integral, direct / closed:",mp.nstr(direct(-.7,2,5,mp.mpf('3.94')),12),mp.nstr(ql(mp.mpf(-.7),2,5,mp.mpf('3.94')),12))
def kl(xi,l,d,s,kap):
    sg=s+kap/2; a=1-kap/2; i=mp.mpc(0,1)
    return mp.gamma((l+sg+i*xi)/2)*mp.gamma((l-a-i*xi)/2)/(mp.gamma((l+d-sg-i*xi)/2)*mp.gamma((l+d+a+i*xi)/2))
for d,s,kap,l,xi in ((4,2.05,1.8,0,0.05),(4,2.05,1.8,0,1.),(4,2.05,1.8,1,1.),(5,3.1,1.6,0,.3),(5,2.02,1.92,2,.7),(6,4.1,1.7,0,.1),(7,4.05,1.88,1,2.)):
    s,kap,xi=map(mp.mpf,(str(s),str(kap),str(xi))); sp=s+kap; a=1-kap/2
    S=2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2) if l==0 else 0
    # int over t<0 and t>0; for t>0, l=0 the part -|S|e^{-at} is integrated exactly
    I=mp.quad(lambda t:(ql(t,l,d,sp)-S)*mp.e**(-(a+1j*xi)*t),[-60,-20,-6,-2,-.5,-.05,-.003,0])+mp.quad(lambda t:ql(t,l,d,sp)*mp.e**(-(a+1j*xi)*t),[0,.003,.05,.5,2,6,20,60])-S/(a+1j*xi)
    C1=mp.pi**(mp.mpf(d)/2)*mp.gamma((d+1-sp)/2)/mp.gamma((sp-1)/2)
    print(f"d={d} s={mp.nstr(s,4)} kappa={mp.nstr(kap,4)} l={l} xi={mp.nstr(xi,3)}: quadrature {mp.nstr(I,8)}, C_1 k_l {mp.nstr(C1*kl(xi,l,d,s,kap),8)}")
