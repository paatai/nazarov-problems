"""Independent checks of Theorem 1.3 (threshold examples) and of the balance in Step 7 of
the proof of Theorem M, for p != 2.

Setting of Section 5 of main.tex: 1 < q = p' <= 2, gamma = pi/q, mu > 0,
    E(zeta) = exp(i mu e^{i pi/q} (-zeta)^q),  F1(zeta) = E(zeta)/(zeta - i)   on the closed lower half-plane,
    B' = mu sin(pi/q),  H* = sin^{1-q}(pi/q),  B* = (2 pi)^p / (p (q mu H*)^{p/q}).

A. Constants: B*^{1/p} B'^{1/q} = b_2(p) and c_p(B*) sin^q(gamma) = B' (the two log U
   coefficients of Step 7 coincide at the threshold).
B. Jensen's inequality (J) of Lemma 2.4 for H(w) = conj(F1(conj(Z(w)))), Z(w) = e^{i(pi-gamma)} w^{1/q}
   (this is the function of Step 3 for f1 with eps = 0).  log|H| is computed from the definition of F1
   with complex arithmetic, not from a simplified formula.  H has no zeros in the half-disc, so (J)
   must be an identity; the ray term must grow like (B'/pi) log U = (c_p(B*) sin^q gamma / pi) log U and
   the negative-axis term like -(B'/pi) log U.
C. f1 = inverse Fourier transform of F1, computed for x < 0 by a contour integral on Im zeta = -eta(x)
   (eta(x) = maximizer of 2 pi |x| eta - mu H* eta^q) in high precision, compared with a direct
   real-line integral where that is feasible; log|f1(x)| + B*|x|^p must stay bounded above.
"""
import numpy as np
import mpmath as mp
from scipy import integrate

PI = np.pi


def b2(p):
    q = p / (p - 1)
    return 2 * PI * np.sin(PI / q) / (p ** (1 / p) * q ** (1 / q))


def cp(p, B):
    q = p / (p - 1)
    return (p - 1) * (2 * PI / p) ** q * B ** (-1 / (p - 1))


def consts(q, mu=1.0):
    p = q / (q - 1)
    Bp = mu * np.sin(PI / q)
    Hs = np.sin(PI / q) ** (1 - q)
    Bs = (2 * PI) ** p / (p * (q * mu * Hs) ** (p / q))
    return p, Bp, Hs, Bs


# ---------- A ----------
def part_A():
    print("A. constants at the threshold (mu = 1)")
    for q in [1.1, 1.25, 1.5, 1.75, 2.0]:
        p, Bp, Hs, Bs = consts(q)
        g = PI / q
        lhs = Bs ** (1 / p) * Bp ** (1 / q)
        bal = cp(p, Bs) * np.sin(g) ** q
        print(f"   q={q:4.2f} p={p:7.4f}: B'={Bp:.6f} B*={Bs:.6f}  B*^(1/p)B'^(1/q)={lhs:.12f}  b2(p)={b2(p):.12f}  "
              f"c_p(B*) sin^q(gamma)={bal:.12f} vs B'={Bp:.12f}")


# ---------- B ----------
def logabsF1(zeta, q, mu=1.0):
    """log|F1(zeta)| for Im zeta <= 0, branch (-zeta)^q = r^q e^{i q theta}, theta in [0, pi]."""
    mz = -zeta
    r = abs(mz)
    th = np.angle(mz)
    if th < 0:          # Im(-zeta) = 0 with Re(-zeta) > 0 can give -0.0; theta must be in [0, pi]
        th = -th if abs(th) < 1e-15 else th + 2 * PI
    logE = (1j * mu * np.exp(1j * PI / q) * r ** q * np.exp(1j * q * th)).real
    return logE - np.log(abs(zeta - 1j))


def Zmap(w, q):
    g = PI / q
    return np.exp(1j * (PI - g)) * abs(w) ** (1 / q) * np.exp(1j * np.angle(w) / q)


def logabsH(w, q):
    # H(w) = conj(F1(conj(Z(w)))) has |H(w)| = |F1(conj(Z(w)))|
    return logabsF1(np.conj(Zmap(w, q)), q)


def kU(u, U):
    return (U * U - 1) * (U * U - u * u) / (PI * (1 + u * u) * (U ** 4 + u * u))


def aU(t, U):
    Y = 0.5 * (U - 1 / U)
    return Y * np.sin(t) / (PI * (np.cos(t) ** 2 + Y * Y))


def jensen_terms(q, U):
    def quad_log(fun, a, b):
        # integrate over [a, b] subset (0, U] in the variable s = log u
        val, err = integrate.quad(lambda s: fun(np.exp(s)) * np.exp(s), np.log(a), np.log(b),
                                  limit=4000, epsabs=1e-13, epsrel=1e-13)
        return val
    pos = integrate.quad(lambda u: logabsH(u + 0j, q) * kU(u, U), 0, 1, limit=400, epsabs=1e-14)[0] \
        + quad_log(lambda u: logabsH(u + 0j, q) * kU(u, U), 1, U)
    neg = integrate.quad(lambda u: logabsH(-u + 0j, q) * kU(u, U), 0, 1, limit=400, epsabs=1e-14)[0] \
        + quad_log(lambda u: logabsH(-u + 0j, q) * kU(u, U), 1, U)
    arc = integrate.quad(lambda t: logabsH(U * np.exp(1j * t), q) * aU(t, U), 0, PI, limit=4000,
                         epsabs=1e-12, epsrel=1e-13)[0]
    return pos, neg, arc


def part_B():
    print("B. Jensen identity (J) and the two log U coefficients for the threshold example, mu = 1")
    Us = [1e1, 1e2, 1e4, 1e6, 1e8]
    for q in [1.25, 1.5, 1.75, 2.0]:
        p, Bp, Hs, Bs = consts(q)
        lhs = logabsH(1j, q)
        rows = []
        for U in Us:
            pos, neg, arc = jensen_terms(q, U)
            rows.append((U, pos, neg, arc, pos + neg + arc - lhs))
        print(f"   q={q:4.2f} (p={p:.4f}): log|H(i)|={lhs:.10f}; B'/pi={Bp / PI:.6f}; c_p(B*)sin^q(gamma)/pi={cp(p, Bs) * np.sin(PI / q) ** q / PI:.6f}")
        for U, pos, neg, arc, d in rows:
            print(f"      U={U:8.0e}: ray={pos:12.6f} neg={neg:13.6f} arc={arc:10.6f}  (J) rhs-lhs={d: .2e}")
        sl_pos = (rows[-1][1] - rows[-3][1]) / (np.log(Us[-1]) - np.log(Us[-3]))
        sl_neg = -(rows[-1][2] - rows[-3][2]) / (np.log(Us[-1]) - np.log(Us[-3]))
        print(f"      slopes in log U between 1e4 and 1e8: ray={sl_pos:.6f}, -neg={sl_neg:.6f}  (both should be B'/pi={Bp / PI:.6f})")


# ---------- C ----------
def f1_contour(x, q, mu=1, dps=50, nw=40, npan=320, with_pole=True):
    """f1(x) for x<0 via int F1(xi - i eta) e^{2 pi i x (xi - i eta)} d xi on the horizontal line through the
    saddle point z_s of phi(z) = log E(z) + 2 pi i x z; panels of a quarter of the Gaussian width
    |phi''(z_s)|^{-1/2} on [Re z_s - nw*width, Re z_s + nw*width], plus the two tails.
    Returns log|f1(x)| + B*|x|^p (log|f(x)| + B*|x|^p for f = inverse transform of E if with_pole=False)."""
    mp.mp.dps = dps
    p, Bp, Hs, Bs = consts(q, mu)
    q_ = mp.mpf(q)
    X = mp.mpf(x)
    p_ = q_ / (q_ - 1)
    Hs_ = mp.sin(mp.pi / q_) ** (1 - q_)
    Bs_ = (2 * mp.pi) ** p_ / (p_ * (q_ * mu * Hs_) ** (p_ / q_))
    eta = (2 * mp.pi * abs(X) / (q_ * mu * Hs_)) ** (1 / (q_ - 1))
    c = 1j * mu * mp.exp(1j * mp.pi / q_)
    phi = lambda z: c * mp.exp(q_ * mp.log(-z)) + 2j * mp.pi * X * z   # Im(-z) > 0: arg in (0, pi)
    zs = mp.mpc(-eta / mp.tan(mp.pi / q_), -eta)
    width = 1 / mp.sqrt(abs(c * q_ * (q_ - 1) * mp.exp((q_ - 2) * mp.log(-zs))))
    shift = Bs_ * abs(X) ** p_

    def integrand(xi):
        z = mp.mpc(xi, -eta)
        v = mp.exp(phi(z) + shift)
        return v / (z - 1j) if with_pole else v

    a, b = zs.real - nw * width, zs.real + nw * width
    pts = [a + (b - a) * k / npan for k in range(npan + 1)]
    val = mp.quad(integrand, pts) + mp.quad(integrand, [b, b + 10 * (b - a), mp.inf]) \
        + mp.quad(integrand, [mp.ninf, a - 10 * (b - a), a])
    return float(mp.log(abs(val))), float(mp.re(phi(zs)) + shift)


def f1_direct(x, q, mu=1, dps=60):
    """f1(x) by the real-line integral (only for moderate |x|, where cancellation is mild)."""
    mp.mp.dps = dps
    p, Bp, Hs, Bs = consts(q, mu)
    q_ = mp.mpf(q)
    X = mp.mpf(x)
    c = 1j * mu * mp.exp(1j * mp.pi / q_)

    def F1(xi):
        if xi < 0:
            logE = c * (-xi) ** q_                   # theta = 0
        else:
            logE = c * xi ** q_ * mp.exp(1j * q_ * mp.pi)   # theta = pi
        return mp.exp(logE) / (xi - 1j)

    integrand = lambda xi: F1(xi) * mp.exp(2j * mp.pi * X * xi)
    val = mp.quad(integrand, [mp.ninf, -20, -5, -1, 0, 1, 5, 20, mp.inf], maxdegree=10)
    return float(mp.log(abs(val)) + mp.mpf(Bs) * abs(X) ** (q_ / (q_ - 1)))


def part_C():
    print("C. f1 on R_-: L(x) = log|f1(x)| + B*|x|^p (must stay bounded above), mu = 1")
    stored_r2 = {1.25: [-0.8296, -2.6342, -4.4369, -5.0643], 1.5: [-0.2856, -1.1444, -2.1334, -2.7272],
                 2.0: [-0.4368, -0.8760, -1.4224, -1.7764]}
    stored_r2_ratio = {1.25: 471.50470, 1.5: 31.73817, 2.0: 9.80601}
    for q in [1.25, 1.5, 1.75, 2.0]:
        p, Bp, Hs, Bs = consts(q)
        xs = [-0.5, -1.0, -2.0, -3.0, -4.0, -6.0] if q > 1.3 else [-0.5, -1.0, -2.0, -3.0, -4.0]
        res = [f1_contour(x, q) for x in xs]
        vals = [r[0] for r in res]
        d = f1_direct(-0.5, q)
        line = ", ".join(f"{x:+.1f}:{v:.6f}" for x, v in zip(xs, vals))
        print(f"   q={q:4.2f} (p={p:.4f}, B*={Bs:.6f}): {line}")
        print(f"      saddle value check: max |Re phi(z_s) + B*|x|^p| = {max(abs(r[1]) for r in res):.1e} (should be 0)")
        print(f"      contour vs direct real-line integral at x=-0.5: {vals[0]:.8f} vs {d:.8f}")
        v2 = f1_contour(-3.0, q, nw=80, npan=1280)[0]
        print(f"      x=-3 with doubled range and 4x panels: {v2:.6f}")
        if q in stored_r2:
            print(f"      stored values of the paper's r2 program at x=-0.5,-1,-2,-3: {stored_r2[q]}")
        print(f"      max over the sampled x: {max(vals):.6f}")
        LE = f1_contour(-3.0, q, with_pole=False)[0]
        ratio = Bs - LE / 3.0 ** p
        msg = f"; r2 prints {stored_r2_ratio[q]:.5f}" if q in stored_r2_ratio else ""
        print(f"      f = inverse transform of E (no pole factor): -log|f(-3)|/3^p = {ratio:.5f} vs B* = {Bs:.5f}{msg}")


if __name__ == "__main__":
    part_A()
    part_B()
    part_C()
