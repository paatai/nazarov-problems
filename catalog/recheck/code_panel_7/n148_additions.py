"""Curated by Paata Ivanisvili

N148, numerical tests (evidence only) for panel_7.md: additions R1, R2 of forward_audit_17.md, the rate S1, and the example Q1 (sequences with small and
large gaps). Run: python3 n148_additions.py (mpmath; a few seconds).
"""
from mpmath import mp, mpf, sin, exp, log, binomial, pi, ceil, floor, cos, findroot
mp.dps = 60
def tail(d, q):                       # P(Bin(4d-1,q) >= d)
    N = 4*d - 1
    if q <= 0: return mpf(0)
    if q >= 1: return mpf(1)
    s = mpf(0); t = binomial(N, d)*q**d*(1-q)**(N-d); k = d
    while k <= N:
        s += t
        if k == N: break
        r = mpf(N-k)/(k+1)*q/(1-q); t *= r; k += 1
        if r < 1 and t < s*mpf(10)**(-50): break
    return min(s, mpf(1))
def kern(M, x):
    x = mpf(x)
    if x == 0: return mpf(1)
    return (sin((M+1)*x/2)/((M+1)*sin(x/2)))**2
def q_(M, x):
    x = mpf(x)
    return mpf(M)*(M+2)/12*x**2 if abs(x)*(M+1) < mpf(10)**(-12) else 1-kern(M, x)
def T(rho, d, x): M = int(ceil(5/mpf(rho))); return tail(d, q_(M, x))
def level(f, L, lo, hi):              # largest x with f(x) <= e^{-L}, f increasing near 0 (bisection in log x)
    a, b = log(mpf(lo)), log(mpf(hi)); 
    for _ in range(120):
        c = (a+b)/2
        if f(exp(c)) <= exp(-L): a = c
        else: b = c
    return exp(a)
for beta, n, d in ((mpf('0.05'), 480, 10), (mpf('0.05'), 960, 16), (mpf('0.02'), 1200, 12), (mpf('0.2'), 240, 5)):
    rho = exp(-(beta*n+2)/(2*d))/17; n2 = int(ceil(max(2*n, 144*beta*n/rho))); d2 = int(floor(rho*n2/48))
    nrm = T(1, d, pi)*T(rho, d2, pi); f = lambda x: T(1, d, x)*T(rho, d2, x)/nrm
    m = 2*level(f, beta*n, rho/50, 1); m2 = 2*level(f, beta*n2, rho*exp(-100*beta/rho-20), rho)
    R = mpf(n2)/n; lm = log(1/m2)
    s1 = beta/(24*exp(1))*min(R, 1/m); r1 = beta*R/6*log(beta/(8*R*m)) if 16*R*m <= beta else None
    print(f"beta={float(beta)}, n={n}, d={d}: rho={float(rho):.2e}, n'={n2}, d2={d2}, m/rho={float(m/rho):.2f}, log(1/m')={float(lm):.1f}, upper bound log(17/(2rho))+68 beta/rho={float(log(17/(2*rho))+68*beta/rho):.1f}, S1 lower={float(s1):.2f}, quotient log(1/m')/(beta/m+log(1/m)+1)={float(lm/(beta/m+log(1/m)+1)):.1f}")
# R1 for cos^{2k}(x/2): all level sets are explicit
from mpmath import asin
bad = 0; cnt = 0
for beta in (mpf(1), mpf('0.3')):
  for n in (50, 400):
    for k in (1, 2, 5, 10, n//4):
      for R in (16, 64, 1000):
        l = beta*n; l2 = beta*n*R
        if l < 5 or k > n: continue
        ms = lambda L: 4*asin(exp(-L/(2*k)))
        m, m2 = ms(l), ms(l2)
        if 16*R*m <= beta:
            cnt += 1; bad += log(1/m2) < beta*R/6*log(beta/(8*R*m))
print("R1 on cos^{2k}: cases", cnt, "violations", bad)

# Q1: the example of S2 for every sequence with n_{j+1} >= 2 n_j; steps that are not active keep the function
def run(beta, ns):
    rho = [mpf(1)]; act = [1]; d = {1: int(floor(mpf(ns[0])/48))}; i = 1
    for j in range(1, len(ns)+1):
        nj = ns[j-1]
        if j > 1:
            if nj >= 144*beta*ns[j-2]/rho[j-1]: i = j; act.append(j); d[j] = int(floor(rho[j-1]*nj/48))
        rho.append(rho[i-1]/17*exp(-(beta*nj+2)/(2*d[i])))
    fac = lambda i, x: T(rho[i-1], d[i], x)
    ok = True; out = []
    grid = [exp(log(rho[-1]) - 1 + k*(log(pi) - log(rho[-1]) + 1)/160) for k in range(161)]
    val = {i: [fac(i, x) for x in grid] for i in act}
    F = [mpf(1)]*len(grid)
    for i in act: F = [a*b for a, b in zip(F, val[i])]
    nrm = max(F)
    for j in range(1, len(ns)+1):
        f = [mpf(1)]*len(grid)
        for i in act:
            if i <= j: f = [a*b for a, b in zip(f, val[i])]
        deg = sum((4*d[i]-1)*int(ceil(5/rho[i-1])) for i in act if i <= j)
        err = max(abs(a-b) for a, b in zip(F, f))/nrm; lev = max([v/nrm for x, v in zip(grid, F) if x <= rho[j]])
        ok &= deg <= ns[j-1] and err <= exp(-beta*ns[j-1]) and lev <= exp(-beta*ns[j-1])
        out.append((j, 'active' if j in act else 'kept', float(log(1/rho[j]))))
    print("beta", float(beta), "n_j", ns, "->", out, "all bounds hold:", ok)
run(mpf('0.05'), [480, 1440, 5000, 40000]); run(mpf('0.02'), [480, 960, 2400*1000, 5*10**6, 4*10**7]); run(mpf('0.05'), [480, 215579, 500000]); run(mpf('0.02'), [1200, 173584, 400000, 10**8])
