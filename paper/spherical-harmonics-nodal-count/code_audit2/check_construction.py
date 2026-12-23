# Test of the construction of Section 8 at fixed degrees n = 28 k (floating point, evidence only).
# g = Y_m - delta Y_n + eps Y_k with m = 14 k and delta, eps exactly as in (e:g).
# eps is about 2^(-n), so every term is stored as (sign, logarithm).  Near a corner of a cell the product sin(psi) cos(p phi) is computed from the
# distances to the corner; it is exactly 0 at the corner.  A first version without this scaling underflowed and tested nothing.
# For each k the parameters theta_B, theta_a, theta_b are chosen inside the conditions of the paper, then the program tests
#   (A1), (A2), (A3);  psi increasing;  |p_j| >= alpha_j/nu |sin psi|  (Lemma l:prufer);
#   the sign of g at sampled points of the boundary and at the centre of the octagon of every index i (Lemmas l:band and l:caps);
# and it counts the octagons and compares their number with m^2+m.
import sys
import numpy as np

THS = 0.0970632485                                           # theta_*
q4 = np.pi / 4


def leg(n, j, t):
    """b, db, lg with P_n^j(cos t) = b exp(lg), (d/dt) P_n^j(cos t) = db exp(lg), up to one constant that does not depend on t"""
    x, s = np.cos(t), np.sin(t)
    a, b, lg = np.zeros_like(t), np.ones_like(t), j * np.log(s)
    for l in range(j, n):
        a, b = b, ((2 * l + 1) * x * b - (l + j) * a) / (l - j + 1)
        if l % 40 == 0:
            c = np.maximum(np.abs(a), np.abs(b)); a, b, lg = a / c, b / c, lg + np.log(c)
    return b, (n * x * b - (n + j) * a) / s, lg


class Ferrers:
    def __init__(self, n, j):
        self.n, self.j, self.nu = n, j, n + .5
        self.mu = np.sqrt(j * j - .25) / self.nu
        self.tau, self.alpha = np.arcsin(self.mu), 2 / np.pi * np.sqrt(self.mu)
        g = np.linspace(self.tau * .98, np.pi / 2, 60001)
        b, _, lg = leg(n, j, g)
        self.M = (np.log(np.abs(b) + 1e-300) + lg).max()

    def Q(self, t): return self.nu ** 2 * (1 - self.mu ** 2 / np.sin(t) ** 2)

    def A1(self, t):                                         # Q^(1/2) - |Q'|/(4Q) > 0 ?
        Q, dQ = self.Q(t), 2 * self.nu ** 2 * self.mu ** 2 * np.abs(np.cos(t)) / np.sin(t) ** 3
        return (Q > 0) & (np.sqrt(np.abs(Q)) > dQ / (4 * np.abs(Q)))

    def logp(self, t):
        b, _, lg = leg(self.n, self.j, t)
        return np.sign(b), np.log(np.abs(b) + 1e-300) + lg - self.M

    def prufer(self, t):
        """psi and the logarithm of the amplitude A in p = A sin(psi)"""
        b, db, lg = leg(self.n, self.j, t)
        rs = np.sqrt(np.sin(t))
        u, v = rs * b, rs * (db + b * np.cos(t) / (2 * np.sin(t))) / np.sqrt(self.Q(t))
        psi = np.unwrap(np.arctan2(u, v))
        return psi, np.log(np.hypot(u, v) / rs) + lg - self.M


def boundary(b, p, N=33):
    """boundary of an octagon: psi - i pi, log|chi| with chi = sin(psi) cos(p phi), and x = distance to the nearest of phi_l, phi_{l+1} if on a cut or a
    horizontal side, otherwise phi - phi_l.  On the whole boundary the sign of chi is opposite to the sign of the cell."""
    out = []
    t = np.linspace(-1, 1, 2 * N + 1)
    with np.errstate(divide='ignore'):
        for c in (0, np.pi):                                 # four cuts; t = 0 is the corner
            for s in (1, -1):
                out.append((c + q4 * t, np.log(np.abs(np.sin(q4 * t))) + np.log(np.abs(np.sin(p * b * t))), s * b * t))
        for c in (-q4, np.pi + q4):                          # sides psi = const
            x = np.linspace(b, np.pi / p - b, 8 * N)
            out.append((np.full_like(x, c), np.log(np.sin(q4)) + np.log(np.sin(p * x)), x))
        for s in (1, -1):                                    # sides phi = const
            y = np.linspace(q4, np.pi - q4, 8 * N)
            out.append((y, np.log(np.sin(y)) + np.log(np.sin(p * b)), np.full_like(y, b)))
    return [np.concatenate(z) for z in zip(*out)]


def indices(psi):
    return [i for i in range(int(np.floor(psi[0] / np.pi)) - 1, int(psi[-1] / np.pi) + 2) if i * np.pi - q4 >= psi[0] and (i + 1) * np.pi + q4 <= psi[-1]]


def test(k):
    n, m = 28 * k, 14 * k
    nu, b = n + .5, np.pi / (8 * m)
    Fm, Fk = Ferrers(n, m), Ferrers(n, k)
    delta = Fm.alpha / (4 * nu) * np.sin(q4) * np.sin(np.pi / 8)
    ld = np.log(delta)
    # theta_B: as large as possible without losing the first pair of zeros of p_m
    t = np.linspace(np.pi / 6 + 1e-7, np.pi / 6 + 12 / nu ** (2 / 3), 40001)
    t = t[Fm.A1(t)]
    psi, _ = Fm.prufer(t)
    first = np.pi * np.ceil(psi[0] / np.pi)
    thB = np.interp(first - q4 - 1e-3, psi, t)
    leps = ld - np.log(2) + n * np.log(np.sin(thB))
    # theta_a and theta_b
    t = np.linspace(np.arcsin(1 / 28) + 1e-7, THS - 1e-7, 40001)
    ok = Fk.A1(t)
    tha = t[np.argmax(ok)]
    lpm = Fm.logp(t)[1]
    lhs = np.logaddexp(lpm, ld + n * np.log(np.sin(t)))
    rhs = leps + np.log(Fk.alpha / nu * np.sin(q4) * np.sin(np.pi / 112))
    good = (lhs < rhs) & (t >= tha)
    thb = t[np.nonzero(good)[0].max()]
    print('n = %d (k = %d, m = %d): eta = %.5f, theta_a = %.5f, theta_b = %.5f, log10(eps) = %.1f' % (n, k, m, thB - np.pi / 6, tha, thb, leps / np.log(10)))
    # conditions
    tB, tC = np.linspace(thB, np.pi - thB, 400001), np.linspace(tha, thb, 100001)
    sm, lpm = Fm.logp(tC)
    A3 = np.logaddexp(lpm, ld + n * np.log(np.sin(tC))) - rhs
    psB, lAB = Fm.prufer(tB)
    psC, lAC = Fk.prufer(tC)
    print('   (A1) %s %s; (A2) %s; (A3) max of log(left/right) = %.3f (< 0); p_m > 0 on I_a: %s; psi increasing: %s %s' % (
        Fm.A1(tB).all(), Fk.A1(tC).all(), thb < Fm.tau, A3.max(), (sm > 0).all(), (np.diff(psB) > 0).all(), (np.diff(psC) > 0).all()))
    print('   amplitude / (alpha_j/nu): min %.2f for j = m on I_B, min %.2f for j = k on I_a (>= 1)' % (
        np.exp(lAB.min()) * nu / Fm.alpha, np.exp(lAC.min()) * nu / Fk.alpha))
    # band: a negative cell, g / (delta sin^n theta) from below, the third term is replaced by -eps
    y, lchi, x = boundary(b, m)
    I, worst, cen = indices(psB), np.inf, np.inf
    for i in I:
        th = np.interp(i * np.pi + y, psB, tB)
        ls = n * np.log(np.sin(th))
        main = np.exp(np.minimum(np.interp(th, tB, lAB) + lchi - ld - ls, 600))
        gg = main + np.cos(n * x) - np.exp(leps - ld - ls)   # cos(n phi) = -cos(n x), x = distance to a zero of cos(m phi)
        worst = min(worst, gg.min())
        tc = np.interp((i + .5) * np.pi, psB, tB)
        cen = min(cen, np.exp(np.interp(tc, tB, lAB) - ld) - 1 - np.exp(leps - ld))
    band = m * len(I)
    # caps: a positive cell, -g / (largest of the three terms), and the size of G at the boundary
    y, lchi, x = boundary(b, k)
    J, neg, cenc = indices(psC), True, np.inf
    for i in J:
        th = np.interp(i * np.pi + y, psC, tC)
        lk = leps + np.interp(th, tC, lAC) + lchi            # log of -eps Y_k on the boundary
        lm, ln = np.interp(th, tC, lpm), ld + n * np.log(np.sin(th))
        L = np.maximum(np.maximum(lk, lm), ln)
        cm, cn = np.cos(m * x), np.cos(n * x)                # cos(m phi) = -cos(m x), cos(n phi) = cos(n x)
        minus_g = np.exp(lk - L) + np.exp(lm - L) * cm + np.exp(ln - L) * cn
        neg = neg and (minus_g > 1e-9).all()
        tc = np.interp((i + .5) * np.pi, psC, tC)
        G = np.logaddexp(np.interp(tc, tC, lpm), ld + n * np.log(np.sin(tc)))
        cenc = min(cenc, leps + np.interp(tc, tC, lAC) - G)
    caps = 2 * k * len(J)
    print('   band: %d indices; min of g/(delta sin^n) on the boundaries %.3f (> 0); min of -g/delta at the centres %.2f (> 0)' % (len(I), worst, cen))
    print('   caps: %d indices; g < 0 on all boundaries: %s; min of log(eps Y_k/|G|) at the centres %.2f (> 0)' % (len(J), neg, cenc))
    tot = band + caps
    print('   octagons %d + %d = %d;  m^2+m = %d;  octagons - (m^2+m) = %d;  octagons/n^2 = %.6f' % (band, caps, tot, m * m + m, tot - m * m - m, tot / n ** 2))
    return tot > m * m + m


for a in sys.argv[1:] or ['60', '100', '200', '400']:
    test(int(a))
print('limit of octagons/n^2: 1/4 + c_0 = 0.251082')
