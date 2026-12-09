"""Inspect the polynomial optimisers of sector_min.py and compare with univalent competitors.

For the stored optimiser p: zeros of p and p' in D, a numerical valence estimate (max number of preimages of sample values),
radial distribution of the mass, angular histogram of the mass, and the sharp ratio on a fine grid.
Univalent competitors: f_g(z) = 1 - ((1+z)/(1-z))^g, which maps D onto C minus the closed sector {|arg(w-1)| <= pi(1-g/2)},
for g in (0, 2); g = 2 - 2 eps/pi is the map onto C minus (1 + closed Sigma_eps).
"""
import sys
import json
import numpy as np
from quad import disk_grid, powers, sector_mass


def valence_estimate(c, nsample=400, rng=np.random.default_rng(0)):
    """Max over sample values w = p(z0) of #{z in D : p(z) = w} (roots of p - w)."""
    n = len(c)
    coeffs = np.concatenate([[0.0], c])[::-1]  # highest degree first
    best = 0
    for _ in range(nsample):
        z0 = np.sqrt(rng.uniform()) * np.exp(2j * np.pi * rng.uniform())
        w0 = np.polyval(coeffs, z0)
        cc = coeffs.copy()
        cc[-1] -= w0
        roots = np.roots(cc)
        best = max(best, int(np.sum(np.abs(roots) < 1 - 1e-9)))
    return best


def main(fn):
    d = json.load(open(fn))
    eps = np.radians(d["eps_deg"])
    c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
    n = len(c)
    coeffs = np.concatenate([[0.0], c])[::-1]
    dcoeffs = np.polyder(coeffs)
    zc = np.roots(dcoeffs)
    zz = np.roots(coeffs)
    print(f"{fn}: n = {n}")
    print("  critical points in D:", np.sum(np.abs(zc) < 1), " min |crit| =", np.round(np.min(np.abs(zc)), 4))
    print("  zeros in D:", np.sum(np.abs(zz) < 1))
    print("  valence estimate (sampled):", valence_estimate(c))
    nr, nt = (400, 2400) if n <= 32 else (max(800, 8 * n), max(4096, 32 * n))
    zf, wf = disk_grid(nr, nt)
    vals = np.polyval(coeffs, zf)
    s, t = sector_mass(vals, wf, eps)
    print(f"  sharp ratio (independent grid {nr}x{nt}) = {s / t:.5f}")
    r = np.abs(zf)
    a = np.abs(vals) * wf
    for r0 in [0.5, 0.8, 0.9, 0.95, 0.99]:
        print(f"  mass fraction in |z| > {r0}: {a[r > r0].sum() / a.sum():.3f}")
    ang = np.angle(vals)
    h, edges = np.histogram(ang, bins=12, range=(-np.pi, np.pi), weights=a)
    print("  angular mass histogram (12 bins from -pi):", np.round(h / h.sum(), 3))
    print("  |coeffs|:", np.round(np.abs(c), 3))


def univalent_family(eps_deg):
    eps = np.radians(eps_deg)
    zf, wf = disk_grid(600, 3000)
    print(f"univalent competitors f_g = 1 - ((1+z)/(1-z))^g, eps = {eps_deg} deg:")
    best = None
    for gam in np.linspace(0.2, 2 - 2 * eps / np.pi, 19):
        vals = 1 - ((1 + zf) / (1 - zf)) ** gam
        s, t = sector_mass(vals, wf, eps)
        print(f"  g = {gam:.4f}: ratio = {s / t:.5f}")
        if best is None or s / t < best[1]:
            best = (gam, s / t)
    print("  best:", best)


if __name__ == "__main__":
    for fn in sys.argv[1:]:
        if fn.startswith("U"):
            univalent_family(float(fn[1:]))
        else:
            main(fn)
