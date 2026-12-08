"""Re-review of revision 1: independent check of the truncated decimals of Appendix A.2 (and the A.5 ratios).

A.2, (m,s) = (2,1), g(tau) = (1-|tau|)_+ :
  |F_eps|(rho) = 2*pi/rho * int_0^rho g(eps log r) dr,
  N_eps(t)     = 2*pi*t * int_0^inf g(eps log r) / (r^2 + t^2) dr,
  Q(eps)       = max_t N_eps / max_rho |F_eps|.
Integrals in u = log r with breakpoints at -1/eps, 0, 1/eps; maxima by golden-section search on log rho, log t
(each function is unimodal there), 30-digit arithmetic.  Single-threaded.
"""
from mpmath import mp, mpf, quad, exp, pi, log, floor

mp.dps = 30


def g(tau):
    return max(mpf(0), 1 - abs(tau))


def F_abs(eps, rho):
    L = 1 / eps
    hi = min(log(rho), L)
    if hi <= -L:
        return mpf(0)
    pts = [p for p in (-L, mpf(0), hi) if -L <= p <= hi]
    pts = sorted(set(pts))
    val = quad(lambda u: g(eps * u) * exp(u), pts)
    return 2 * pi * val / rho


def N_axis(eps, t):
    L = 1 / eps
    pts = sorted({-L, mpf(0), L} | ({log(t)} if -L < log(t) < L else set()))
    val = quad(lambda u: g(eps * u) * exp(u) / (exp(2 * u) + t * t), pts)
    return 2 * pi * t * val


def golden_max(fun, a, b, tol=mpf('1e-16')):
    phi = (mp.sqrt(5) - 1) / 2
    c, d = b - phi * (b - a), a + phi * (b - a)
    fc, fd = fun(c), fun(d)
    while b - a > tol:
        if fc > fd:
            b, d, fd = d, c, fc
            c = b - phi * (b - a)
            fc = fun(c)
        else:
            a, c, fc = c, d, fd
            d = a + phi * (b - a)
            fd = fun(d)
    x = (a + b) / 2
    return fun(x), x


def trunc(x, k):
    return floor(x * 10**k) / mpf(10**k)


paper = {  # revision 1 values: (max|F|, max N, Q)
    1: ('3.2051', '2.9158', '0.9097'), 0.5: ('4.3257', '4.9630', '1.1473'), 0.25: ('5.2088', '7.0495', '1.3533'),
    0.1: ('5.8476', '8.7186', '1.4909'), 0.05: ('6.0654', '9.2940', '1.5323'), 0.02: ('6.1960', '9.6393', '1.5557'),
}

print("== A.2: max|F_eps|, max_t N_eps(t), Q(eps); value, 4-decimal truncation, revision-1 entry ==")
allok = True
for e in (1, 0.5, 0.25, 0.1, 0.05, 0.02):
    eps = mpf(e)
    L = 1 / eps
    Fm, lr = golden_max(lambda v: F_abs(eps, exp(v)), -L, L + 1)
    Nm, lt = golden_max(lambda v: N_axis(eps, exp(v)), -L - 2, L + 2)
    Q = Nm / Fm
    vals = (Fm, Nm, Q)
    row = []
    for v, p in zip(vals, paper[e]):
        tv = trunc(v, 4)
        ok = (mp.nstr(tv, 6, min_fixed=-1, max_fixed=10) == p) or (abs(tv - mpf(p)) < mpf('1e-9'))
        allok &= ok
        row.append(f"{mp.nstr(v, 10)} -> {mp.nstr(tv, 5)} (paper {p}) {'ok' if ok else 'MISMATCH'}")
    print(f"eps={e}: " + " | ".join(row))
print("A.2 all entries are correct truncations:", allok)

print("\n== A.5: ratios from the blind reconstruction's table (max off-plane / max on support) ==")
for s, num, den, p in ((1.0, '1.56829', '1.51388', '1.035'), (1.5, '3.29740', '2.96184', '1.113'), (1.8, '7.18707', '5.19579', '1.383')):
    r = mpf(num) / mpf(den)
    print(f"s={s}: ratio {mp.nstr(r, 8)} -> truncated {mp.nstr(trunc(r, 3), 4)} (paper {p})")
