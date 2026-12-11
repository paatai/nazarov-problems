"""Hostile audit J: numerical checks (evidence only) of Lemma J.B and Proposition J.D of constructor_J.md.

Independent implementation (no code from code_J):
  * Phi_1(y) = zeta(b, y0) - zeta(b, 1 - y0) (Hurwitz, mpmath), y0 = y mod 1  (paper, Lemma periodic (i));
  * Vt(z) = -[zeta(b-1, z0) + zeta(b-1, 1-z0) - 2 zeta(b-1)]/(1-b), z0 = z mod 1, a closed form whose derivative is
    -Phi_1 and which vanishes at 0 (constructor_J uses Euler-Maclaurin instead); cross-checked against the series
    V + sum_m h_m of Lemma J.A.
Test measure: a 1-periodic discrete measure with n random atoms per period (NOT reflectionless), so that all three
quantities below are non-trivial:
  (A) l_nu(g) computed from Lemma local (b) directly: finite double sum over J_R x J_R plus the tail
      sum_{x notin J_R} w_x k(g nu)(x), summed over 2*10^5 periods (g has zero mean and zero first moment, so the
      tail is O(M^{-1-b}));
  (B) the periodised double integral of Lemma J.B: -1/2 sum_{i,j} w_i w_j Phi_1(x_i - x_j)(phi_g(x_i) - phi_g(x_j));
  (C) e'(0) for e(eps) = E(T_eps o Q), T_eps = id + eps*phi_g, by central differences of the energy
      E = 1/2 sum_{i,j} w_i w_j Vt(x_j - x_i)  (Proposition J.D).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
rng = np.random.default_rng(20261211)


def k(t, b):
    t = np.asarray(t, dtype=float)
    with np.errstate(divide="ignore"):
        return np.where(t == 0, 0.0, np.sign(t) * np.abs(t) ** (-b))


def Phi1(y, b):
    y0 = mp.mpf(y) - mp.floor(y)
    if y0 == 0:
        return mp.mpf(0)
    return mp.zeta(b, y0) - mp.zeta(b, 1 - y0)


def Vt(z, b):
    z0 = mp.mpf(z) - mp.floor(z)
    if z0 == 0:
        return mp.mpf(0)
    return -(mp.zeta(b - 1, z0) + mp.zeta(b - 1, 1 - z0) - 2 * mp.zeta(b - 1)) / (1 - b)


def Vt_series(z, b, M=200000):
    """Lemma J.A: V(z) + sum_{m>=1} h_m(z), h_m(z) = V(z+m) + V(z-m) - 2V(m), V = -|z|^{1-b}/(1-b);
    tail m > M by the expansion h_m(z) ~ V''(m) z^2 = b z^2 m^{-1-b}/(1-b) * (1-b) ... summed by an integral."""
    V = lambda u: -abs(u) ** (1 - b) / (1 - b)
    m = np.arange(1, M + 1, dtype=float)
    h = (-(np.abs(z + m) ** (1 - b)) - np.abs(z - m) ** (1 - b) + 2 * m ** (1 - b)) / (1 - b)
    # V''(u) = b |u|^{-1-b}; h_m(z) = V''(m) z^2 + O(z^4 m^{-3-b})
    tail = b * z * z * (M + 0.5) ** (-b) / b
    return V(z) + h.sum() + tail


def bump(t, c, r):
    """Lipschitz tent function centred at c with half-width r."""
    return np.maximum(0.0, 1.0 - np.abs(t - c) / r)


def run(b, n=5, seed=0):
    rng = np.random.default_rng(seed)
    x = np.sort(rng.uniform(0, 1, n))
    w = rng.uniform(0.2, 1.0, n)
    w /= w.sum()
    # g = sum_j a_j * tent_j, tents of half-width 0.7 at centres in [-1, 2]; choose coefficients so that
    # sum w g = 0 and sum w g x = 0 (over all periodic copies), plus a random component.
    centres = np.array([-0.6, 0.1, 0.45, 0.9, 1.6])
    rr = 0.7
    pts = (x[None, :] + np.arange(-3, 4)[:, None]).ravel()
    wts = np.tile(w, 7)
    B = np.stack([bump(pts, c, rr) for c in centres], axis=1)  # values at atoms in [-3,4)
    a = rng.normal(size=len(centres))
    cons = np.stack([wts @ B, (wts * pts) @ B])               # 2 x 5 constraint matrix
    # project a onto the null space of cons
    P = np.eye(len(centres)) - cons.T @ np.linalg.solve(cons @ cons.T, cons)
    a = P @ a
    g = lambda t: sum(ai * bump(t, c, rr) for ai, c in zip(a, centres))
    gv = g(pts)
    assert abs(wts @ gv) < 1e-12 and abs((wts * pts) @ gv) < 1e-12

    # (A) Lemma local (b) with J = (-R, R), R = 5 (supp g in [-1.3, 2.3])
    R = 5
    inJ = (pts > -R) & (pts < R)
    # all atoms in J: periods -5..4
    ptsJ = (x[None, :] + np.arange(-R, R)[:, None]).ravel()
    wJ = np.tile(w, 2 * R)
    gJ = g(ptsJ)
    D = ptsJ[:, None] - ptsJ[None, :]
    dbl = 0.5 * np.sum(wJ[:, None] * wJ[None, :] * k(D, b) * (gJ[None, :] - gJ[:, None]))
    sup = np.abs(gv) > 0
    ys, wy, gy = pts[sup], wts[sup], gv[sup]
    tail = 0.0
    Mp = 200000
    for side in (+1, -1):
        for start in range(0, Mp, 20000):
            per = np.arange(start, start + 20000)
            if side > 0:
                per = per + R          # periods R, R+1, ...
            else:
                per = -per - R - 1     # periods -R-1, -R-2, ...
            X = (x[None, :] + per[:, None]).ravel()
            WX = np.tile(w, len(per))
            kg = (k(X[:, None] - ys[None, :], b) * (wy * gy)[None, :]).sum(axis=1)
            tail += WX @ kg
    ellA = dbl + tail

    # (B) Lemma J.B
    phig = lambda t: sum(g(t + m) for m in range(-6, 7))
    ph = phig(x)
    ellB = mp.mpf(0)
    for i in range(n):
        for j in range(n):
            ellB += w[i] * w[j] * Phi1(x[i] - x[j], b) * (ph[i] - ph[j])
    ellB = -ellB / 2

    # (C) first variation of E along T_eps = id + eps*phi_g
    def E(eps):
        y = x + eps * phig(x)
        s = mp.mpf(0)
        for i in range(n):
            for j in range(n):
                s += w[i] * w[j] * Vt(y[j] - y[i], b)
        return s / 2
    eps = 1e-5
    ellC = (E(eps) - E(-eps)) / (2 * eps)
    return float(ellA), float(ellB), float(ellC)


if __name__ == "__main__":
    for b in (0.3, 0.5, 0.8):
        z = 0.237
        print(f"beta={b}: Vt closed form {float(Vt(z, b)):.10f}  series (Lemma J.A) {Vt_series(z, b):.10f}  "
              f"Vt(z+1)-Vt(z)={float(Vt(z + 1, b) - Vt(z, b)):.1e}  Vt(-z)-Vt(z)={float(Vt(-z, b) - Vt(z, b)):.1e}")
        for seed in range(3):
            A, Bv, Cv = run(b, n=5, seed=seed)
            print(f"  seed {seed}: (A) Lemma local(b) {A:+.9f}   (B) Lemma J.B {Bv:+.9f}   (C) e'(0) {Cv:+.9f}   "
                  f"|A-B|={abs(A - Bv):.1e} |B-C|={abs(Bv - Cv):.1e}", flush=True)
