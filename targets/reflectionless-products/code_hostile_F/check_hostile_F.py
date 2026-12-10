"""Hostile audit F: independent numerical checks of constructor_F.md, Theorem I (evidence only, never proof).

Part A  Theorem C (3-periodic, delta in {1/4, -1/5}), far field summed EXACTLY with Hurwitz zeta tails (no truncation):
        decomposition (2.1) at every atom of the windows, window identity (2.2), pressure inequality (2.3) (crude and sharp),
        gap bound (4.1).
Part B  Theorem J (atom + continuous density), translated so that the atom is at 0 and dilated by lam = 1/32 (gap g = lam):
        reflectionlessness W(q) = c on the density part (implementation check), (2.2), (2.3), (4.1), by adaptive quadrature.
Part C  Fifth-pass heavy-atom periodic equilibria (code_E/periodic_gap.py, imported), dilated by 1/8: same checks as Part A.
Part D  Step 4 alone (pure analysis, any measure): Tonelli identity int_0^s P = int h_s dnu and the bound (2.4), on random
        atomic measures clustered at 0.
"""
import os
import sys
import numpy as np
import mpmath as mp
from scipy.integrate import quad

mp.mp.dps = 25
HERE = os.path.dirname(os.path.abspath(__file__))


def kk(x, beta):
    return 0.0 if x == 0 else (1.0 if x > 0 else -1.0) * abs(x) ** (-beta)


def Kbeta(beta):
    return 2 ** beta * max(4 ** beta * 3 ** (1 - beta) / (1 - beta), 2 ** beta)


# ---------------------------------------------------------------- periodic configurations, exact far field
class Periodic:
    """Atoms Ps*(m + th_j) with weights w_j, m in Z (Ps = period after dilation)."""

    def __init__(self, Ps, thetas, ws, beta, T0=2.0):
        self.Ps, self.th, self.w, self.beta, self.T0 = Ps, list(thetas), list(ws), beta, T0
        pos, wts = [], []
        for th, w in zip(self.th, self.w):
            m0 = int(np.floor(-T0 / Ps - th)) - 1
            m1 = int(np.ceil(T0 / Ps - th)) + 1
            for m in range(m0, m1 + 1):
                t = Ps * (m + th)
                if abs(t) <= T0:
                    pos.append(t)
                    wts.append(w)
        o = np.argsort(pos)
        self.pos, self.wts = np.array(pos)[o], np.array(wts)[o]

    def tail(self, q):
        """sum over atoms with |tau| > T0 of w [k(q - tau) - k(-tau)], exactly (Hurwitz zeta, analytic continuation)."""
        b, Ps, u = self.beta, self.Ps, mp.mpf(q) / self.Ps
        tot = mp.mpf(0)
        for th, w in zip(self.th, self.w):
            Mo = int(np.floor(self.T0 / Ps - th)) + 1
            No = int(np.floor(self.T0 / Ps + th)) + 1
            tot += w * (mp.zeta(b, Mo + th) - mp.zeta(b, Mo + th - u))
            tot += w * (mp.zeta(b, No + u - th) - mp.zeta(b, No - th))
        return float(tot * mp.mpf(Ps) ** (-b))

    def tail_abs(self):
        """sum over |tau| > T0 of w |tau|^(-1-beta) (convergent Hurwitz zeta)."""
        b, Ps = self.beta, self.Ps
        tot = mp.mpf(0)
        for th, w in zip(self.th, self.w):
            Mo = int(np.floor(self.T0 / Ps - th)) + 1
            No = int(np.floor(self.T0 / Ps + th)) + 1
            tot += w * (mp.zeta(1 + b, Mo + th) + mp.zeta(1 + b, No - th))
        return float(tot * mp.mpf(Ps) ** (-1 - b))


def window_checks(cfg, label, rs, grid_n=3000):
    b = cfg.beta
    pos, wts = cfg.pos, cfg.wts
    i0 = int(np.argmin(np.abs(pos)))
    assert abs(pos[i0]) < 1e-15
    w = wts[i0]
    c = sum(wt * kk(-t, b) for t, wt in zip(pos, wts) if 0 < abs(t) <= 1)
    midm = (np.abs(pos) > 0.5) & (np.abs(pos) <= 1)
    nearfar = (np.abs(pos) > 1) & (np.abs(pos) <= cfg.T0)
    C_F = 4 ** b * wts[midm].sum() + b / 4 * (4 / 3) ** (1 + b) * (
        np.sum(wts[nearfar] * np.abs(pos[nearfar]) ** (-1 - b)) + cfg.tail_abs())
    C_1 = abs(c) + C_F

    def F(q):
        v = sum(wt * kk(q - t, b) for t, wt in zip(pos[midm], wts[midm]))
        v += sum(wt * (kk(q - t, b) - kk(-t, b)) for t, wt in zip(pos[nearfar], wts[nearfar]))
        return v + cfg.tail(q)

    sel = (pos > 0) & (pos <= 0.25)
    qa, wa = pos[sel], wts[sel]
    Fa = np.array([F(q) for q in qa])
    Lm = (pos >= -0.5) & (pos < 0)
    La = np.array([np.sum(wts[Lm] * (q - pos[Lm]) ** (-b)) for q in qa])
    g = qa.min()
    print(f"[{label}] beta={b}: w={w:.6f}, gap g={g:.5f}, c=W(0)={c:.3e}, C_F={C_F:.3f}, C_1={C_1:.3f}")
    worst = 0.0
    for r in rs:
        win = qa <= r
        qs, wq, Fq, Lq = qa[win], wa[win], Fa[win], La[win]
        Rm = (pos > r) & (pos <= 0.5)
        lhs, rhs, sS = 0.0, 0.0, 0.0
        for q, wqq, f, l in zip(qs, wq, Fq, Lq):
            S = sum(w2 * kk(q - q2, b) for q2, w2 in zip(qs, wq))
            R = np.sum(wts[Rm] * (pos[Rm] - q) ** (-b))
            worst = max(worst, abs(w * q ** (-b) + S + l - R + f - c))
            sS += wqq * S
            lhs += wqq * R
            rhs += wqq * (w * q ** (-b) + l + f - c)
        print(f"   r={r}: {qs.size} window atoms, m(r)={wq.sum():.5f}; sum_q w_q S_r(q)={sS:.1e}; "
              f"(2.2) LHS={lhs:.12f} RHS={rhs:.12f} rel.diff={abs(lhs - rhs) / max(1, abs(lhs)):.1e}")
    print(f"   (2.1) max |w q^-b + S_r + L - R_r + F - c| over window atoms = {worst:.2e}")
    push = w * qa ** (-b) + La + Fa - c
    rs_grid = np.unique(np.concatenate([np.linspace(g, 0.25, grid_n), np.geomspace(g, 0.25, grid_n // 2)]))
    mc, ms, mr = np.inf, np.inf, np.inf
    for r in rs_grid:
        Rm = (pos > r) & (pos <= 0.5)
        P = np.sum(wts[Rm] * (pos[Rm] - r) ** (-b))
        inw = qa <= r
        Q = np.sum(wa[inw] * push[inw]) / np.sum(wa[inw])
        mc = min(mc, P - (w * r ** (-b) - C_1))
        ms = min(ms, P / Q)
        mr = min(mr, P / (w * r ** (-b)))
    print(f"   (2.3) on {rs_grid.size} r in [g,1/4]: min[P-(w r^-b - C_1)]={mc:.3f} (>=0); min P/Q (sharp, >=1)={ms:.12f}; "
          f"min P/(w r^-b)={mr:.4f}")
    if g <= 1 / 16:
        s41 = (pos > g) & (pos <= 0.5)
        integ = np.sum(wts[s41] * np.minimum(1.0, (g / pos[s41]) ** b))
        print(f"   (4.1) w={w:.4f} <= K_b(int min(1,(g/t)^b) dnu + C_1 g^b) = {Kbeta(b) * (integ + C_1 * g ** b):.3f}")
    return worst


def theorem_C(beta, delta, lam):
    z = mp.zeta
    A1 = 3 ** (-beta) * (z(beta, (1 + delta) / 3) - z(beta, (2 - delta) / 3))
    A2 = 3 ** (-beta) * (z(beta, (2 + 2 * delta) / 3) - z(beta, (1 - 2 * delta) / 3))
    a, bb = float(-A2), float(A1)
    assert a > 0 and bb > 0
    th = [0.0, (1 + delta) / 3, (2 - delta) / 3]
    Ps = 3 * lam
    # reflectionless check with the periodic kernel Phi_P (cor:periodic): E(q_i) must all be equal
    def Phi(y):
        y0 = (y / 3) % 1.0
        return 0.0 if y0 == 0 else float(3 ** (-beta) * (z(beta, y0) - z(beta, 1 - y0)))
    offs, ww = [0.0, 1 + delta, 2 - delta], [a, bb, bb]
    E = [sum(wj * Phi(qi - qj) for qj, wj in zip(offs, ww)) for qi in offs]
    print(f"\nTheorem C, beta={beta}, delta={delta}, lam={lam}: a={a:.6f}, b={bb:.6f}; E(q_i) = {[f'{e:.1e}' for e in E]}")
    return Periodic(Ps, th, [a, bb, bb], beta)


# ---------------------------------------------------------------- Theorem J (atom + density)
def theorem_J(beta, lam=1 / 32):
    cb = np.sin(np.pi * beta / 2) / np.pi
    C = (2 - beta) / (2 * beta)
    w = 1.0
    gfac = cb * lam ** (-1 - beta / 2)

    def g_s(t):  # smooth factor: rho(t) = (t - lam)^(beta/2) g_s(t)
        return gfac * (lam / t + C)

    def rho(t):
        return 0.0 if t <= lam else (t - lam) ** (beta / 2) * g_s(t)

    Q = dict(limit=400, epsabs=1e-13, epsrel=1e-12)

    def mass(a, bnd):
        return quad(g_s, lam, bnd, weight='alg', wvar=(beta / 2, 0), **Q)[0] - (
            quad(g_s, lam, a, weight='alg', wvar=(beta / 2, 0), **Q)[0] if a > lam else 0.0)

    c = -quad(lambda t: t ** (-beta) * g_s(t), lam, 1.0, weight='alg', wvar=(beta / 2, 0), **Q)[0]

    def far1(q):  # int_{tau>1} [tau^-b - (tau-q)^-b] rho
        f = lambda t: (t ** (-beta) - (t - q) ** (-beta)) * rho(t)
        return quad(f, 1.0, 50.0, **Q)[0] + quad(f, 50.0, np.inf, **Q)[0]

    def F(q):  # far field from |tau| > 1/2, q in (0, 1/4]
        return quad(lambda t: -(t - q) ** (-beta) * rho(t), 0.5, 1.0, **Q)[0] + far1(q)

    def W(q):  # full field at q in (lam, 1/4]
        left = quad(lambda t: g_s(t), lam, q, weight='alg', wvar=(beta / 2, -beta), **Q)[0]
        right = -quad(lambda t: (t - lam) ** (beta / 2) * g_s(t), q, 1.0, weight='alg', wvar=(-beta, 0), **Q)[0]
        return w * q ** (-beta) + left + right + far1(q)

    print(f"\nTheorem J, beta={beta}: atom w=1 at 0, density on (lam, inf), lam=g={lam}; c=W(0)={c:.10f}")
    dev = max(abs(W(q) - c) for q in [lam * 1.01, 0.04, 0.07, 0.12, 0.2, 0.25])
    print(f"   reflectionless (implementation check): max_q |W(q)-c| over 6 points of (g,1/4] = {dev:.1e}")
    C_F = 4 ** beta * mass(0.5, 1.0) + beta / 4 * (4 / 3) ** (1 + beta) * (
        quad(lambda t: t ** (-1 - beta) * rho(t), 1.0, 50.0, **Q)[0] + quad(lambda t: t ** (-1 - beta) * rho(t), 50.0, np.inf, **Q)[0])
    C_1 = abs(c) + C_F

    def Rr(q, r):
        return quad(lambda t: (t - lam) ** (beta / 2) * g_s(t), r, 0.5, weight='alg', wvar=(-beta, 0), **Q)[0] if q == r else \
            quad(lambda t: (t - q) ** (-beta) * rho(t), r, 0.5, **Q)[0]

    for r in [0.05, 0.1, 0.25]:
        mr = mass(lam, r)
        lhs = quad(lambda q: rho(q) * Rr(q, r), lam, r, limit=200, epsabs=1e-11, epsrel=1e-10)[0]
        rhs = quad(lambda q: rho(q) * (w * q ** (-beta) + F(q) - c), lam, r, limit=200, epsabs=1e-11, epsrel=1e-10)[0]
        P = Rr(r, r)
        print(f"   r={r}: m(r)={mr:.6f}; (2.2) LHS={lhs:.9f} RHS={rhs:.9f} rel.diff={abs(lhs - rhs) / abs(lhs):.1e}; "
              f"P(r)={P:.4f} >= LHS/m(r)={lhs / mr:.4f} >= w r^-b - C_1={w * r ** (-beta) - C_1:.3f}")
    integ = quad(lambda t: min(1.0, (lam / t) ** beta) * rho(t), lam, 0.5, **Q)[0]
    print(f"   C_1={C_1:.3f}; (4.1) w=1 <= {Kbeta(beta) * (integ + C_1 * lam ** beta):.3f}")
    return dev


# ---------------------------------------------------------------- Step 4 (pure analysis)
def step4_random(rng, beta, trials=200):
    worst_tonelli, worst_bound = 0.0, -np.inf
    for _ in range(trials):
        n = rng.integers(5, 60)
        taus = 0.5 * rng.random(n) ** rng.uniform(1, 6)
        ws = rng.exponential(1.0, n)
        s = rng.uniform(1e-4, 1 / 8)
        hs = lambda t: (t ** (1 - beta) - (t - min(s, t)) ** (1 - beta)) / (1 - beta)
        exact = np.sum(ws * np.array([hs(t) for t in taus]))
        Pf = lambda r: np.sum(ws[taus > r] * (taus[taus > r] - r) ** (-beta))
        pts = np.sort(taus[taus < s])
        direct = quad(Pf, 0, s, points=list(pts) if pts.size else None, limit=500)[0]
        worst_tonelli = max(worst_tonelli, abs(direct - exact) / exact if exact > 0 else 0.0)
        m2s = ws[taus <= 2 * s].sum()
        N0 = np.sum(ws * taus ** (-beta))
        bound = (2 * s) ** (1 - beta) / (1 - beta) * m2s + 2 ** beta * N0 * s
        worst_bound = max(worst_bound, exact / bound)
    print(f"Step 4, beta={beta}: {trials} random atomic measures; max rel |direct int_0^s P - int h_s dnu| = {worst_tonelli:.1e}; "
          f"max ratio (int_0^s P)/(bound (2.4)) = {worst_bound:.4f} (<=1)")


def main():
    which = sys.argv[1:] or ["A", "B", "C", "D"]
    if "A" in which:
        for beta in [0.3, 0.5, 0.8]:
            for delta in [0.25, -0.2]:
                window_checks(theorem_C(beta, delta, 1 / 40), f"C d={delta}", [0.05, 0.1, 0.25])
    if "B" in which:
        for beta in [0.3, 0.5, 0.8]:
            theorem_J(beta)
    if "C" in which:
        sys.path.insert(0, os.path.join(HERE, "..", "code_E"))
        import periodic_gap as pg
        for beta in [0.5, 0.8]:
            for W0 in [1.0, 0.2]:
                for N in [16, 64]:
                    x, res, it = pg.solve(beta, N, W0, 1.0)
                    print(f"\nHeavy-atom periodic (code_E solver): beta={beta}, W0={W0}, N={N}, residual={res:.1e}, gap={x[0]:.5f} (period 1)")
                    cfg = Periodic(1 / 8, [0.0] + list(x), [W0] + [1.0 / N] * N, beta)
                    window_checks(cfg, f"heavy N={N}", [0.05, 0.1, 0.25], grid_n=1500)
    if "D" in which:
        rng = np.random.default_rng(20261210)
        for beta in [0.3, 0.5, 0.8]:
            step4_random(rng, beta)


if __name__ == "__main__":
    main()
