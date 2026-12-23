# Curated by Paata Ivanisvili
"""Evidence (not proof) for Lemma 3.1 of blind_reconstruction_A.md in the analytic case (K = 1).

W is a random polynomial.  For the zeros z_1,...,z_nu of W in B_r, the channel g_i (the star of the inverse branch of W at z_i,
restricted to |arg W| < pi/2) is the set of points of {Re W > 0} that flow to z_i under the Newton flow z' = -W/W'
(arg W is constant and |W| decreases along it).  The lemma's proof gives  area(g_i in A) >= c rho^2 / p  for every i,
A = {r - rho < |z| < r + rho}, p = valence of W on the imaginary axis in B_{r+5rho}.
We estimate  min_i  area(g_i in A) * p / rho^2  by Monte Carlo.  Basins are computed in the whole plane, so the measured sets
contain the channels of the proof.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(12345)


def valence(coef, R, cs):
    best = 0
    for c in cs:
        q = coef.copy(); q[-1] -= 1j * c
        best = max(best, int(np.sum(np.abs(np.roots(q)) < R)))
    return best


def basins(coef, z0, zeros, h=0.05, smax=60.0):
    """Follow W = W(z0) e^{-s} by predictor-corrector with step control; return index of the limit zero (-1 = undecided)."""
    d = np.polyder(coef)
    z = z0.copy(); target = np.polyval(coef, z)
    out = np.full(z.shape, -1)
    alive = np.ones(z.shape, bool)
    for _ in range(int(smax / h)):
        idx = np.where(alive)[0]
        if idx.size == 0:
            break
        zz = z[idx]; t = target[idx]
        sub = 4
        for _k in range(sub):
            t = t * np.exp(-h / sub)
            for _n in range(3):
                zz = zz - (np.polyval(coef, zz) - t) / np.polyval(d, zz)
        z[idx] = zz; target[idx] = t
        dist = np.abs(zz[:, None] - zeros[None, :])
        j = dist.argmin(1)
        sep = np.array([np.min(np.abs(np.delete(zeros, k) - zeros[k])) for k in range(len(zeros))])
        done = dist[np.arange(len(j)), j] < 1e-3 * sep[j]
        bad = ~np.isfinite(zz)
        out[idx[done & ~bad]] = j[done & ~bad]
        alive[idx[done | bad]] = False
    return out


def one_case(N, r, rho, nsamp, kind):
    k = np.arange(N + 1)
    g = (rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1))
    if kind == "flat":          # comparable size of all terms at |z| ~ r
        a = g / r ** k
    else:                       # random entire-function type (terms N^k/k!)
        from math import lgamma
        a = g * np.exp(k * np.log(N / (2 * r)) - np.array([lgamma(x + 1) for x in k]))
    coef = a[::-1].copy()
    zeros = np.roots(coef)
    inside = np.where(np.abs(zeros) < r)[0]
    if inside.size == 0:
        return None
    M = np.max(np.abs(np.polyval(coef, (r + 5 * rho) * np.exp(2j * np.pi * np.linspace(0, 1, 400)))))
    cs = np.concatenate([[0.0], np.sort(rng.choice([-1, 1], 60) * M * 10 ** rng.uniform(-6, 0, 60))])
    p = max(1, valence(coef, r + 5 * rho, cs))
    rad = np.sqrt(rng.uniform((r - rho) ** 2, (r + rho) ** 2, nsamp)); th = rng.uniform(0, 2 * np.pi, nsamp)
    z0 = rad * np.exp(1j * th)
    pos = np.real(np.polyval(coef, z0)) > 0
    area_A = np.pi * ((r + rho) ** 2 - (r - rho) ** 2)
    b = basins(coef, z0[pos], zeros)
    und = np.mean(b < 0) if b.size else 0.0
    areas = np.array([np.sum(b == i) for i in inside]) / nsamp * area_A
    return dict(N=N, nu=len(inside), p=p, E=np.mean(pos) * area_A / rho ** 2, minq=areas.min() * p / rho ** 2,
                medq=np.median(areas) * p / rho ** 2, und=und)


if __name__ == "__main__":
    print("kind   N   rho    #cases  min_i,cases area*p/rho^2   median   min |E cap A|/rho^2   max undecided")
    for kind in ("flat", "entire"):
        for N in (6, 12, 24):
            for rho in (0.1, 0.05):
                res = [one_case(N, 0.5, rho, 12000, kind) for _ in range(8)]
                res = [x for x in res if x]
                if not res:
                    continue
                print(f"{kind:6s} {N:3d} {rho:5.2f} {len(res):6d} {min(x['minq'] for x in res):16.3f} "
                      f"{np.median([x['medq'] for x in res]):16.3f} {min(x['E'] for x in res):16.3f} {max(x['und'] for x in res):16.4f}")
