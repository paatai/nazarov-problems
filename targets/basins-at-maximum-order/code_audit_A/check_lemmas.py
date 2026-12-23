# Curated by Paata Ivanisvili
"""Lemmas 6, 8, 9 with the parameter relations of the proof: n = ceil(8 log Q), theta = 1/(2Q^2), theta_1 = theta/n^2.
Lambda = b + V + phi_h with the exact phi_h (that is tau = 0) and bars cut at |s| = 26 (first argument; with a cut at 14 the ends spoil
Lemma 6 at |x| = 9: e^{-25/2} is much larger than theta e^{-9}; in the proof the ends have distance >= R_j).  Main bar: g odd, g' = mu + theta e^{-|s|};
child: G' = mu' + theta_1 e^{-|v|}.  Reported: min of -U_x/(mu+theta e^{-|x|}) on the main crest (Lemma 6), of
-U_y/(mu'+theta_1 e^{-|y|}) on the axis of the child, 1 <= y <= 9 (Lemma 8), and the minimum of |grad U| relative to the same
quantity in the strip |x| <= 2w(y) (Lemma 9(b)).  Control experiments: theta_1 = mu' = 0 (no slope on the child), and
g even instead of odd (then the main bar would act in first order)."""
import sys
import numpy as np

CUT = float(sys.argv[1]) if len(sys.argv) > 1 else 26.0
s = np.arange(-CUT, CUT + 1e-4, 0.005)
W = np.full(len(s), 0.005); W[0] = W[-1] = 0.0025
C0 = 1 / np.sqrt(2 * np.pi)


def grad(z, n, h, g, G):
    """returns U_x + i U_y for Lambda = b + V + phi_h; factors e^{lead} removed."""
    X = z * z
    lead = np.maximum(X.real / 2, -h - X.real / 2)[:, None]
    kb = np.exp(z[:, None] * s - s * s / 2 - g - lead) * W * C0
    kv = np.exp(-1j * z[:, None] * s - s * s / 2 - G - h - lead) * W * C0          # k_{iv}(z) = exp(-i v z - v^2/2)
    b, db = kb.sum(1), (kb * s).sum(1)
    V, dV = kv.sum(1), (kv * (-1j * s)).sum(1)
    L = lead[:, 0]
    E = np.exp(np.clip((n * (X + h)).real, -600, 600) + 1j * (n * (X + h)).imag)
    lt = np.where((X + h).real > 0, X / 2 + np.log1p(1 / E) / n, -h - X / 2 + np.log1p(E) / n)
    T = np.exp(lt - L)
    dT = T * (z - 2 * z / (1 + E))
    e1, e2 = np.exp(X / 2 - L), np.exp(-h - X / 2 - L)
    lam = b + V + T - e1 - e2
    dlam = db + dV + dT - z * e1 + z * e2
    return np.conj(dlam / lam) - z


def run(Q, h, th1=None, mup=None, odd=True):
    n = int(np.ceil(8 * np.log(Q)))
    th = 1 / (2 * Q ** 2)
    th1 = th / n ** 2 if th1 is None else th1
    mup = th1 / 20 if mup is None else mup
    mu = mup / Q
    a = np.abs(s)
    g = mu * s + th * (1 - np.exp(-a)) * (np.sign(s) if odd else 1)
    G = mup * a + th1 * (1 - np.exp(-a))
    x = np.arange(-9, 9.001, 0.05) + 0j
    m = grad(x, n, h, g, G)
    r6 = np.min(-m.real / (mu + th * np.exp(-np.abs(x.real))))
    y = np.arange(1, 9.001, 0.05)
    nu = (th / n ** 2 / 20 + th / n ** 2 * np.exp(-y)) if mup == 0 else mup + th1 * np.exp(-y)
    c = grad(1j * y, n, h, g, G)
    r8 = np.min(-c.imag / nu)
    vp = n ** -4.0
    r9 = np.inf
    for f in (-2, -1, -.3, -.1, -.03, -.01, .01, .03, .1, .3, 1, 2):
        w = vp / (1 + y)
        gg = grad(f * w + 1j * y, n, h, g, G)
        r9 = min(r9, np.min(np.abs(gg) / nu))
    return n, th, th1, r6, r8, r9


if __name__ == "__main__":
    print("   Q     h    n   theta     theta_1    Lemma 6   Lemma 8   Lemma 9(b)")
    for Q in (30, 100, 300, 1000):
        for h in (1.4, 2.0, 2.6):
            print("%5d  %.1f %4d  %.2e  %.2e   %.3f    %.3f     %.3f" % ((Q, h) + run(Q, h)))
    print("controls (Q = 100, h = 2): Lemma 8 ratio")
    print("   no slope on the child: %.3f" % run(100, 2.0, th1=0.0, mup=0.0)[4])
    print("   g even near the junction (first order effect): %.3f" % run(100, 2.0, odd=False)[4])
    from math import log
    print("thresholds (n = 8 log Q, L = log Q):  smallest integer L with")
    for lab, f in (("lambda < varpi^2/4   (Prop. 11)", lambda L: -1.5 * L + 8 * log(8 * L) + log(4)),
                   ("n^6 theta < 1/100    (Lemma 9)", lambda L: 6 * log(8 * L) - 2 * L - log(2) + log(100)),
                   ("2 n^3/Q^2 < 1/100    (Lemma 8)", lambda L: 3 * log(8 * L) - 2 * L + log(200)),
                   ("n Q^{-2} < lambda/100 (Lemma 7)", lambda L: log(8 * L) - L / 2 + log(100)),
                   ("2 e^5/Q < 1/2         (Lemma 13)", lambda L: 5 + log(4) - L)):
        L = next(l for l in range(2, 1000) if all(f(k) < 0 for k in range(l, 1000)))
        print("   %-34s L >= %d" % (lab, L))
