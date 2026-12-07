"""High-precision check of Lemma M for the two-sided model V = 1 + |x| on R, b < 0.  Evidence only.

Closed forms: Z(s) = 2 e^{-s}/s, pi = Gamma(m, 1), G_s(b) = 1 - e^{-s|b|}/2 for b <= 0,
G(b) = 1 - (1/2)(1+|b|)^{-m}.  LHS = E (1 - e^{-S|b|}/2)^delta, RHS = phi_kappa(G(b)), kappa = -1/m.
"""
from mpmath import mp, mpf, quad, gamma, exp, inf

mp.dps = 40


def lhs(m, delta, c):
    m, delta, c = mpf(m), mpf(delta), mpf(c)
    f = lambda s: s ** (m - 1) * exp(-s) * (1 - exp(-s * c) / 2) ** delta
    return quad(f, [0, 1, 10, 50, inf]) / gamma(m)


def rhs(m, delta, c):
    m, delta, c = mpf(m), mpf(delta), mpf(c)
    G = 1 - (1 + c) ** (-m) / 2
    return (delta * G ** (-1 / m) + 1 - delta) ** (-m), G


if __name__ == "__main__":
    for m in [0.5, 1, 2, 3, 5, 10]:
        for delta in [0.1, 0.5, 0.9]:
            for c in [0.1, 0.5, 1.0, 2.0]:
                L = lhs(m, delta, c)
                R, G = rhs(m, delta, c)
                print(f"m={m:4} d={delta} |b|={c}: G={float(G):.10f} LHS={float(L):.12f} RHS={float(R):.12f} "
                      f"diff={float(L - R):+.3e} {'FAIL' if L < R else 'ok'}")
