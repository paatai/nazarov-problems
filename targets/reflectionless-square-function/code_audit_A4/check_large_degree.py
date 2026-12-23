# Curated by Paata Ivanisvili
# Audit of constructor_A5.md, Section 4.2 ("null planes and positivity exclude each other") and of errata_A.md, item 1. Own code, evidence only.
# Null parts built from Psi(p,u) = p^{b-2 sigma} u^{-b}: for l >= 1 the multiplier is (1/2 pi) Re A_{b,l}(sigma + i xi),
#   A_{b,l}(w) = C_b G((l+w)/2) G((l+b-w)/2) / [G((l+d-w)/2) G((l+d-b+w)/2)]  (b=s+kappa-1 is the null part of [A]).
# Question: how does M_l(xi) depend on xi for large l?  For all these null parts the dependence on xi is of relative size l^{-2}.
# So M_l(xi) = l^{s+kappa-d-3} (beta xi^2 + gamma_l + o(1)) with a fixed beta > 0; then M_l(0) = 0 and M_l(i tau) = 0 cannot both hold for large l.
# (Null parts whose singularity at y=z is not isotropic, e.g. E = r^{e-2}(p-q)^2, change beta; for them nothing is excluded by this argument.)
from mpmath import mp, mpf, gamma, pi, re, im, mpc
mp.dps=40
d,s,k=3,mpf('1.4'),mpf('1.5'); sg=s+k/2; tau=sg-2; sp=s+k
def kl(l,x): x=mpc(x); return gamma((l+sg+1j*x)/2)*gamma((l-1+k/2-1j*x)/2)/(gamma((l+d-sg-1j*x)/2)*gamma((l+d+1-k/2+1j*x)/2))
def beta_A(l,x):  # xi Im k_l(xi), continued analytically: Im k = (k(xi)-k(-xi))/(2i)
    return x*(kl(l,x)-kl(l,-x))/2j
def nul(l,x,b):   # even in xi
    f=lambda w: gamma((l+w)/2)*gamma((l+b-w)/2)/(gamma((l+d-w)/2)*gamma((l+d-b+w)/2))
    return (f(sg+1j*x)+f(sg-1j*x))/2
print("d=3 s=1.4 kappa=1.5 tau=0.15;  l:  M^A_l(1) l^{d+3-s-k},  M^A_l(i tau)/(-tau^2 M^A_l(1)),  [null b](1)/[null b](0)-1 times l^2 for b=1.7, 1.2, 0.4")
for l in (2,6,20,60,200,600):
    a1=beta_A(l,mpf(1)); at=beta_A(l,1j*tau)
    print("%4d  %.5f  %.5f   %s"%(l,re(a1)*mpf(l)**(d+3-sp),re(at)/(-tau**2*re(a1)),"  ".join("%.4f"%(re(nul(l,mpf(1),mpf(b))/nul(l,mpf(0),mpf(b))-1)*l*l) for b in ('1.7','1.2','0.4'))))
