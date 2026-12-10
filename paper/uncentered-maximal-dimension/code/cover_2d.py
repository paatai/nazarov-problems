"""Blind reconstruction C (N029), evidence only: the discretized cover of R2 in the plane.

U = int V, V = [0, 8]^2 minus three unit cells. Partition U into half-open dyadic squares P with
side h <= eps * inf_P delta (sufficient test: h <= eps * (delta(c_P) - h/2)), stopping at side h_min
(the dropped squares lie within distance h_min (1/eps + 1) of the boundary). For each P:
    tilde B_P = c_P + [-(delta(c_P) + h), delta(c_P) + h]^2   (contains B(c) for all c in P; meets R^2 \\ U),
    lambda_P  = kappa_2^{-1} int_P (2 delta(c))^{-2} dc       (4x4 Gauss-Legendre per square).
Prints the mass ratio sum lambda_P |tilde B_P| / |V| against (1 + 3 eps/2)^2 / kappa_2, and the minimum of
sum lambda_P 1_{tilde B_P}(y) over random y with delta(y) >= tau (only squares with inf delta >= tau/2 matter).
"""
import numpy as np

KAPPA2 = 2 - 2 * np.log(2)
L = 8.0
HOLES = np.array([[2, 5], [5, 2], [3, 3]], dtype=float)


def delta(c):
    d = np.maximum(np.min(np.minimum(c, L - c), axis=-1), 0.0)
    for a in HOLES:
        d = np.minimum(d, np.max(np.maximum(np.maximum(a - c, c - (a + 1)), 0.0), axis=-1))
    return d


def build(eps, hmin):
    cells = np.array([[i, j] for i in range(8) for j in range(8)
                      if not any((HOLES == [i, j]).all(axis=1))], dtype=float)
    corners, h = cells, 1.0
    kept_c, kept_h = [], []
    while len(corners):
        cen = corners + h / 2
        ok = h <= eps * (delta(cen) - h / 2)
        kept_c.append(corners[ok])
        kept_h.append(np.full(ok.sum(), h))
        rest = corners[~ok]
        if h / 2 < hmin:
            break
        h /= 2
        corners = np.concatenate([rest + np.array(o) * h for o in [(0, 0), (1, 0), (0, 1), (1, 1)]])
    return np.concatenate(kept_c), np.concatenate(kept_h)


def main(eps=0.1, hmin=2.0 ** -9, tau=0.15, npts=1500, seed=3):
    corners, h = build(eps, hmin)
    cen = corners + h[:, None] / 2
    dc = delta(cen)
    s = dc + h
    gx, gw = np.polynomial.legendre.leggauss(4)
    lam = np.zeros(len(h))
    for a, wa in zip(gx, gw):
        for b, wb in zip(gx, gw):
            pts = corners + h[:, None] * (np.array([a, b]) + 1) / 2
            lam += wa * wb / 4 * h ** 2 / (2 * delta(pts)) ** 2
    lam /= KAPPA2
    area_V = 64 - len(HOLES)
    mass = np.sum(lam * (2 * s) ** 2)
    print(f"eps={eps}, h_min=2^{int(np.log2(hmin))}: {len(h)} squares, area covered by the partition "
          f"{np.sum(h ** 2):.4f} of |V| = {area_V}")
    print(f"mass / |V| = {mass / area_V:.5f};  1/kappa_2 = {1 / KAPPA2:.5f};  "
          f"(1 + 3 eps/2)^2 / kappa_2 = {(1 + 1.5 * eps) ** 2 / KAPPA2:.5f}")
    assert np.all(dc <= s)  # tilde B_P contains B(c_P), which meets R^2 \ U
    assert tau / 2 > hmin * (1 / eps + 1)
    rng = np.random.default_rng(seed)
    ys = []
    while len(ys) < npts:
        y = rng.uniform(0, L, 2)
        if delta(y[None, :])[0] >= tau:
            ys.append(y)
    ys = np.array(ys)
    cover = np.zeros(npts)
    for k in range(0, len(h), 20000):
        sl = slice(k, k + 20000)
        inside = np.max(np.abs(ys[:, None, :] - cen[None, sl, :]), axis=-1) <= s[None, sl]
        cover += inside @ lam[sl]
    print(f"{npts} random y with delta(y) >= {tau}: min coverage = {cover.min():.5f}, "
          f"median = {np.median(cover):.5f}")


if __name__ == "__main__":
    main()
