"""Paper numbering: Section 4 of the record = Lemma lem:geometric, Theorem L and Remark rem:L.

Hostile audit B: independent checks of Section 4 (atomic self-similar half-line measures).

nu = sum_j lam^{-j kap} delta_{lam^{-j}}.
(1) delta0(lam, kap) = W(p_0) - W(p_1) by direct summation: inner atoms i >= 2 summed to I_max (geometric decay lam^{-i kap}),
    outer atoms m >= 1 summed to M and the tail added as beta(1-1/lam) q^{M+1}/(1-q), q = lam^{kap-1-beta}
    (relative error O(lam^{-M})); no binomial series (the constructor's method).  Root kappa*(lam) by bisection.
(2) direct pairing ell_nu(g) from (local1), J = (-2, 3), g = C^1 bump on [-1,2] times (x - m), mean zero,
    atoms near 0 truncated at index N, far atoms (p >= 3) through k(g nu)(p) = sum_n c_n M_n p^{-beta-n} and closed geometric sums.
    Prediction when (H1) holds (kap > beta/2): ell = -sum_j w_j g(p_j) W(p_j)
       = -delta0/(1 - lam^{beta-kap}) * sum_j w_j g(p_j) lam^{(beta-kap) j}.
"""
import mpmath as mp
import sys

mp.mp.dps = 25


def kk(x, b):
    return x ** (-b) if x > 0 else (-((-x) ** (-b)) if x < 0 else mp.mpf(0))


def delta0(lam, kap, b, I_max=None, M=None):
    lam, kap, b = mp.mpf(lam), mp.mpf(kap), mp.mpf(b)
    if I_max is None:
        I_max = int(60 / (kap * mp.log10(lam))) + 5
    if M is None:
        M = int(40 / mp.log10(lam)) + 5
    tot = (1 + lam ** (-kap)) * (1 - 1 / lam) ** (-b)
    for i in range(2, I_max):
        tot -= lam ** (-i * kap) * ((1 / lam - lam ** (-i)) ** (-b) - (1 - lam ** (-i)) ** (-b))
    q = lam ** (kap - 1 - b)
    s3 = mp.fsum(s3_term(lam, kap, b, m) for m in range(1, M + 1))
    s3 += b * (1 - 1 / lam) * q ** (M + 1) / (1 - q)
    return tot - s3


def s3_term(lam, kap, b, m):
    """lam^{m kap}[(lam^m - 1)^{-b} - (lam^m - 1/lam)^{-b}] without cancellation (x = lam^{-m}):
    = lam^{m(kap-b)} (1-x/lam)^{-b} expm1(-b[log1p(-x) - log1p(-x/lam)])."""
    x = lam ** (-m)
    A1 = mp.log1p(-x)
    A2 = mp.log1p(-x / lam)
    return lam ** (m * (kap - b)) * mp.exp(-b * A2) * mp.expm1(-b * (A1 - A2))


def kstar(lam, b):
    lo, hi = 1 + b / 2 + mp.mpf("1e-9"), 1 + b - mp.mpf("1e-6")
    flo, fhi = delta0(lam, lo, b), delta0(lam, hi, b)
    assert flo > 0 > fhi, (flo, fhi)
    for _ in range(80):
        mid = (lo + hi) / 2
        fm = delta0(lam, mid, b)
        if fm > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def bump(x):
    y = (x - mp.mpf("0.5")) / mp.mpf("1.5")
    return (1 - y * y) ** 2 if abs(y) < 1 else mp.mpf(0)


def pairing(lam, kap, b, N, m_shift=0):
    lam, kap, b = mp.mpf(lam), mp.mpf(kap), mp.mpf(b)
    jmin = -int(mp.floor(mp.log(3) / mp.log(lam))) - 1  # all atoms in [0, 3) have index >= jmin
    idx = [j for j in range(jmin, N + 1) if lam ** (-j) < 3]
    p = {j: lam ** (-j) for j in idx}
    w = {j: lam ** (-j * kap) for j in idx}
    S0 = mp.fsum(w[j] * bump(p[j]) for j in idx)
    S1 = mp.fsum(w[j] * bump(p[j]) * p[j] for j in idx)
    m = S1 / S0 + m_shift
    g = {j: bump(p[j]) * (p[j] - m) for j in idx}
    mean = mp.fsum(w[j] * g[j] for j in idx)
    # if m_shift != 0 the function is not mean zero: subtract a multiple of a second bump-free mean via atom j=jmin? keep m_shift = 0
    near = mp.mpf(0)
    for a in range(len(idx)):
        i = idx[a]
        for c in range(a + 1, len(idx)):
            j = idx[c]  # p_i > p_j
            near += w[i] * w[j] * (p[i] - p[j]) ** (-b) * (g[j] - g[i])
    far = mp.mpf(0)
    # far atoms p = lam^{mm}, mm >= m0 with lam^{m0} >= 3
    m0 = int(mp.ceil(mp.log(3) / mp.log(lam)))
    while lam ** m0 < 3:
        m0 += 1
    for n in range(1, 400):
        cn = mp.rf(b, n) / mp.factorial(n)
        Mn = mp.fsum(w[j] * g[j] * p[j] ** n for j in idx)
        r = lam ** (kap - b - n)
        term = cn * Mn * r ** m0 / (1 - r)
        far += term
        if n > 5 and abs(term) < mp.mpf(10) ** (-22):
            break
    return near + far, mean, g, idx, p, w


if __name__ == "__main__":
    for b in [mp.mpf("0.5"), mp.mpf("0.3"), mp.mpf("0.8")]:
        print(f"=== beta = {b}")
        for lam in ["1.5", "2", "5", "100"]:
            ks = kstar(lam, b)
            print(f"  lam={lam:>4}: kappa* = {mp.nstr(ks, 12)}   delta0(lam, beta/2) = {mp.nstr(delta0(lam, b / 2, b), 5)}"
                  f"   delta0(lam, (beta/2+beta)/2) = {mp.nstr(delta0(lam, 3 * b / 4, b), 6)}")
        sys.stdout.flush()
    b = mp.mpf("0.5")
    print("=== direct pairing, beta = 0.5")
    for lam in ["2", "5"]:
        ks = kstar(lam, b)
        for kap, tag in [(ks, "kappa*"), (ks + mp.mpf("0.01"), "kappa*+0.01"), (b / 2 + mp.mpf("0.1"), "beta/2+0.1")]:
            N = int(45 / (kap * mp.log10(mp.mpf(lam)))) + 5
            ell, mean, g, idx, p, w = pairing(lam, kap, b, N)
            d0 = delta0(lam, kap, b)
            lamf = mp.mpf(lam)
            pred = -d0 / (1 - lamf ** (b - kap)) * mp.fsum(w[j] * g[j] * lamf ** ((b - kap) * j) for j in idx)
            print(f"  lam={lam}, {tag:>12} (kap={mp.nstr(kap, 8)}): ell(g) = {mp.nstr(ell, 10)}   predicted {mp.nstr(pred, 10)}"
                  f"   [mean {mp.nstr(mean, 2)}, N={N}]")
            sys.stdout.flush()
