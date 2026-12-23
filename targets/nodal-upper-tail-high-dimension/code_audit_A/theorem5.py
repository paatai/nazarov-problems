# Curated by Paata Ivanisvili
# Hostile audit A: the shift in the lower bound of Theorem 5 (Bargmann-Fock field, m = 2, alpha = beta = 1/2).
# h(z) = e^{-z.z/2} Q(z), Q = Taylor polynomial of degree 4d of e^{z.z/2}(ell + eps P(z)),
# P = sum T_d(sqrt2 x_i / r0) - (m - 1/2), eps = C5^{-d} (d!)^{-1/2}.
# Checked: |h - ell - eps P| <= eps/8 on B(0, r0), ||h||^2 = sum |Q_g|^2 g!  against d^m, number of boxes.
# Also: the cost of the small ball, sum_{|g| <= 2d} log(1/(c eps)), against d^{m+1} log d.
import mpmath as mp
import numpy as np

mp.mp.dps = 120


def cheb_coeffs(d):
    a, b = [1], [0, 1]
    for _ in range(d - 1):
        c = [0] + [2 * x for x in b]
        for i, x in enumerate(a):
            c[i] -= x
        a, b = b, c
    return b


def run(d, C5, ell=mp.mpf("0.7"), r0=mp.mpf(1)):
    m = 2
    eps = mp.mpf(C5) ** (-d) / mp.sqrt(mp.factorial(d))
    t = [c * (mp.sqrt(m) / r0) ** j for j, c in enumerate(cheb_coeffs(d))]
    deg = 4 * d
    # e^{x^2/2} in one variable
    ex = [mp.mpf(0)] * (deg + 1)
    for k in range(deg // 2 + 1):
        ex[2 * k] = 1 / (mp.mpf(2) ** k * mp.factorial(k))
    tx = [mp.mpf(0)] * (deg + 1)                      # T_d(sqrt2 x) e^{x^2/2}
    for j, c in enumerate(t):
        if c:
            for k in range(deg + 1 - j):
                tx[j + k] += c * ex[k]
    const = ell - eps * (m - mp.mpf(1) / 2)
    Q = {}
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            q = const * ex[i] * ex[j] + eps * (tx[i] * ex[j] + ex[i] * tx[j])
            if q:
                Q[(i, j)] = q
    norm2 = sum(q * q * mp.factorial(i) * mp.factorial(j) for (i, j), q in Q.items())
    T = lambda x: mp.polyval(t[::-1], x)
    err = mp.mpf(0)
    rng = np.random.default_rng(d)
    pts = [(r0 * mp.cos(a), r0 * mp.sin(a)) for a in (0, 0.4, 0.785398, 1.3)] + [tuple(mp.mpf(float(v)) for v in rng.uniform(-0.7, 0.7, 2)) for _ in range(6)]
    for x, y in pts:
        s = sum(q * x ** i * y ** j for (i, j), q in Q.items())
        err = max(err, abs(mp.exp(-(x * x + y * y) / 2) * s - ell - eps * (T(x) + T(y) - (m - mp.mpf(1) / 2))))
    n = sum(1 for i in range(2 * d + 1) for j in range(2 * d + 1 - i))
    cost = n * mp.log(1 / (eps * mp.mpf("0.05")))
    print(f"d = {d}, C5 = {C5}: eps = {mp.nstr(eps, 3)}, max |h - ell - eps P| / eps = {mp.nstr(err / eps, 3)} (need <= 0.125), ||h||^2 = {mp.nstr(norm2, 6)} = {mp.nstr(norm2 / d ** m, 4)} d^2,"
          f" boxes >= {(d // 2 - 1) ** m}, small-ball cost / (d^3 log d) = {mp.nstr(cost / (d ** 3 * mp.log(d)), 4)}", flush=True)


for d in (8, 12, 16, 24, 32, 48):
    run(d, 12)
