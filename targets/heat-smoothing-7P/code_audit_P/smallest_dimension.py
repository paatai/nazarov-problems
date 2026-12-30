# Curated by Paata Ivanisvili
"""L_m(alpha) = log(|binom(alpha,m/2)| m! m^{-m/2} (3-2/m)^{-alpha/2}) (Proposition C, u = S^2).  Smallest even m with L_m>0, and monotonicity afterwards.
Then the size of rho=e^{-s} up to which E f (P_s u)^alpha > rho^m ||u||^alpha for that m (exact sums, 60 digits)."""
import mpmath as mp
mp.mp.dps=60
def L(m,a): return mp.log(abs(mp.binomial(a,m//2)))+mp.log(mp.factorial(m))-mp.mpf(m)/2*mp.log(m)-a/2*mp.log(3-mp.mpf(2)/m)
def excess(m,a,rho):
    S=mp.fsum(mp.binomial(m,k)*(-1)**k*(m+rho**2*((m-2*k)**2-m))**a for k in range(m+1))/mp.mpf(2)**m
    return mp.log(abs(S))-a/2*mp.log(3*mp.mpf(m)**2-2*m)-m*mp.log(rho)
for p in ('2.01','2.1','2.5','3','4','6','10','20','100','1000','1000000'):
    a=1-2/mp.mpf(p); m=2
    while L(m,a)<=0: m+=2
    mono=all(L(j+2,a)>L(j,a) for j in range(m,1000,2))
    hi=max([mp.mpf(j)/200 for j in range(1,200) if excess(m,a,mp.mpf(j)/200)>0]+[0])
    print("p=%-8s smallest even m = %3d, exp(L_m) = %s, increasing up to m=1000: %s, violation at this m up to rho = %s"%(p,m,mp.nstr(mp.e**L(m,a),5),mono,mp.nstr(hi,3)))
