"""Level-2 evidence for Lemmas E and MF (blind reconstruction A2), Sections 3-4.

For u(x) = sqrt(2/M) sum_k cos(lambda_k . x + phi_k) with |lambda_k| = 1 (an exact solution of
Delta u + u = 0, approximately a random plane wave), checks on D(R):
  MF:  chi(E_R) = chi_int + chi_bd,
  E :  N^> - N^< = chi(E_R) - P_R,
where chi(E_R) is computed from a pixel complex (union of closed pixels), chi_int from Newton-refined
interior critical points, chi_bd from critical points of theta -> u(R e^{i theta}) with d_r u > 0, and
N^>, N^<, P_R from connected components (foreground 8-connected, background 4-connected).
Evidence only. Run: nice -n 10 python3 mf_identity_l2.py > mf_identity_l2.out
"""
import numpy as np
from scipy import ndimage, optimize


def make_field(M, rng):
    th = rng.uniform(0, 2 * np.pi, M)
    ph = rng.uniform(0, 2 * np.pi, M)
    L = np.stack([np.cos(th), np.sin(th)], 1)
    a = np.sqrt(2.0 / M)

    def derivs(x, y):
        x = np.asarray(x, float)
        y = np.asarray(y, float)
        F = np.zeros_like(x); F1 = np.zeros_like(x); F2 = np.zeros_like(x)
        F11 = np.zeros_like(x); F22 = np.zeros_like(x); F12 = np.zeros_like(x)
        for (l1, l2), p in zip(L, ph):
            arg = l1 * x + l2 * y + p
            c, s = np.cos(arg), np.sin(arg)
            F += c; F1 -= l1 * s; F2 -= l2 * s
            F11 -= l1 * l1 * c; F22 -= l2 * l2 * c; F12 -= l1 * l2 * c
        return a * F, a * F1, a * F2, a * F11, a * F22, a * F12

    return derivs


def pixel_euler(B):
    """Euler characteristic of the union of closed pixels where B is True."""
    P = np.pad(B, 1)
    Fc = P.sum()
    Eh = (P[1:, :] | P[:-1, :]).sum()  # edges shared by vertically adjacent pixel pairs
    Ev = (P[:, 1:] | P[:, :-1]).sum()
    V = (P[1:, 1:] | P[1:, :-1] | P[:-1, 1:] | P[:-1, :-1]).sum()
    return int(V - Eh - Ev + Fc)


CACHE = {}


def run(seed, R, ell, M=150, h=0.01):
    if (seed, R) not in CACHE:
        rng = np.random.default_rng(seed)
        d = make_field(M, rng)
        xs = np.arange(-R - 2 * h, R + 2 * h + h / 2, h)
        X, Y = np.meshgrid(xs, xs, indexing="ij")
        CACHE[(seed, R)] = (d, xs, X, Y, d(X, Y))
    d, xs, X, Y, (F, F1, F2, F11, F22, F12) = CACHE[(seed, R)]
    inside = X**2 + Y**2 <= R**2
    B = inside & (F >= ell)
    chi = pixel_euler(B)
    # interior critical points: cells where F1 and F2 both change sign, Newton refine
    crit = []
    s1 = np.sign(F1); s2 = np.sign(F2)
    ch1 = (s1[:-1, :-1] != s1[1:, :-1]) | (s1[:-1, :-1] != s1[:-1, 1:]) | (s1[:-1, :-1] != s1[1:, 1:])
    ch2 = (s2[:-1, :-1] != s2[1:, :-1]) | (s2[:-1, :-1] != s2[:-1, 1:]) | (s2[:-1, :-1] != s2[1:, 1:])
    for i, j in zip(*np.nonzero(ch1 & ch2)):
        p = np.array([xs[i] + h / 2, xs[j] + h / 2])
        for _ in range(30):
            _, g1, g2, h11, h22, h12 = [float(v) for v in d(p[0], p[1])]
            H = np.array([[h11, h12], [h12, h22]])
            step = np.linalg.solve(H, [g1, g2])
            p = p - step
            if np.hypot(*step) < 1e-13:
                break
        if np.hypot(p[0] - xs[i] - h / 2, p[1] - xs[j] - h / 2) < 2 * h:
            crit.append(p)
    uniq = []
    for p in crit:
        if all(np.hypot(*(p - q)) > 1e-7 for q in uniq):
            uniq.append(p)
    chi_int = 0
    for p in uniq:
        f, _, _, h11, h22, h12 = [float(v) for v in d(p[0], p[1])]
        if p[0]**2 + p[1]**2 < R**2 and f > ell:
            chi_int += int(np.sign(h11 * h22 - h12**2))
    # boundary critical points of g(theta) = u(R e^{i theta})
    def gp(t):
        _, a1, a2, _, _, _ = d(R * np.cos(t), R * np.sin(t))
        return float(-a1 * R * np.sin(t) + a2 * R * np.cos(t))
    ts = np.linspace(0, 2 * np.pi, 20001)
    _, A1, A2, _, _, _ = d(R * np.cos(ts), R * np.sin(ts))
    gv = -A1 * R * np.sin(ts) + A2 * R * np.cos(ts)
    chi_bd = 0
    for k in np.nonzero(np.sign(gv[:-1]) != np.sign(gv[1:]))[0]:
        t = optimize.brentq(gp, ts[k], ts[k + 1], xtol=1e-14)
        f, a1, a2, _, _, _ = [float(v) for v in d(R * np.cos(t), R * np.sin(t))]
        dr = a1 * np.cos(t) + a2 * np.sin(t)
        if dr > 0 and f > ell:
            chi_bd += 1 if gv[k] > 0 else -1  # g' goes + -> - at a local max
    # components for Lemma E
    eight = np.ones((3, 3), bool)
    lab, nlab = ndimage.label(B, structure=eight)
    rim = inside & ~ndimage.binary_erosion(inside, structure=np.ones((3, 3), bool), iterations=2)
    touching = set(np.unique(lab[rim & B])) - {0}
    P_R = len(touching)
    N_gt = nlab - P_R
    lab2, nlab2 = ndimage.label(inside & (F < ell))  # 4-connected background
    touching2 = set(np.unique(lab2[rim & (F < ell)])) - {0}
    N_lt = nlab2 - len(touching2)
    return dict(seed=seed, R=R, ell=ell, chi=chi, chi_int=chi_int, chi_bd=chi_bd,
                N_gt=N_gt, N_lt=N_lt, P_R=P_R, ncrit=len(uniq))


def main():
    print("seed R ell | chi chi_int chi_bd | MF ok | N> N< P_R | E ok | #crit", flush=True)
    configs = [(seed, 4.0, 0.01) for seed in [1, 2, 3]] + [(seed, 8.0, 0.02) for seed in [4, 5, 6]]
    for seed, R, h in configs:
        for ell in [0.5, 1.2, -0.7]:
            r = run(seed, R, ell, h=h)
            mf = r["chi"] == r["chi_int"] + r["chi_bd"]
            e = (r["N_gt"] - r["N_lt"]) == (r["chi"] - r["P_R"])
            print(f"{seed} {r['R']} {ell:+.1f} | {r['chi']} {r['chi_int']} {r['chi_bd']} | {mf} | "
                  f"{r['N_gt']} {r['N_lt']} {r['P_R']} | {e} | {r['ncrit']}", flush=True)


if __name__ == "__main__":
    main()
