"""Independent check of every number in Theorems 1, 2, 3 (exact integers where possible, mpmath otherwise)."""
from fractions import Fraction as F
from mpmath import mp, mpf, log, findroot, sqrt, exp

mp.dps = 40
L2, L3 = log(2), log(3)

def tau(ps, ls, q):
    """root tau of sum p_i^q lam_i^(-tau) = 1 (strictly increasing in tau)"""
    g = lambda t: sum(mpf(p)**q * mpf(l)**(-t) for p, l in zip(ps, ls)) - 1
    a, b = mpf(0), mpf(60)
    for _ in range(200):
        m = (a+b)/2
        if g(m) < 0: a = m
        else: b = m
    return (a+b)/2

print("=== Theorem 1 ===")
p = mpf(19)/40
D1 = tau([p, p, mpf(1)/20], [mpf(1)/3, mpf(1)/3, mpf(1)/4], 2)
Dc = L2/L3
print("D(mu) =", mp.nstr(D1, 12), " D(mu') =", mp.nstr(Dc, 12), " sum =", mp.nstr(D1+Dc, 12))
b = log(mpf(3200)/1083)/L3
print("bound beta_2(19/40) = log(3200/1083)/log 3 =", mp.nstr(b, 12))
print("exact: bound < 1      <=> 3200 < 3*1083        :", 3200 < 3*1083)
print("exact: bound < 0.987  <=> 3200^1000 < 3^987*1083^1000 :", 3200**1000 < 3**987*1083**1000)
print("exact: D(mu') > 0.63  <=> 2^100 > 3^63          :", 2**100 > 3**63)
print("exact: 3^0.7 < 2.16   <=> 3^7 < 2.16^10         :", F(3)**7 < F(216, 100)**10)
print("exact: 4^0.7 < 2.64   <=> 4^7 < 2.64^10         :", F(4)**7 < F(264, 100)**10)
print("exact: 2p^2*2.16+(1/20)^2*2.64 < 1 -> D(mu)>0.7 :", 2*F(19, 40)**2*F(216, 100)+F(1, 400)*F(264, 100) < 1)

print("\n q-version: limits as p->1/2 and one explicit p for several q")
for q in [mpf('1.01'), mpf('1.1'), mpf('1.5'), mpf(2), mpf(3), mpf(5), mpf(10), mpf(50)]:
    lim = (q*log(4)-log(2+2**q))/((q-1)*L3)
    beta = lambda p: (q*log(2/p)-log(2+2**q))/((q-1)*L3)
    k = 1
    while True:
        pp = mpf(1)/2-mpf(2)**(-k)/2
        Dq = tau([pp, pp, 1-2*pp], [mpf(1)/3, mpf(1)/3, mpf(1)/4], q)/(q-1)
        if beta(pp) < 1 and Dq+Dc > 1: break
        k += 1
    print("  q=%-6s lim beta_q=%s ; p=%s: beta_q=%s, D_q(mu)+D_q(mu')=%s" % (mp.nstr(q, 4), mp.nstr(lim, 8), mp.nstr(pp, 8), mp.nstr(beta(pp), 8), mp.nstr(Dq+Dc, 8)))

print("\n=== Theorem 2 ===")
s0 = 1-L2/(2*L3)
print("threshold s0 = 1 - log2/(2 log3) =", mp.nstr(s0, 12), "; 1 - 2*3^(-s0) =", mp.nstr(1-2*3**(-s0), 12), "; 1-2sqrt2/3 =", mp.nstr(1-2*sqrt(2)/3, 12))
print("critical c for this argument: c0 =", mp.nstr((1-2*sqrt(2)/3)**(1/s0), 12))
for c in [mpf(1)/100, mpf(1)/150, mpf(1)/1000, mpf(10)**-6]:
    s = findroot(lambda s: 2*3**(-s)+c**s-1, 0.65)
    print("  c=%s: s=%s, dimE+dimC=%s, bound 2s-1+log2/log3=%s" % (mp.nstr(c, 6), mp.nstr(s, 10), mp.nstr(s+Dc, 10), mp.nstr(2*s-1+Dc, 10)))
print("exact: s0 > 2/3 <=> 2^3 < 3^2 :", 2**3 < 3**2, "; 100^(-2/3) < 0.047 <=> 10^-4 < 0.047^3 :", F(1, 10**4) < F(47, 1000)**3,
      "; 2sqrt2/3 < 0.943 <=> 8 < 2.829^2 :", F(8) < F(2829, 1000)**2)

print("\n=== Theorem 3 ===")
sg = findroot(lambda s: mpf(16)**(-s)+mpf(36)**(-s)-1, 0.22)
D3 = tau([mpf(16)**(-sg)/2]*2+[mpf(36)**(-sg)/2]*2, [mpf(1)/16]*2+[mpf(1)/36]*2, 2)
Dp = L2/log(24)
drop = log(mpf(9)/8)/(2*log(24))
print("sigma =", mp.nstr(sg, 12), " 2 sigma =", mp.nstr(2*sg, 12), " D(mu) from the pressure equation =", mp.nstr(D3, 12))
print("D(mu') =", mp.nstr(Dp, 12), " sum =", mp.nstr(2*sg+Dp, 12), " drop =", mp.nstr(drop, 12), " bound =", mp.nstr(2*sg+Dp-drop, 12))
print("exact: 16*36 = 24^2 :", 16*36 == 24**2, "; sigma<1/4 since 1/2+1/sqrt6 =", mp.nstr(mpf(1)/2+1/sqrt(6), 8), "< 1; log2/log24<1/4 since 2^4<24:", 2**4 < 24)
# pinned renewal sequence Z_{2k} = E[(3/2)^{#{0<=i<2k: S_i=0}}; S_{2k}=0], exact rationals, two ways
from math import comb
N = 60
K = [F(0)]+[F(comb(2*k, k), (2*k-1)*4**k) for k in range(1, N+1)]     # first return probabilities
Z = [F(1)]
for k in range(1, N+1):
    Z.append(F(3, 2)*sum(K[j]*Z[k-j] for j in range(1, k+1)))
# direct dynamic programming on the walk
def Zdp(n):
    st = {0: F(1)}
    for i in range(n):
        new = {}
        for h, w in st.items():
            if h == 0: w = w*F(3, 2)
            for d in (-1, 1): new[h+d] = new.get(h+d, F(0))+w/2
        st = new
    return st.get(0, F(0))
print("Z_{2k} two ways agree (k<=20):", all(Zdp(2*k) == Z[k] for k in range(21)))
print("Z_{2k} >= (1/2)(9/8)^k for k<=%d:" % N, all(Z[k] >= F(1, 2)*F(9, 8)**k for k in range(N+1)))
print("Z_{2k}/(9/8)^k, k=1,2,5,20,60:", [float(Z[k]/F(9, 8)**k) for k in (1, 2, 5, 20, 60)])
