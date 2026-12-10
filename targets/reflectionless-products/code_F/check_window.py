"""Constructor F: sign and bookkeeping check of the window identity (2.1)-(2.2), of the pressure
inequality (2.3) and of the gap bound (4.1) of constructor_F.md.  Evidence only, never proof.

Configuration: the 3-periodic reflectionless measure of Theorem C of the paper,
    nu = sum_m ( a delta_{3m} + b delta_{3m+1+delta} + b delta_{3m+2-delta} ),  delta = 1/4,
with a = -A_2(delta), b = A_1(delta) (Hurwitz zeta, as in code_hostile_E/test_energy_discrete.py),
rescaled by lam = 1/40 (dilation invariance, Remark rem:dilation), so that the atom p = 0 of weight
w = a has its right neighbour at g = 1.25*lam = 1/32 and many atoms lie in (0, 1/4].

Checks, for beta in {0.3, 0.5, 0.8}:
  (A) at each atom q of (0, 1/4]:  w q^-b + S_r(q) + L(q) - R_r(q) + F(q) = c  (eq. (2.1) with W = c),
      c computed independently as W(0) = sum_{0<|tau|<=1} w_tau k(-tau);
  (B) sum_{q in window} w_q S_r(q) = 0 (antisymmetry), and the window identity (2.2);
  (C) P(r) >= w r^-b - C_1 on a grid of r in [g, 1/4] (where m(r) > 0), and the margin;
  (D) the gap bound (4.1).
Far sums are truncated at |tau| <= T with a continuum tail correction (mean density rho_bar).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
LAM = 1.0 / 40.0
DELTA = 0.25
T = 150.0


def weights(beta, delta=DELTA):
    z = lambda s, x: mp.zeta(s, x)
    A1 = 3 ** (-beta) * (z(beta, (1 + delta) / 3) - z(beta, (2 - delta) / 3))
    A2 = 3 ** (-beta) * (z(beta, (2 + 2 * delta) / 3) - z(beta, (1 - 2 * delta) / 3))
    return float(-A2), float(A1)


def k(x, beta):
    x = np.asarray(x, dtype=float)
    ax = np.where(x == 0, 1.0, np.abs(x))
    return np.where(x == 0, 0.0, np.sign(x) * ax ** (-beta))


def run(beta):
    a, b = weights(beta)
    M = int(np.ceil(T / (3 * LAM))) + 2
    m = np.arange(-M, M + 1)
    pos = np.concatenate([3 * m, 3 * m + 1 + DELTA, 3 * m + 2 - DELTA]) * LAM
    wts = np.concatenate([np.full(m.size, a), np.full(m.size, b), np.full(m.size, b)])
    keep = np.abs(pos) <= T
    pos, wts = pos[keep], wts[keep]
    order = np.argsort(pos)
    pos, wts = pos[order], wts[order]
    rho_bar = (a + 2 * b) / (3 * LAM)
    i0 = int(np.argmin(np.abs(pos)))
    assert pos[i0] == 0.0
    w = wts[i0]
    print(f"\n=== beta={beta}: a={a:.6f}, b={b:.6f}, atom at 0 of weight w={w:.6f}, g={1.25 * LAM}, rho_bar={rho_bar:.4f} ===")

    near = (np.abs(pos) <= 1) & (pos != 0)
    c = np.sum(wts[near] * k(-pos[near], beta))

    def F_far(q):
        mid = (np.abs(pos) > 0.5) & (np.abs(pos) <= 1)
        far = np.abs(pos) > 1
        val = np.sum(wts[mid] * k(q - pos[mid], beta))
        val += np.sum(wts[far] * (k(q - pos[far], beta) - k(-pos[far], beta)))
        val += rho_bar * ((T - q) ** (1 - beta) - (T + q) ** (1 - beta)) / (1 - beta)
        return val

    C_F = 4 ** beta * np.sum(wts[(np.abs(pos) > 0.5) & (np.abs(pos) <= 1)])
    tail = np.sum(wts[np.abs(pos) > 1] * np.abs(pos[np.abs(pos) > 1]) ** (-1 - beta)) + 2 * rho_bar * T ** (-beta) / beta
    C_F += beta / 4 * (4 / 3) ** (1 + beta) * tail
    C_1 = abs(c) + C_F
    sel0 = (pos > 0) & (pos <= 0.5)
    N0 = np.sum(wts[sel0] * pos[sel0] ** (-beta))
    print(f"c = W(0) = {c:.6f};  C_F = {C_F:.4f};  C_1 = {C_1:.4f};  N_0 = {N0:.4f}")

    worst_A = 0.0
    for r in [0.05, 0.1, 0.25]:
        win = (pos > 0) & (pos <= r)
        qs, wq = pos[win], wts[win]
        lhs_R, rhs = 0.0, 0.0
        sumS = 0.0
        for q, wqq in zip(qs, wq):
            S = np.sum(wq * k(q - qs, beta))
            Lm = (pos >= -0.5) & (pos < 0)
            L = np.sum(wts[Lm] * (q - pos[Lm]) ** (-beta))
            Rm = (pos > r) & (pos <= 0.5)
            R = np.sum(wts[Rm] * (pos[Rm] - q) ** (-beta))
            Fq = F_far(q)
            total = w * q ** (-beta) + S + L - R + Fq
            worst_A = max(worst_A, abs(total - c) / max(1.0, abs(c)))
            sumS += wqq * S
            lhs_R += wqq * R
            rhs += wqq * (w * q ** (-beta) + L + Fq - c)
        mr = wq.sum()
        print(f"  r={r}: window atoms {qs.size}, m(r)={mr:.4f};  sum w_q S_r(q) = {sumS:.2e};  "
              f"(2.2): int R_r = {lhs_R:.6f}, RHS = {rhs:.6f}, lower bound (w r^-b - C_1) m(r) = {(w * r ** (-beta) - C_1) * mr:.4f}")
    print(f"(A) max over windows/atoms of |w q^-b + S + L - R + F - c| / max(1,|c|) = {worst_A:.2e}")

    g = 1.25 * LAM
    winall = (pos > 0) & (pos <= 0.25)
    qa, wa = pos[winall], wts[winall]
    Lm = (pos >= -0.5) & (pos < 0)
    push = np.array([w * q ** (-beta) + np.sum(wts[Lm] * (q - pos[Lm]) ** (-beta)) + F_far(q) - c for q in qa])
    rs = np.unique(np.concatenate([np.linspace(g, 0.25, 4001), np.geomspace(g, 0.25, 2001)]))
    worst_margin, worst_ratio, worst_sharp = np.inf, np.inf, np.inf
    for r in rs:
        Rm = (pos > r) & (pos <= 0.5)
        P = np.sum(wts[Rm] * (pos[Rm] - r) ** (-beta))
        worst_margin = min(worst_margin, P - (w * r ** (-beta) - C_1))
        worst_ratio = min(worst_ratio, P / (w * r ** (-beta)))
        inw = qa <= r
        Q = np.sum(wa[inw] * push[inw]) / np.sum(wa[inw])
        worst_sharp = min(worst_sharp, P / Q)
    print(f"(C) min over r in [g,1/4] of P(r) - (w r^-b - C_1) = {worst_margin:.4f} (must be >= 0);  "
          f"min P(r)/(w r^-b) = {worst_ratio:.4f}")
    print(f"    sharp form: min over r of P(r) / Q(r), Q(r) = [sum_(q<=r) w_q (w q^-b + L + F - c)(q)] / m(r): "
          f"{worst_sharp:.8f} (must be >= 1 up to truncation error ~1e-4; equality at r = g, window = one atom)")

    Kb = 2 ** beta * max(4 ** beta * 3 ** (1 - beta) / (1 - beta), 2 ** beta)
    sel = (pos > g) & (pos <= 0.5)
    integ = np.sum(wts[sel] * np.minimum(1.0, (g / pos[sel]) ** beta))
    rhs41 = Kb * (integ + C_1 * g ** beta)
    print(f"(D) gap bound (4.1): w = {w:.4f} <= {rhs41:.4f}  ({'OK' if w <= rhs41 else 'FAILS'})")


if __name__ == "__main__":
    for beta in [0.3, 0.5, 0.8]:
        run(beta)
