# Curated by Paata Ivanisvili
"""Numerical test of Lemma 4.3 (evidence only).  B' = the explicit kernel of order s' = 3 (all exponents >= -2).  Then the integral (4.2) has a closed form,
because every term contains at most two of the three factors in the denominator:  with J(P,v) = int (P+a^2)^(-v) da = sqrt(pi) Gamma(v-1/2)/Gamma(v) P^(1/2-v)
   B = J(R,1)J(P,2) - J(Q,1)J(P,2) + J(R,1)J(Q,2) - J(P,1)J(Q,2) + (P+R-Q)J(P,2)J(R,2) + (Q+R-P)J(Q,2)J(R,2).
The multipliers of B (order 2) in R^d are computed by quadrature of (2.3) and compared with the series (4.3), constants included."""
import mpmath as mp

mp.mp.dps = 40
TERMS = [(-2, 0, -1, 1), (-2, -1, 0, -1), (0, -2, -1, 1), (-1, -2, 0, -1),                      # (1/R-1/Q)/P^2 + (1/R-1/P)/Q^2
         (-1, 0, -2, 1), (-2, 0, -1, 1), (-2, 1, -2, -1), (0, -1, -2, 1), (0, -2, -1, 1), (1, -2, -2, -1)]   # (P+R-Q)/(PR)^2 + (Q+R-P)/(QR)^2


def J(P, v):
    return mp.sqrt(mp.pi) * mp.gamma(v - mp.mpf(1) / 2) / mp.gamma(v) * P ** (mp.mpf(1) / 2 - v)


def B(P, Q, R):
    return (J(R, 1) * J(P, 2) - J(Q, 1) * J(P, 2) + J(R, 1) * J(Q, 2) - J(P, 1) * J(Q, 2)
            + (P + R - Q) * J(P, 2) * J(R, 2) + (Q + R - P) * J(Q, 2) * J(R, 2))


def zonal(l, d, g):
    p0, p1 = mp.mpf(1), g
    if l == 0:
        return p0
    for n in range(1, l):
        p0, p1 = p1, ((2 * n + d - 2) * g * p1 - n * p0) / (n + d - 2)
    return p1


def gauss(n):
    out = []
    for i in range(n):
        x = mp.cos(mp.pi * (i + mp.mpf(3) / 4) / (n + mp.mpf(1) / 2))
        for _ in range(8):
            p0, p1 = mp.mpf(1), x
            for k in range(1, n):
                p0, p1 = p1, ((2 * k + 1) * x * p1 - k * p0) / (k + 1)
            dp = n * (x * p1 - p0) / (x * x - 1)
            x -= p1 / dp
        out.append((x, 2 / ((1 - x * x) * dp * dp)))
    return out


GL = gauss(24)


def panels(pts):
    return [((v - u) / 2 * x + (u + v) / 2, (v - u) / 2 * w) for u, v in zip(map(mp.mpf, pts), map(mp.mpf, pts[1:])) for x, w in GL]


TH, TT = panels(["0", "0.03", "0.12", "0.5", "1.5", mp.pi]), panels(["0", "0.03", "0.12", "0.5", "1.5", "4", "9", "18", "30"])


def direct(d, l, tau):
    """(2.3); R = 4 sinh^2(t/2) + 4 sin^2(theta/2)"""
    ang = [(4 * mp.sin(th / 2) ** 2, w * mp.sin(th) ** (d - 2) * zonal(l, d, mp.cos(th))) for th, w in TH]
    tot = mp.mpf(0)
    for t, w in TT:
        P, r0 = mp.e ** t, 4 * mp.sinh(t / 2) ** 2
        tot += w * mp.cos(tau * t) * mp.fsum(v * B(P, 1 / P, r0 + r) for r, v in ang)
    return 2 * mp.pi ** (mp.mpf(d - 1) / 2) / mp.gamma(mp.mpf(d - 1) / 2) * 2 * tot / (2 * mp.pi)


def N(terms, K, xi, eta):
    s = mp.mpf(0)
    for a, b, c, x in terms:
        if c < 0:
            u = v = mp.mpc(1)
            for r in range(-K, a):
                u *= mp.mpc(xi + r, eta)
            for r in range(-K, b):
                v *= mp.mpc(xi + r, eta)
            s += mp.mpf(x) / mp.factorial(-c - 1) * (u * mp.conj(v)).real
    return s


def series(terms, K, sp, d, l, tau, M, KK):
    s, eta = sp - 1, mp.mpf(tau) / 2
    D = lambda xi: mp.fprod((xi - r) ** 2 + eta ** 2 for r in range(1, K + 1))
    q = {}

    def term(j):                                           # N/D at xi = (l+sp)/2 + j
        if j not in q:
            xi = mp.mpf(l + sp) / 2 + j
            q[j] = N(terms, K, xi, eta) / D(xi)
        return q[j]
    tot = mp.mpf(0)
    for m in range(M):
        F = mp.mpf(0)
        w = mp.mpf(1)
        for k in range(KK):
            F += w * term(m + k)
            w *= mp.mpf(2 * k + 1) / (2 * k + 2)
        tot += abs(mp.gamma(mp.mpc(mp.mpf(l + s) / 2 + m, eta))) ** 2 / (mp.factorial(m) * mp.gamma(l + m + mp.mpf(d) / 2)) * F
    return mp.pi ** (mp.mpf(d) / 2) / 2 * tot


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili\nOutput of check_series.py (numerical evidence)")
    for d, l, tau in ((9, 0, 1), (9, 1, 1), (9, 2, 2), (8, 3, 1)):
        a = direct(d, l, tau)
        b = [series(TERMS, 2, 3, d, l, tau, M, 4 * M) for M in (15, 30, 60)]
        print("order 3 -> 2, d = %d, l = %d, tau = %s: quadrature %s; series with 15, 30, 60 terms: %s" % (d, l, tau, mp.nstr(a, 9), ", ".join(mp.nstr(x, 9) for x in b)), flush=True)
