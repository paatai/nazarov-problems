"""Evidence for P1 and P2(a) on a non-Moebius example (single-threaded; evidence only).

u(z) = m1 log|phi_a(z)| + m2 (log|z-b| - log(1+|b|)),  a = 0.3, b = 1.5 (u <= 0 on the disc, not a Green potential).
For levels t with A_t compact in the disc, the boundary {u = -t} is found along rays from a; Green and logarithmic
capacities are computed by a Nystrom discretization of the equilibrium equation (constant potential on the curve).
Checks: cap_D(A_{c delta}) >= cap_D(A_delta)^c  (P1)  and  cap(A_{c delta}) >= (1-r^{2c}) sigma_E^{-c} cap(E)^c  (P2a).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np

m1, a, m2, b = 0.5, 0.3, 0.5, 1.5


def u(z):
    return m1 * np.log(np.abs((z - a) / (1 - np.conj(a) * z))) + m2 * (np.log(np.abs(z - b)) - np.log(1 + abs(b)))


def level_curve(t, N):
    th = 2 * np.pi * np.arange(N) / N
    pts = np.empty(N, dtype=complex)
    for k, ang in enumerate(th):
        d = np.exp(1j * ang)
        # distance from a to the unit circle along direction d
        smax = (-np.real(np.conj(a) * d) + np.sqrt(np.real(np.conj(a) * d) ** 2 - abs(a) ** 2 + 1))
        s = np.linspace(1e-9, smax * (1 - 1e-9), 4000)
        vals = u(a + s * d) + t
        sgn = np.sign(vals)
        idx = np.where(np.diff(sgn) != 0)[0]
        if len(idx) != 1:
            raise RuntimeError(f"ray {k}: {len(idx)} crossings (not star-shaped)")
        lo, hi = s[idx[0]], s[idx[0] + 1]
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            if u(a + mid * d) + t < 0:
                lo = mid
            else:
                hi = mid
        pts[k] = a + 0.5 * (lo + hi) * d
    return pts


def capacities(pts):
    N = len(pts)
    h = 0.5 * (np.abs(np.roll(pts, -1) - pts) + np.abs(pts - np.roll(pts, 1)))
    Z, W = pts[:, None], pts[None, :]
    with np.errstate(divide="ignore"):
        Klog = -np.log(np.abs(Z - W))
    reg = np.log(np.abs(1 - np.conj(W) * Z))
    diag_log = np.log(2 / h) + 1.0
    np.fill_diagonal(Klog, diag_log)
    KG = Klog + reg
    out = {}
    for name, K in [("log", Klog), ("green", KG)]:
        w = np.linalg.solve(K * h[None, :], np.ones(N))
        V = 1.0 / np.sum(w * h)
        out[name] = np.exp(-V)
    r = np.abs(pts).max()
    sigma = np.abs(1 - np.conj(pts)[None, :] * pts[:, None]).max()
    return out["log"], out["green"], r, sigma


def main():
    print("max_T (-u) =", -u(np.exp(1j * np.linspace(0, 2 * np.pi, 20001))).min())
    for (delta, c) in [(2.0, 0.5), (3.0, 0.5), (4.0, 0.3), (6.0, 0.2), (3.0, 0.8), (8.0, 0.15)]:
        res = {}
        for N in [800, 1600]:
            capE, gE, rE, sE = capacities(level_curve(delta, N))
            capA, gA, rA, sA = capacities(level_curve(c * delta, N))
            res[N] = (capE, gE, rE, sE, capA, gA)
        capE, gE, rE, sE, capA, gA = res[1600]
        p1 = gA / gE ** c
        p2 = capA / ((1 - rE ** (2 * c)) * sE ** (-c) * capE ** c)
        drift = abs(res[1600][1] - res[800][1]) + abs(res[1600][5] - res[800][5])
        print(f"delta={delta:4.1f} c={c:4.2f}: capD(E)={gE:.5f} capD(A)={gA:.5f}  P1 ratio capD(A)/capD(E)^c = {p1:.4f} (>=1)"
              f" | cap(E)={capE:.5f} cap(A)={capA:.5f} r_E={rE:.4f} sigma_E={sE:.4f}  P2a ratio = {p2:.3f} (>=1)"
              f" | N-drift {drift:.1e}")
    # sanity: Moebius disc, cap_D = rho exactly, cap = R from (F5)
    rho, aa = 0.4, 0.5
    th = 2 * np.pi * np.arange(1600) / 1600
    zeta = rho * np.exp(1j * th)
    pts = (zeta + aa) / (1 + aa * zeta)
    capl, capg, _, _ = capacities(pts)
    print(f"sanity Delta(0.5,0.4): cap_D = {capg:.5f} (exact 0.4), cap = {capl:.5f} (exact {rho*(1-aa**2)/(1-rho**2*aa**2):.5f})")


if __name__ == "__main__":
    main()
