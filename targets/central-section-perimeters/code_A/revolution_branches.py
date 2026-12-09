"""Lipschitz bodies of revolution: the zone equation per(s) = 2 pi has a second (corner) branch.

Equation (Lemma 7.1 with h = 0, valid for Lipschitz R):  R(z) - 1 + (2z/pi) int_0^z R'(w)^2 M(w,z) dw = 0,
M(w,z) = int_0^{pi/2} sin^2(psi) dpsi / sqrt(R(w)^2 + R'(w)^2 (z^2-w^2) sin^2(psi)).
Discretization: R' = p_n constant on [z_n, z_{n+1}], R continuous piecewise linear; at each step solve the scalar equation at
z_{n+1} for p_n. Leading order: (z/2R) p^2 + p + c = 0, roots p_+ ~ -c (smooth branch) and p_- ~ -2R/z (corner branch).
A branch schedule is a list of switch points: start on the unit sphere (R = 1) up to z_star, then alternate '-', '+', ...
Output: whether the solution reaches z_end with R > 0 and real roots, plus per(s) recomputed directly from R as a check.
Usage: python3 revolution_branches.py z_star len_minus [N] [profile.npz]   (save profiles under /tmp, not in the repo)
"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

zs = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
lm = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
N = int(sys.argv[3]) if len(sys.argv) > 3 else 800
z_end = 1.0
xg, wg = leggauss(6)
xp, wp = leggauss(24)
psi = (xp + 1) * np.pi / 4
wpsi = wp * np.pi / 4
s2 = np.sin(psi) ** 2


def M_vals(Rw, pw, w, z):
    xi = np.maximum(z * z - w * w, 0.0)
    den = np.sqrt(Rw[:, None] ** 2 + (pw[:, None] ** 2 * xi[:, None]) * s2[None, :])
    return (s2[None, :] / den) @ wpsi


grid = np.linspace(zs, z_end, N + 1)
h = grid[1] - grid[0]
Rn = [1.0]
P = []
nodes_w, nodes_wt, nodes_R, nodes_p = [], [], [], []
status = "reached z_end"
branch = '-'
for n in range(N):
    z0, z1 = grid[n], grid[n + 1]
    if branch == '-' and z1 > zs + lm:
        branch = '+'
    if nodes_w:
        W = np.concatenate(nodes_w); WT = np.concatenate(nodes_wt)
        RW = np.concatenate(nodes_R); PW = np.concatenate(nodes_p)
        H = np.sum(WT * PW ** 2 * M_vals(RW, PW, W, z1))
    else:
        H = 0.0
    wloc = z0 + (xg + 1) * h / 2
    wtloc = wg * h / 2

    def f(p):
        Rloc = Rn[-1] + p * (wloc - z0)
        if np.any(Rloc <= 0):
            return np.nan
        Hc = np.sum(wtloc * p ** 2 * M_vals(Rloc, np.full_like(Rloc, p), wloc, z1))
        return Rn[-1] + p * h - 1 + (2 * z1 / np.pi) * (H + Hc)

    R = Rn[-1]
    c = (R - 1 + (2 * z1 / np.pi) * H) / h
    disc = 1 - 2 * z1 * c / R
    if disc < 0:
        status = f"no real root at z={z1:.4f} (disc={disc:.3e})"
        break
    roots = [(-1 + np.sqrt(disc)) * R / z1, (-1 - np.sqrt(disc)) * R / z1]
    mid = (roots[0] + roots[1]) / 2
    try:
        if branch == '+':
            a, b = mid, roots[0] + 1.0 + abs(roots[0])
        else:
            a, b = roots[1] - 1.0 - abs(roots[1]), mid
        p = brentq(f, a, b, xtol=1e-13)
    except Exception:
        status = f"root solve failed at z={z1:.4f}"
        break
    P.append(p)
    Rn.append(R + p * h)
    if Rn[-1] <= 0:
        status = f"R hit 0 at z={z1:.4f}"
        break
    nodes_w.append(wloc); nodes_wt.append(wtloc)
    nodes_R.append(R + p * (wloc - z0)); nodes_p.append(np.full_like(wloc, p))
    if n % (N // 10) == 0 or n == N - 1:
        print(f"z={z1:.4f} branch={branch} R={Rn[-1]:.6f} R'={p:+.5f} (zR)'={Rn[-1] + z1 * p:+.5f} disc={disc:.4f}", flush=True)

print("status:", status)
zz = grid[:len(Rn)]
RR = np.array(Rn)
PP = np.array(P)


def per_direct(s):
    """per(s) = 4 int_0^{pi/2} sqrt(R(s sin t)^2 + s^2 cos^2 t R'(s sin t)^2) dt, Gauss on pieces between slope jumps."""
    brk = np.concatenate([[0.0], np.arcsin(zz[zz < s] / s), [np.pi / 2]])
    xq, wq = leggauss(10)
    a, b = brk[:-1], brk[1:]
    t = (a[:, None] + b[:, None]) / 2 + (b - a)[:, None] / 2 * xq[None, :]
    wt = (b - a)[:, None] / 2 * wq[None, :]
    x = s * np.sin(t)
    Rx = np.where(x <= zs, 1.0, np.interp(x, zz, RR))
    idx = np.clip(np.searchsorted(zz, x) - 1, 0, max(len(PP) - 1, 0))
    Rp = np.where(x <= zs, 0.0, PP[idx] if len(PP) else 0.0)
    return 4 * np.sum(wt * np.sqrt(Rx ** 2 + (s * np.cos(t)) ** 2 * Rp ** 2))


if len(sys.argv) > 4:
    np.savez(sys.argv[4], z=zz, R=RR, zs=zs)
smax = zz[-1]
sgrid = np.linspace(0.0, smax, 401)[1:]
err = max(abs(per_direct(s) - 2 * np.pi) for s in sgrid)
print(f"max over 400 values of s in (0, {smax:.4f}] of |per(s) - 2 pi| = {err:.2e}")
print(f"R range on [z*, {smax:.4f}]: [{RR.min():.4f}, {RR.max():.4f}]  sup|R-1| = {np.max(np.abs(RR - 1)):.4f}  "
      f"min (zR)' = {np.min(RR[1:] + zz[1:] * PP):+.4f}  max|R'| = {np.max(np.abs(PP)):.3f}")
