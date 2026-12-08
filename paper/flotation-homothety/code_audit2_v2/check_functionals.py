"""Paper audit 2 (v2): independent numerical checks of Sections 5.2-5.5 on test bodies h_s = 1 + s f.

Chord endpoints beta_+(theta,u;s) are found by vectorised Newton on
G(beta) = h_s(beta) cos(beta-theta) - h_s'(beta) sin(beta-theta) - u  in (theta, theta+pi),
b = h_s(beta) S + h_s'(beta) C,  d^2b/du^2 = -1/(r_s(beta) S^3).
Phi_lambda = (1/2) int_0^h ell(theta, lambda v) dv,  Phi_0 = h b(theta,0),
E_lambda = (1/4) int_0^h (h-v)^2 d_u^2 ell(theta, lambda v) dv     (Gauss-Legendre).
Checks:
 1. exact factorisation Phi_lambda - Phi_0 = lambda^2 E_lambda (Lemma 5.3(a)) for a non-small body;
 2. linearisation at the disc: d/ds Phi_lambda = m_k cos(k theta), d/ds Phi_0 = (1+i^k) cos(k theta),
    d/ds E_lambda = lambda^-2 (m_k - 1 - i^k) cos(k theta)  (Lemma 5.4(c), Step B);
 3. Lemma 4.1: F >= F o psi; Lemma 5.5(a): int_0^pi G psi' = int_0^pi (E - E(theta0))(1 - psi');
 4. the bounds of Lemmas 5.2(d), 5.3(b)-(e) against finite-difference values for f with ||f||_{C^4} = 1/10.
"""
import numpy as np

GL_X, GL_W = np.polynomial.legendre.leggauss(60)


class Body:
    """h = 1 + s*f, f = sum_j A_j cos(k_j t) + B_j sin(k_j t) (k_j even)."""

    def __init__(self, modes, s=1.0):
        self.modes = modes  # list of (k, A, B)
        self.s = s

    def fder(self, t, j):
        out = np.zeros_like(t, dtype=float)
        for k, A, B in self.modes:
            # d^j/dt^j [A cos kt + B sin kt]
            ph = j * np.pi / 2
            out += k**j * (A * np.cos(k * t + ph) + B * np.sin(k * t + ph))
        return out

    def h(self, t, j=0):
        return (1.0 if j == 0 else 0.0) + self.s * self.fder(t, j)

    def r(self, t, j=0):
        return self.h(t, j) + self.h(t, j + 2)

    def beta(self, th, u):
        th, u = np.broadcast_arrays(np.asarray(th, float), np.asarray(u, float))
        be = th + np.arccos(np.clip(u, -1, 1))
        for _ in range(60):
            d = be - th
            G = self.h(be) * np.cos(d) - self.h(be, 1) * np.sin(d) - u
            Gb = -self.r(be) * np.sin(d)
            be = be - G / Gb
        d = be - th
        res = self.h(be) * np.cos(d) - self.h(be, 1) * np.sin(d) - u
        assert np.max(np.abs(res)) < 1e-13 and np.all((d > 0) & (d < np.pi))
        return be

    def b(self, th, u):
        be = self.beta(th, u)
        d = be - th
        return self.h(be) * np.sin(d) + self.h(be, 1) * np.cos(d)

    def Xi(self, th, u):
        be = self.beta(th, u)
        return -1.0 / (self.r(be) * np.sin(be - th) ** 3)

    def ell(self, th, u):
        return self.b(th, u) + self.b(th, -u)

    def d2ell(self, th, u):
        return self.Xi(th, u) + self.Xi(th, -u)

    def Phi(self, th, lam):
        H = self.h(th)[:, None]
        v = H * (GL_X[None, :] + 1) / 2
        w = H * GL_W[None, :] / 2
        T = np.repeat(th[:, None], v.shape[1], axis=1)
        return 0.5 * np.sum(w * self.ell(T, lam * v), axis=1)

    def Phi0(self, th):
        return self.h(th) * self.b(th, 0 * th)

    def E(self, th, lam):
        H = self.h(th)[:, None]
        v = H * (GL_X[None, :] + 1) / 2
        w = H * GL_W[None, :] / 2
        T = np.repeat(th[:, None], v.shape[1], axis=1)
        return 0.25 * np.sum(w * (H - v) ** 2 * self.d2ell(T, lam * v), axis=1)

    def psi(self, th):
        return self.beta(th, 0 * th)


def cnorm(body_modes, m, n=20000):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    B = Body(body_modes, 1.0)
    return sum(np.max(np.abs(B.fder(t, j))) for j in range(m + 1))


def mk(k, lam):
    return np.sqrt(1 - lam**2) - np.sin(k * np.arccos(lam)) / (k * lam)


out = []
P = out.append

# ---------- 1. exact factorisation on a far-from-disc body ----------
modes_big = [(2, 0.12, 0.05), (4, 0.015, -0.01), (6, 0.002, 0.003)]
Bbig = Body(modes_big, 1.0)
th = np.linspace(0, np.pi, 37)
assert np.min(Bbig.r(np.linspace(0, 2 * np.pi, 4000))) > 0.1
for lam in [0.6, 0.3, 0.1, 0.01]:
    lhs = Bbig.Phi(th, lam) - Bbig.Phi0(th)
    rhs = lam**2 * Bbig.E(th, lam)
    P(f"1. factorisation, big body, lam={lam:5.2f}: max|Phi_l - Phi_0 - lam^2 E_l| = {np.max(np.abs(lhs - rhs)):.2e}"
      f"  (max|Phi_l-Phi_0| = {np.max(np.abs(lhs)):.3e})")

# ---------- 2. linearisation at the disc ----------
eps = 1e-5
th = np.linspace(0, np.pi, 23)
for lam in [0.2, 0.05]:
    for k in [4, 6, 8, 10, 14]:
        Bp, Bm = Body([(k, 1.0, 0.0)], eps), Body([(k, 1.0, 0.0)], -eps)
        dPhi = (Bp.Phi(th, lam) - Bm.Phi(th, lam)) / (2 * eps)
        dPhi0 = (Bp.Phi0(th) - Bm.Phi0(th)) / (2 * eps)
        dE = (Bp.E(th, lam) - Bm.E(th, lam)) / (2 * eps)
        ik = (-1) ** (k // 2)
        c = np.cos(k * th)
        P(f"2. lam={lam:4.2f} k={k:2d}: |dPhi - m_k cos| = {np.max(np.abs(dPhi - mk(k, lam) * c)):.1e}, "
          f"|dPhi0 - (1+i^k)cos| = {np.max(np.abs(dPhi0 - (1 + ik) * c)):.1e}, "
          f"|dE - lam^-2(m_k-1-i^k)cos| / lam^-2 = {np.max(np.abs(dE - (mk(k, lam) - 1 - ik) * c / lam**2)) * lam**2:.1e};"
          f" m_k/lam^2 = {mk(k, lam) / lam**2:.4f}")

# ---------- 3. Lemma 4.1 and Lemma 5.5(a) on a small non-solution body ----------
modes_small = [(2, 0.0, 0.0), (4, 0.004, 0.002), (6, -0.0015, 0.001), (8, 0.0006, 0.0)]
B1 = Body(modes_small, 1.0)
n = 512
th = np.linspace(0, np.pi, n, endpoint=False)
F = B1.Phi0(th)
ps = B1.psi(th)
Fps = B1.Phi0(ps)
P(f"3. Lemma 4.1: min(F - F o psi) = {np.min(F - Fps):.3e} (>= 0 expected), max = {np.max(F - Fps):.3e}")
lam = 0.15
E = B1.E(th, lam)
Eps = B1.E(ps, lam)
Gf = Eps - E
# psi' = b/(PS) at u = 0, s = 1
d = ps - th
psip = B1.b(th, 0 * th) / (B1.r(ps) * np.sin(d))
psip_fd = (B1.psi(th + 1e-6) - B1.psi(th - 1e-6)) / 2e-6
lhs = np.mean(Gf * psip) * np.pi
for th0 in [0.0, 0.7]:
    rhs = np.mean((E - B1.E(np.array([th0]), lam)[0]) * (1 - psip)) * np.pi
    P(f"   Lemma 5.5(a), theta0={th0}: int G psi' = {lhs:.6e}, int (E-E(theta0))(1-psi') = {rhs:.6e}, diff {abs(lhs - rhs):.1e}")
P(f"   psi' formula b/(PS) vs finite difference: {np.max(np.abs(psip - psip_fd)):.1e};"
  f" int_0^pi G = {np.mean(Gf) * np.pi:.3e}, ||G||_L1 = {np.mean(np.abs(Gf)) * np.pi:.3e} (G changes sign: not a solution)")

# ---------- 4. the bounds of Lemmas 5.2(d), 5.3(b)-(e) ----------
sig0 = 3 / 5
Qm = 0.9 * sig0**3
c1 = 1 / (0.9 * sig0)
c2 = c1**2 * (1.2 * c1 + 2)
c3 = 1 + c1 / 10
c4 = 2 * c1 + (c1**2 + c2) / 10
c5 = c1**2 + c2
c6 = c3 + 3.3 * c1
c7 = c4 + 6 * c1 * c3 + 6.6 * c1**2 + 3.3 * c5
c8 = 2 * c1
c9 = (1 + c8 / 10 + 3.3 * c8) / Qm**2
Xi0, Xi1, Xi2 = 1 / Qm, c6 / Qm**2, c7 / Qm**2 + 2 * c6**2 / Qm**3
cPhi = 4 / 15 + 2 / sig0 + 1.1 / Qm
cE = 1.1 * Xi0 + 1.21 * Xi1 + 1331 / 6000 * Xi2
cEp = 121 / 200 * Xi0 + 1331 / 6000 * c9
cpsi0 = 1 / (0.9 * 9 / 11)
cpsi1 = 2 * cpsi0
P(f"4. own float recomputation: c9={c9:.4f} Xi2={Xi2:.4f} cPhi={cPhi:.4f} cE={cE:.4f} cE'={cEp:.4f}")

rng = np.random.default_rng(20261208)
tests = [
    [(4, 1.0, 0.3), (6, -0.5, 0.2), (2, 0.4, -0.1)],
    [(2, 1.0, 0.0)],
    [(8, 0.2, 1.0), (4, 0.5, 0.0)],
    [(k, *rng.normal(size=2) / k**2) for k in (2, 4, 6, 8, 10, 12)],
]
u0 = 11 / 50
ratios = {}
for modes in tests:
    sc = 0.1 / cnorm(modes, 4)
    modes = [(k, A * sc, B * sc) for k, A, B in modes]
    a = [cnorm(modes, j) for j in range(5)]
    tg = np.linspace(0, np.pi, 41)
    ug = np.linspace(-u0, u0, 9)
    T, U = np.meshgrid(tg, ug)
    T, U = T.ravel(), U.ravel()
    ds = 1e-3
    worst = {}
    for s in [0.0, 0.5, 1.0 - ds]:
        Bs = [Body(modes, s + j * ds) for j in (-1, 0, 1)]
        be = [B.beta(T, U) for B in Bs]
        bb = [B.b(T, U) for B in Bs]
        xi = [B.Xi(T, U) for B in Bs]
        S = np.sin(be[1] - T)
        worst["S>=3/5"] = min(worst.get("S>=3/5", 9), np.min(S) / sig0)
        for name, vals, bound in [
            ("dbeta", (be[2] - be[0]) / (2 * ds), c1 * a[1]),
            ("d2beta", (be[2] - 2 * be[1] + be[0]) / ds**2, c2 * a[1] * a[2]),
            ("db", (bb[2] - bb[0]) / (2 * ds), a[0] / sig0),
            ("d2b", (bb[2] - 2 * bb[1] + bb[0]) / ds**2, 10 * a[1] ** 2 / (9 * sig0**3)),
            ("Xi", xi[1], Xi0),
            ("dXi", (xi[2] - xi[0]) / (2 * ds), Xi1 * a[2]),
            ("d2Xi", (xi[2] - 2 * xi[1] + xi[0]) / ds**2, Xi2 * a[3] ** 2),
        ]:
            worst[name] = max(worst.get(name, 0), np.max(np.abs(vals)) / bound)
        for lam in [0.2, 0.02]:
            ph = [B.Phi(tg, lam) for B in Bs]
            ee = [B.E(tg, lam) for B in Bs]
            worst["d2Phi"] = max(worst.get("d2Phi", 0), np.max(np.abs(ph[2] - 2 * ph[1] + ph[0])) / ds**2 / (cPhi * a[1] ** 2))
            worst["d2E"] = max(worst.get("d2E", 0), np.max(np.abs(ee[2] - 2 * ee[1] + ee[0])) / ds**2 / (cE * a[3] ** 2))
    B1 = Body(modes, 1.0)
    tt = np.linspace(0, np.pi, 400, endpoint=False)
    ps = B1.psi(tt)
    psip = B1.b(tt, 0 * tt) / (B1.r(ps) * np.sin(ps - tt))
    worst["psi-id-pi/2"] = np.max(np.abs(ps - tt - np.pi / 2)) / (cpsi0 * a[1])
    worst["1-psi'"] = np.max(np.abs(1 - psip)) / (cpsi1 * a[2])
    worst["psi'>=9/11"] = np.min(psip) / (9 / 11)
    for lam in [0.2, 0.02]:
        dE = (B1.E(tt + 1e-5, lam) - B1.E(tt - 1e-5, lam)) / 2e-5
        worst["E'"] = max(worst.get("E'", 0), np.max(np.abs(dE)) / (cEp * a[3]))
    P(f"   test f (a0..a4 = {', '.join(f'{x:.4f}' for x in a)}): ratio actual/bound (must be <= 1; for 'S>=3/5' and "
      f"'psi'>=9/11' must be >= 1):")
    P("      " + ", ".join(f"{k} {v:.3g}" for k, v in worst.items()))
    for k, v in worst.items():
        ratios.setdefault(k, []).append(v)
okmax = all(max(v) <= 1 for k, v in ratios.items() if k not in ("S>=3/5", "psi'>=9/11"))
okmin = all(min(ratios[k]) >= 1 for k in ("S>=3/5", "psi'>=9/11"))
P(f"   all bounds respected: {okmax and okmin}")
print("\n".join(out))
