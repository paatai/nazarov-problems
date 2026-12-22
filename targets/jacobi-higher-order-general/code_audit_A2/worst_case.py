# Curated by Paata Ivanisvili
# Worst case tests.
# (W1) line: for x = Gamma(alpha)+r the best r with frequencies near 0 and pi lowers H_A by at most
#      E = (1/4pi) int_{dist(phi,pi Z) < k1} |G^(phi)|^2/A(2cos phi) dphi (second order in r), G = grad H_A(Gamma(alpha)).
#      Lemma 8 claims E = o(H(alpha)) for slow waves, also if 3 theta or 2 theta_1+theta_2 is a multiple of pi.
# (W2) Corollary 2 with its explicit coefficients on half-line sequences x_j ~ j^{-s}, s = 0.2, for 2c = 0.6:
#      x - B(x) = xi (a pure wave).  Partial sums of the local terms of Lambda_A must stay bounded with B, and grow like
#      (1-t)^2 K sum j^{-4s} if B is replaced by tB.  Also with r_j = +0.4 j^{-0.6} (infinitely many eigenvalues > 2).
import numpy as np
from line import poly_from_roots, Phi_and_c, H_line, Gamma


def gradient(x, P):
    """G_{2n+1} = [Phi'(J)]_{nn}, G_{2n} = [Phi'(J)]_{n-1,n} - c_A/(2p_n)"""
    pad = 4 * (P.order + 6)
    x = np.concatenate([np.zeros(pad), x, np.zeros(pad)])
    p, q = 1 + x[0::2] / 2, x[1::2]
    Ph, cA = Phi_and_c(P)
    M = len(q)
    dP = Ph[1:] * np.arange(1, len(Ph))
    B = {0: np.ones(M)}
    diag, off = dP[0] * np.ones(M), np.zeros(M)                 # off[n] = [Phi'(J)]_{n-1,n}
    for k in range(1, len(dP)):
        N = {}
        for o, b in B.items():
            N[o] = N.get(o, 0) + q * b
            up = np.zeros(M); up[:-1] = p[1:] * b[1:]
            N[o + 1] = N.get(o + 1, 0) + up
            dn = np.zeros(M); dn[1:] = p[1:] * b[:-1]
            N[o - 1] = N.get(o - 1, 0) + dn
        B = N
        diag += dP[k] * B[0]
        if 1 in B:                                              # (J^k)_{n,n+o}: here rows n, column n+o
            off[1:] += dP[k] * B[1][:-1]
    G = np.zeros(2 * M)
    G[1::2] = diag
    G[0::2] = off - cA / (2 * p)
    s = 2 * (P.order + 6)
    return G[s:-s], s


env = lambda s, k: (0.9 + 0.5j * k * s) * np.exp(-s**2 / 2 + 1j * (0.4 * k * s + 0.3 * s**2))

if __name__ == "__main__":
    rng = np.random.default_rng(0)                              # check of the gradient by finite differences
    P = poly_from_roots([1.0] * 4 + [-0.3] * 2)
    x = 0.3 * rng.uniform(-1, 1, 20)
    G, s = gradient(x, P)
    k = 7; d = 1e-5
    e = np.zeros(20); e[k] = d
    print("gradient check: %.9f %.9f" % ((H_line(x + e, P) - H_line(x - e, P)) / (2 * d), G[k + (len(G) - 20) // 2]))

    print("(W1) maximal gain by r, relative to H(alpha)/2, for eps = .02, .01, .005, .0025")
    print("     window k1 = 0.08: all non-resonant sums of three critical frequencies are at distance > 0.14 from pi Z")
    for name, ths, ms in (("3 theta = pi", (np.pi / 3,), (2,)), ("3 theta = 2 pi", (2 * np.pi / 3,), (2,)), ("2 theta_1+theta_2 = pi", (0.7, np.pi - 1.4), (2, 2)),
                      ("same, theta_2 double zero", (0.7, np.pi - 1.4), (2, 1)), ("theta_1+theta_2+theta_3 = pi", (0.35, 1.15, np.pi - 1.5), (2, 2, 2)),
                      ("theta_1+theta_2 = pi", (0.8, np.pi - 0.8), (2, 2)), ("no resonance", (1.0,), (2,))):
        P = poly_from_roots([2 * np.cos(t) for t, m in zip(ths, ms) for _ in range(2 * m)])
        res = []
        for eps in (0.02, 0.01, 0.005, 0.0025):
            ee = [eps if m == 2 else eps**(5 / 3) for m in ms]
            L = 2 * int(8 / min(ee))
            n = np.arange(-L // 2, L // 2)
            al = sum(ee[k] * 2 * np.real(env(ee[k] * n, k + 1) * np.exp(1j * t * n)) for k, t in enumerate(ths))
            g = Gamma(al)
            G, _ = gradient(g, P)
            m = 2**int(np.ceil(np.log2(len(G) * 2)))
            F = np.fft.fft(G, m)
            ph = 2 * np.pi * np.arange(m) / m
            near = np.abs(np.arcsin(np.sin(ph))) < 0.08
            E = 0.5 * (np.abs(F[near])**2 / P(2 * np.cos(ph[near]))).sum() / m
            res.append(E / H_line(g, P))
        print("   %-30s" % name, " ".join("%.2e" % r for r in res))

    print("(W2) Corollary 2, 2c = 0.6, s = 0.2: increments of the partial sums per unit of sum j^{-4s}, for t B, t = 0, .5, 1, 2")
    c = 0.3
    P = poly_from_roots([2 * c] * 4)
    M = 2**20
    j = np.arange(2 * M, dtype=float)
    th = np.arccos(c)

    def build(s, t, extra=None):
        xi = 0.6 * (j + 20)**(-s) * np.cos(th * j + 0.4 * np.sin(np.log(j + 20)))
        x = xi.copy()
        ke, ko = (1 + c * c) / (4 * (1 - c * c)**2), c / (2 * (1 - c * c)**2)
        for _ in range(40):                                      # x - t B(x) = xi with the formula of Corollary 2
            w = (np.append(x[1:], 0.0) - c * x)**2
            x = xi - t * np.where(j % 2 == 0, ke, ko) * w
        if extra is not None:
            x = x + extra
        x[:4] = 0
        return x

    def growth(x, s4):
        S = np.cumsum(H_line(x, P, parts=True))
        w = np.cumsum((j[0::2] + 10)**(-s4)) * 2
        off = (len(S) - M) // 2
        pts = [2**k for k in (12, 14, 16, 18, 19)]
        mean = [S[off + a:off + int(1.15 * a)].mean() for a in pts]
        wm = [w[a:int(1.15 * a)].mean() for a in pts]
        return [(b - a) / (d - e) for a, b, e, d in zip(mean, mean[1:], wm, wm[1:])]

    base = None
    for t in (0.0, 0.5, 1.0, 2.0):
        g = growth(build(0.2, t), 0.8)
        base = base or g[-1]
        print("   t = %.1f :" % t, " ".join("%.3e" % v for v in g), "  last/(t=0) = %.4f, (1-t)^2 = %.2f" % (g[-1] / base, (1 - t)**2))
    r = 0.4 * (j + 20)**(-0.6)
    print("   t = 1, r = +0.4 j^-0.6 (r in l^2, eigenvalues above 2):", " ".join("%.3e" % v for v in growth(build(0.2, 1.0, r), 0.8)))
    r = 0.4 * (j + 20)**(-0.45)
    print("   t = 1, r = +0.4 j^-0.45 (r not in l^2), per unit of sum j^-0.9:", " ".join("%.3e" % v for v in growth(build(0.2, 1.0, r), 0.9)),
          " expected A(2)/2*0.16 = %.4f" % (P(2.0) / 2 * 0.16))
