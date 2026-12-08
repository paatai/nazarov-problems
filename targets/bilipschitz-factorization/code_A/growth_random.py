"""Growth test: sup |B(conj G/G)| for random zeros, n up to 320; report location of the max.
Evidence only.  nice -n 10 python3 growth_random.py
"""
import numpy as np
import mpmath as mp
from scan_mp import setup, bnu

mp.mp.dps = 80


def sup_info(zs, ngrid=25, nscale=10, nang=8, seed=0):
    data = setup(zs)
    R = 1.2
    x = np.linspace(-R, R, ngrid)
    pts = list((x[None, :] + 1j * x[:, None]).ravel())
    for a in zs:
        for s in np.geomspace(1e-6, 0.5, nscale):
            pts.extend(a + s * np.exp(1j * (np.linspace(0, 2 * np.pi, nang, endpoint=False) + 0.3)))
    vals = np.array([bnu(data, p) for p in pts])
    k = int(np.argmax(np.abs(vals)))
    p = pts[k]
    d = np.sort(np.abs(zs - p))[:3]
    # nearest-zero gap of the nearest zero
    j = int(np.argmin(np.abs(zs - p)))
    gap = np.sort(np.abs(zs - zs[j]))[1]
    return np.abs(vals[k]), p, d, gap


if __name__ == "__main__":
    rng = np.random.default_rng(2024)
    for n in (40, 80, 160, 320):
        res = []
        for t in range(2 if n >= 160 else 4):
            zs = np.sqrt(rng.uniform(0, 1, n)) * np.exp(2j * np.pi * rng.uniform(0, 1, n))
            v, p, d, gap = sup_info(zs, nscale=8 if n >= 160 else 10, nang=6 if n >= 160 else 8)
            res.append(v)
            print(f"n={n} trial={t}: sup={v:.4f} at {p:.4f}; dist to 3 nearest zeros={np.round(d,5)}; nearest-zero gap={gap:.5f}", flush=True)
        print(f"n={n}: max over trials {max(res):.4f}", flush=True)
