# Curated by Paata Ivanisvili
"""Lemmas 4.1, 4.2, 4.3 and the functional equation (4.10), coded from the printed formulas, tested at a body that is not symmetric (d = 3, 5, 6).
H = 1 + 0.04 (y^3 - y^5) + 0.03 y^2, eta(t) = (t-y0)^6 (smooth enough for this test: only E = I^{m+1} eta and the identities are used)."""
import mpmath as mp, sys
mp.mp.dps = 25
C3, C5, C2 = mp.mpf('0.04'), mp.mpf('-0.04'), mp.mpf('0.03')
H = lambda y: 1 + C3 * y ** 3 + C5 * y ** 5 + C2 * y ** 2
H1 = lambda y: 3 * C3 * y ** 2 + 5 * C5 * y ** 4 + 2 * C2 * y
H2 = lambda y: 6 * C3 * y + 20 * C5 * y ** 3 + 2 * C2
p = lambda y: H(y) - y * H1(y); q = lambda y: p(y) + (1 - y * y) * H2(y); X = lambda y: y * H(y) + (1 - y * y) * H1(y)
def run(d, y0, x):
    m = mp.mpf(d - 2) / 2; rho = m + 1; G = mp.gamma
    N = lambda x, tau, y: x * (1 - y * y) * p(y) ** 2 - (1 - x) * (tau - X(y)) ** 2
    dN = lambda x, tau, y: -2 * x * y * p(y) * q(y) + 2 * (1 - x) * (tau - X(y)) * q(y)
    def yend(x, tau, s): return mp.mpf(1) if x == 1 else mp.findroot(lambda y: N(x, tau, s * y), mp.sqrt(x))
    def half(x, tau, s, f):        # int_0^{y_s} N(x,tau,s y)^(m-1) f(s y) dy, y = y_s - t^2
        ye = yend(x, tau, s); Q = lambda y: -s * mp.quad(lambda th: dN(x, tau, s * (y + th * (ye - y))), [0, 1], maxdegree=4)
        return mp.quad(lambda t: 2 * t ** (2 * m - 1) * Q(ye - t * t) ** (m - 1) * f(s * (ye - t * t)), [0, mp.sqrt(ye) / 2, mp.sqrt(ye)], maxdegree=4)
    D = lambda x, tau: sum(half(x, tau, s, lambda y: (tau - X(y)) * q(y)) for s in (1, -1))
    tau = mp.mpf(0)
    if x != 1: tau = mp.findroot(lambda t: D(x, t), (mp.mpf('0.01'), mp.mpf('0.03')), solver='secant', tol=1e-18)
    ys = {s: yend(x, tau, s) for s in (1, -1)}
    def k(s, t):                   # (4.5)
        ye = ys[s]; Q = lambda y: -s * mp.quad(lambda th: dN(x, tau, s * (y + th * (ye - y))), [0, 1], maxdegree=4); g = lambda y: Q(y) ** (m - 1) * p(s * y) * q(s * y) * y
        return G(m + 1) / ((d - 1) * p(s * t) ** (d - 2) * t * t) * mp.quad(lambda v: 2 * v ** (2 * m - 1) * g(t + (1 - v * v) * (ye - t)), [0, 1], maxdegree=4)          # 1-theta = v^2
    # Chebyshev interpolation of k(s,.) on J=[0.4,1]; derivative; kappa[k](Y,t) of Lemma 4.1
    M = 18; nod = [mp.cos(mp.pi * (2 * i + 1) / (2 * M)) for i in range(M)]; J = (mp.mpf('0.4'), mp.mpf(1)); toT = lambda v: J[0] + (v + 1) / 2 * (J[1] - J[0])
    poly = {}
    for s in (1, -1):
        val = [k(s, toT(v)) for v in nod]; c = [mp.mpf(2) / M * sum(val[i] * mp.cos(mp.pi * j * (2 * i + 1) / (2 * M)) for i in range(M)) for j in range(M)]; c[0] /= 2
        # convert to a polynomial in t (exact in the working precision)
        T = [[mp.mpf(1)], [mp.mpf(0), mp.mpf(1)]]
        for j in range(2, M): a = [mp.mpf(0)] + [2 * u for u in T[-1]]; b = T[-2] + [mp.mpf(0)] * (len(a) - len(T[-2])); T.append([u - w for u, w in zip(a, b)])
        poly[s] = [sum(c[j] * (T[j][i] if i < len(T[j]) else 0) for j in range(M)) for i in range(M)]       # in v
    lin = lambda t: (2 * t - J[0] - J[1]) / (J[1] - J[0]); sc = 2 / (J[1] - J[0])
    kv = lambda s, t: mp.polyval(poly[s][::-1], lin(t))
    def taylor(s, Y):                  # coefficients a_i of k(Y-w) = sum a_i w^i
        c = [mp.mpf(0)] * M; v0 = lin(Y)
        for i, ci in enumerate(poly[s]):
            for r in range(i + 1): c[r] += ci * mp.binomial(i, r) * v0 ** (i - r) * (-sc) ** r
        return c
    n = int(mp.ceil(rho))
    def kap(s, Y, t):                  # Lemma 4.1: hat kappa(w) = Gamma(rho)^{-1} d^n/dw^n [w^n k#(w)], k#(w) = 1/Gamma(n-rho) int (1-th)^{n-rho-1} th^rho ktilde(th w)
        w = Y - t; a = taylor(s, Y); tot = mp.mpf(0)
        for i in range(1, M):          # ktilde = sum a_i w^{i-1}
            r = i - 1; be = mp.beta(n - rho, rho + r + 1) / G(n - rho) if n != rho else mp.mpf(1); tot += a[i] * be * mp.ff(n + r, n) * w ** r
        return tot / G(rho)
    E = lambda y: G(7) / G(7 + rho) * (y - y0) ** (6 + rho); eta = lambda t: (t - y0) ** 6
    w0 = lambda s, y: mp.quad(lambda t: eta(t) / ((d - 1) * p(s * t) ** (d - 2) * t * t), [y0, y], maxdegree=4) if y > y0 else mp.mpf(0)
    lhs = mp.mpf(0)
    for s in (1, -1):                  # left side of (4.7), G_eta from (3.2)
        ye = ys[s]
        if ye > y0: Q = lambda y: -s * mp.quad(lambda th: dN(x, tau, s * (y + th * (ye - y))), [0, 1], maxdegree=4); lhs += mp.quad(lambda t: 2 * t ** (2 * m - 1) * Q(ye - t * t) ** (m - 1) * p(s * (ye - t * t)) * q(s * (ye - t * t)) * (-s) * (ye - t * t) * w0(s, ye - t * t), [0, mp.sqrt(ye - y0)], maxdegree=4)
    rhs = sum(-s * (kv(s, ys[s]) * E(ys[s]) + mp.quad(lambda t: kap(s, ys[s], t) * E(t), [y0, ys[s]], maxdegree=4)) for s in (1, -1))
    diag = [k(s, ys[s]) - G(m) / (d - 1) * abs(dN(x, tau, s * ys[s])) ** (m - 1) * q(s * ys[s]) / (ys[s] * p(s * ys[s]) ** (d - 3)) for s in (1, -1)]
    print(f'd={d} x={mp.nstr(x,4)} tau={mp.nstr(tau,8)} y+={mp.nstr(ys[1],8)} y-={mp.nstr(ys[-1],8)}: (4.7) left {mp.nstr(lhs,14)} right {mp.nstr(rhs,14)}; (4.6) errors {mp.nstr(max(abs(v) for v in diag),2)}', end='')
    if x == 1: print('; Lemma 4.3: k_- - k_+ at (1,1):', mp.nstr(kv(-1, 1) - kv(1, 1), 3), ' kappa_- - kappa_+ at t = .55, .8:', [mp.nstr(kap(-1, mp.mpf(1), mp.mpf(t)) - kap(1, mp.mpf(1), mp.mpf(t)), 3) for t in ('.55', '.8')], ' (kappa_+ itself', mp.nstr(kap(1, mp.mpf(1), mp.mpf('.8')), 4), ')', end='')
    print(flush=True)
if __name__ == '__main__':
    for d in [int(v) for v in sys.argv[1:]] or (3, 5, 6):
        for x in (mp.mpf('0.7'), mp.mpf(1)): run(d, mp.mpf('0.6'), x)
