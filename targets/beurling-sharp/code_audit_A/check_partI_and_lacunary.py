# Curated by Paata Ivanisvili
# Hostile audit A. (1) Section 3 of the audit: derivative bounds and Bang sums for sequences with (R): 2 n0^j + sum 2 N_{i+1}^j e^{-s_i} <= 3 N(2aj)^j,
#   a = 4 log A, and prod_{i<=j} B(i) >= B(j)^j (A e^alpha)^{-j}, alpha = log_2 A, B(t) = N(2at); S(2aJ) <= 4a(2 + sum_{j=2}^{J-1} 1/B(j)).
# (2) Section 6 of the audit: the factor T of Lemma T (Fejer kernel inside a binomial tail).
import math
from mpmath import mp, mpf, sin, pi, exp, binomial
def seqs():
    yield "beta n", 2, 10, lambda s, n0: max(n0, math.ceil(s/0.5)), lambda n: 0.5*n
    yield "beta n, beta=.05", 2, 100, lambda s, n0: max(n0, math.ceil(s/0.05)), lambda n: 0.05*n
    def Nlog(s, n0):
        n = n0
        lo, hi = n0, n0
        while hi/math.log(hi) < s: hi *= 2
        while lo < hi:
            m = (lo+hi)//2
            if m/math.log(m) >= s: hi = m
            else: lo = m+1
        return lo
    yield "n/log n", 3, 40, Nlog, lambda n: n/math.log(n)
    yield "7 sqrt n", 4, 3, lambda s, n0: max(n0, math.ceil((s/7)**2-1e-9)), lambda n: 7*math.sqrt(n)
    yield "infinity", 2, 10, lambda s, n0: n0, lambda n: float('inf')
for name, A, n0, N, lam in seqs():
    assert all(N(2*s, n0) <= A*N(s, n0) for s in [5*1.1**i for i in range(150)]), name
    a = 4*math.log(A); al = math.log2(A); worst = -1e9; worst2 = 1e9
    for j in range(1, 200):
        terms = [math.log(2)+j*math.log(n0)]+[math.log(2)+j*math.log(N(5*2**(i+1), n0))-5*2**i for i in range(0, 40)]
        M = max(terms); lhs = M+math.log(sum(math.exp(t-M) for t in terms))
        worst = max(worst, lhs-(math.log(3)+j*math.log(N(2*a*j, n0))))
        worst2 = min(worst2, sum(math.log(N(2*a*i, n0)) for i in range(1, j+1))-j*math.log(N(2*a*j, n0))+j*(math.log(A)+al))
    J = 60; L = 2*a*J
    S = sum(min(lam(n), L, n)/n**2 for n in range(n0, 400000))+min(L, lam(400000))/400000
    R = 4*a*(2+sum(1/N(2*a*j, n0) for j in range(2, J)))
    print("%-18s A=%d: max log(lhs/rhs) derivatives %.3f (<=0); min log(prod/..) %.3f (>=0); S(2aJ)=%.3f <= %.3f" % (name, A, worst, worst2, S, R))
mp.dps = 80
def T(x, M, d):
    K = mpf(1) if x == 0 else (sin((M+1)*x/2)/((M+1)*sin(x/2)))**2
    q = 1-K; n = 4*d-1
    lower = sum(binomial(n, i)*q**i*(1-q)**(n-i) for i in range(0, d))     # 1-T
    upper = sum(binomial(n, i)*q**i*(1-q)**(n-i) for i in range(d, n+1))
    return upper, lower
bad = 0; tests = 0
for rho in (mpf(1), mpf('0.3'), mpf('0.05')):
    for d in (3, 10, 25):
        M = int(mp.ceil(5/rho)); assert M*(4*d-1) <= 24*d/rho
        for t in range(0, 60):
            x = rho+(pi-rho)*t/59
            bad += not (T(x, M, d)[1] <= exp(-mpf(d)/2)); tests += 1
        for t in range(1, 40):
            x = rho*mpf(10)**(-mpf(t)/8)
            bad += not (T(x, M, d)[0] <= (17*x/rho)**(2*d)); tests += 1
print("Lemma T: %d tests, violations: %d" % (tests, bad))
# (3) S2 of the audit, first two steps: n1 = 480, beta = 5/480; |f_2 - f_1| <= e^{-beta n1 - 2} on the circle, |f_j| <= e^{-beta n_j - 2} for |x| <= rho_j.
beta = mpf(5)/480; n1 = 480; rho0 = mpf(1); d1 = int(rho0*n1/48); M1 = int(mp.ceil(5/rho0))
rho1 = rho0/17*exp(-(beta*n1+2)/(2*d1)); n2 = int(mp.ceil(max(2*n1, 144*beta*n1/rho1))); d2 = int(rho1*n2/48); M2 = int(mp.ceil(5/rho1))
rho2 = rho1/17*exp(-(beta*n2+2)/(2*d2)); bad = 0; mx = 0
assert (4*d1-1)*M1 <= n1/2 and (4*d2-1)*M2 <= n2/2 and d2 >= 2*beta*n1+4
pts = [rho1*mpf(10)**(mpf(t)/40) for t in range(-60, 76) if rho1*mpf(10)**(mpf(t)/40) <= pi]+[pi]
for x in pts:
    T1 = T(x, M1, d1)[0]; low2 = T(x, M2, d2)[1]
    mx = max(mx, T1*low2/exp(-beta*n1-2)); bad += not (T1*low2 <= exp(-beta*n1-2))
    if x <= rho1: bad += not (T1 <= exp(-beta*n1-2))
for t in range(0, 20):
    x = rho2*mpf(10)**(-mpf(t)/5); bad += not (T(x, M1, d1)[0]*T(x, M2, d2)[0] <= exp(-beta*n2-2))
print("S2, two steps: n2=%d, d1=%d, d2=%d, rho1=%s, rho2=%s; max |f2-f1|/e^{-beta n1-2} = %s; violations: %d" % (n2, d1, d2, mp.nstr(rho1, 4), mp.nstr(rho2, 4), mp.nstr(mx, 4), bad))
