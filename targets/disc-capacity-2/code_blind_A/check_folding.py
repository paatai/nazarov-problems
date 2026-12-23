# Sanity check of the folding lemma used in the proof of Theorem 1.  Evidence only, not a proof.
#
# Lemma (folding).  nu probability measure carried by the closed disc of radius r0 (1/2 <= r0 < 1), p = U_nu,
#   s >= log 2, S = {p <= -s}.  Then cap(S within the closed disc of radius r0) >= exp(-s)/60.
# Here nu is a sum of point masses, so that S is a lemniscate-type set with cap S = exp(-s) exactly.
# Capacities of grid sets are computed from the linear system for the equilibrium charge on the boundary cells.
# A case is counted only if the grid resolves S, i.e. if the numerical value of cap S agrees with the exact
# value exp(-s) within 3 per cent (otherwise some component of S is smaller than a grid cell).
# Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_folding.py
import numpy as np

SELF = 0.8050866  # mean of log(1/|x-y|) over the unit square


def capacity(points, h):
    """capacity of the union of the grid cells (side h) centred at the given complex points."""
    n = len(points)
    d = np.abs(points[:, None] - points[None, :])
    np.fill_diagonal(d, 1.0)
    A = -np.log(d)
    np.fill_diagonal(A, -np.log(h) + SELF)
    w = np.linalg.solve(A, np.ones(n))
    return float(np.exp(-1.0 / w.sum()))


def boundary_cells(mask):
    m = np.pad(mask, 1)
    inner = m[1:-1, 1:-1] & m[:-2, 1:-1] & m[2:, 1:-1] & m[1:-1, :-2] & m[1:-1, 2:]
    return mask & ~inner


def one_case(rng, n_grid=260):
    r0 = rng.uniform(0.5, 0.999)
    scale = 10 ** rng.uniform(-3, -0.5)
    N = rng.integers(1, 9)
    # masses at points of the closed disc of radius r0, within distance scale of the point r0
    w = []
    depth = 10 ** rng.uniform(-4, 0)
    while len(w) < N:
        t = rng.uniform(-1, 1) * scale / r0
        rad = r0 - scale * depth * rng.uniform(0, 1)
        z = rad * np.exp(1j * t)
        if rad > 0:
            w.append(z)
    w = np.array(w)
    m = rng.dirichlet(np.ones(N) * 3)
    s = -np.log(scale * 10 ** rng.uniform(-1.0, 0.0))
    s = max(s, np.log(2.0))
    # grid that contains S
    reach = np.exp(-s) * 2.2
    x0, x1 = w.real.min() - reach, w.real.max() + reach
    y0, y1 = w.imag.min() - reach, w.imag.max() + reach
    h = max(x1 - x0, y1 - y0) / n_grid
    xs = np.arange(x0, x1 + h, h)
    ys = np.arange(y0, y1 + h, h)
    Z = xs[None, :] + 1j * ys[:, None]
    p = np.zeros(Z.shape)
    for wi, mi in zip(w, m):
        p += mi * np.log(np.maximum(np.abs(Z - wi), 1e-300))
    S = p <= -s
    inside = S & (np.abs(Z) <= r0)
    if S.sum() < 200 or inside.sum() < 60:
        return None
    cS = capacity(Z[boundary_cells(S)], h)
    cI = capacity(Z[boundary_cells(inside)], h)
    # reflection property: z in S, |z| > r0  =>  r0^2/conj(z) in S
    out = Z[S & (np.abs(Z) > r0)]
    ok = True
    if len(out):
        zs = r0 ** 2 / np.conj(out)
        q = np.zeros(zs.shape)
        for wi, mi in zip(w, m):
            q += mi * np.log(np.maximum(np.abs(zs - wi), 1e-300))
        ok = bool((q <= -s + 1e-9).all())
    return cS / np.exp(-s), cI / np.exp(-s), ok


def main():
    rng = np.random.default_rng(7)
    calib, ratios, refl, skipped = [], [], True, 0
    while len(ratios) < 1500:
        r = one_case(rng)
        if r is None or abs(r[0] - 1) > 0.03:
            skipped += 1
            continue
        calib.append(r[0])
        ratios.append(r[1])
        refl = refl and r[2]
    calib, ratios = np.array(calib), np.array(ratios)
    print("cases:", len(ratios), " skipped (not resolved by the grid):", skipped)
    print("numerical cap S / exp(-s): min %.3f max %.3f (should be close to 1)" % (calib.min(), calib.max()))
    print("numerical cap(S inside)/exp(-s): min %.3f (lemma: >= 1/60 = 0.0167)" % ratios.min())
    print("reflection property holds in all cases:", refl)


if __name__ == "__main__":
    main()
