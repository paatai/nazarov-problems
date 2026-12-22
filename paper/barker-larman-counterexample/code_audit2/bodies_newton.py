"""
Audit 2, part 3: the conclusion of Remark 11.1, tested without the construction of the paper.

Unknown: a trigonometric polynomial R of period 2 varpi = 4 pi/N.  With q = -2cos^2(beta)(S-tan beta) = W'(u) the graph of
R is mapped into itself by F_f with f = D[R], and V(u) = W(h(u)) - W(u) - hatGamma_-(h(u)-u), h(theta+g(R(theta))) = theta,
is a potential of phi = -2cos^2(beta) f.  We need: the odd harmonics (in e^{i m N u/2}) of V vanish.
Linearization: delta V = B(h(u)) - B(u), B = delta W.  Gauss-Newton steps, least norm in a norm with weights e^{rho m}.
Double precision.  At the end the lengths of the chords are computed from the geometry: the line L_v is intersected with
the curve (1+iR(u))e^{iu} by root finding, for K (at v) and for its rotation by varpi (that is, for K at v+varpi).
The harmonics of R decay geometrically: these bodies have (numerically) REAL-ANALYTIC boundaries.
"""
import sys
import numpy as np
from scipy.optimize import brentq


def solve(N, p, delta, M=48, G=512, rho=0.35, steps=12, verbose=True):
    be, per = np.pi * p / N, 2 * np.pi / N
    tb, c2 = np.tan(be), 2 * np.cos(be) ** 2
    k = N / 2.0                                     # basic frequency, period 2 varpi
    th = np.arange(G) * 2 * per / G
    m = np.arange(1, M + 1)
    # W(u) = Lam*u + sum a_m cos(mku) + b_m sin(mku);  start: upper loop on (0,varpi), lower loop on (varpi,2varpi)
    # pendulum: q = W' = -delta*(4/N)*sin(ku)
    a, b, Lam = np.zeros(M), np.zeros(M), 0.0
    a[0] = delta * 4 / N / k
    C, S = np.cos(np.outer(th, m * k)), np.sin(np.outer(th, m * k))
    Gm = lambda t: c2 * (tb - np.tan(be - t / 2))                                   # Gamma_-(t) = -Gamma_+(-t)
    Gmh = lambda t: c2 * (tb * t + 2 * np.log(np.cos(be) / np.cos(be - t / 2)))     # its primitive
    t = 0.01; assert abs((Gmh(t + 1e-5) - Gmh(t - 1e-5)) / 2e-5 - Gm(t)) < 1e-8 and abs(Gmh(0.0)) < 1e-15
    w = np.exp(-rho * m)
    odd = m[(m % 2 == 1)]
    hist = []
    for it in range(steps):
        dW = Lam + C @ (b * m * k) - S @ (a * m * k)
        d2W = -(C @ (a * (m * k) ** 2)) - S @ (b * (m * k) ** 2)
        R = tb - dW / c2; dR = -d2W / c2
        gR = 2 * np.arctan(R) - 2 * be; u = th + gR; du = 1 + 2 * dR / (1 + R ** 2)
        Cu, Su = np.cos(np.outer(u, m * k)), np.sin(np.outer(u, m * k))
        Wt = Lam * th + C @ a + S @ b; Wu = Lam * u + Cu @ a + Su @ b
        V = Wt - Wu - Gmh(th - u)
        E = np.exp(-1j * np.outer(odd * k, u)) * du / G                             # Fourier coefficients in u
        rhs = E @ V
        hist.append(np.max(np.abs(rhs)))
        if verbose: print(f"      step {it}: max odd harmonic of V = {hist[-1]:.3e}")
        if hist[-1] < 2e-15: break                  # rounding level; more steps only amplify the rounding errors
        A = np.hstack([E @ (C - Cu) * w, E @ (S - Su) * w, (E @ (th - u))[:, None]])
        A = np.vstack([A.real, A.imag]); y = -np.concatenate([rhs.real, rhs.imag])
        # equations are scaled with e^{+rho1*m}: analytic norm for the data
        sc = np.exp(0.5 * rho * np.concatenate([odd, odd]))
        x = np.linalg.lstsq(A * sc[:, None], y * sc, rcond=1e-13)[0]
        a = a + x[:M] * w; b = b + x[M:2 * M] * w; Lam += x[-1]
    return dict(N=N, p=p, be=be, per=per, tb=tb, c2=c2, k=k, m=m, a=a, b=b, Lam=Lam, hist=hist)


def Rfun(s):
    mk = s['m'] * s['k']
    def R(u):
        u = np.asarray(u, float)[..., None]
        return s['tb'] - (s['Lam'] + (np.cos(u * mk) * s['b'] * mk - np.sin(u * mk) * s['a'] * mk).sum(-1)) / s['c2']
    return R


def chord(R, v, be):
    """length of the chord on L_v, by intersecting L_v with the curve (1+iR(u))e^{iu}"""
    F = lambda u: ((1 + 1j * R(u)) * np.exp(1j * (u - v))).real - 1.0
    u2 = brentq(F, v - 2 * be - 0.5 * min(be, np.pi / 2 - be), v - 2 * be + 0.5 * min(be, np.pi / 2 - be), xtol=1e-16, rtol=1e-15)
    z = (1 + 1j * R(u2)) * np.exp(1j * (u2 - v))
    return float(R(v) - z.imag)


def report(N, p, delta, **kw):
    s = solve(N, p, delta, verbose=False, **kw); R = Rfun(s); per, be = s['per'], s['be']
    v = np.linspace(0, 2 * per, 23)[:-1] + 0.0123
    l0 = np.array([chord(R, x, be) for x in v]); l1 = np.array([chord(R, x + per, be) for x in v])
    uu = np.linspace(0, 2 * np.pi, 4001); Ru = R(uu); h = 1e-4
    dR = (R(uu + h) - R(uu - h)) / (2 * h); d2 = (R(uu + h) - 2 * Ru + R(uu - h)) / h ** 2
    curv = 1 + (dR * (1 + dR) - Ru * d2) / (Ru ** 2 + (1 + dR) ** 2)              # 1+omega' in Lemma 2.1; > 0: convex
    ini = solve(N, p, delta, steps=1, verbose=False, **kw); R0 = Rfun({**ini, 'a': np.eye(1, len(s['m']))[0] * delta * 4 / N / s['k'],
                                                                 'b': 0 * s['b'], 'Lam': 0.0})
    d0 = max(abs(chord(R0, x + per, be) - chord(R0, x, be)) for x in v)
    amp = np.hypot(s['a'], s['b']) * s['m'] * s['k'] / s['c2']
    print(f"N={N:2d} p={p} delta={delta}: Newton " + " ".join(f"{x:.0e}" for x in s['hist'])
          + f"\n     max|l_K(v+varpi)-l_K(v)| = {np.max(np.abs(l1 - l0)):.2e}  (first guess: {d0:.1e});  variation of l_K: {np.ptp(l0):.2e};"
          + f"\n     max|R-R(.-varpi)| = {np.max(np.abs(R(uu) - R(uu - per))):.3f};  min curvature factor {curv.min():.3f}; min R {Ru.min():.3f};"
          + f"\n     |R(varpi/2)-tan b|, |R(3varpi/2)-tan b| = {R(per / 2) - s['tb']:+.4f} {R(1.5 * per) - s['tb']:+.4f};"
          + "  harmonics of R, m=1,8,16,24,32,48,64: " + " ".join(f"{amp[j - 1]:.0e}" for j in (1, 8, 16, 24, 32, 48, 64)), flush=True)


if __name__ == "__main__":
    print(__doc__)
    for N, p, d in ((4, 1, 0.2), (4, 1, 0.3), (6, 1, 0.2), (6, 1, 0.3), (8, 1, 0.25), (8, 3, 0.05), (10, 3, 0.05), (12, 5, 0.02), (12, 3, 0.05)):
        report(N, p, d, M=96, G=1024, rho=0.3)
