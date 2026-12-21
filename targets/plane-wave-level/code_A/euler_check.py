"""Numerical test of Lemma E and Lemma MF (Theorem C, section 6 of constructor_A.md).

For samples of the random plane wave u (equally weighted sum of K = 256 plane waves, so that
Delta u + u = 0 holds exactly), a level ell and the disc D(R), it computes
  * from a pixel grid of step h (foreground {u >= ell} with 8-connectivity, background with 4-connectivity):
      N_gt  = islands (components of {u > ell}) contained in D(R),
      N_lt  = pits (components of {u < ell}) contained in D(R),
      chi   = Euler characteristic of E_R = {u >= ell} cap closed disc (components minus holes),
      P_R   = number of components of E_R meeting the boundary circle (pixel components touching the same arc of
              {u >= ell} on the circle are merged first: each such arc lies in one component);
  * from the exact field (Newton's method on grad u):
      chi_int = sum of sgn det Hess u over critical points in D(R) with u > ell,
      chi_bd  = (#local maxima - #local minima) of u restricted to the circle, at points with u > ell and d_r u > 0.
It reports, per sample, the two identities
  (E)  N_gt - N_lt = chi - P_R          (Lemma E)
  (MF) chi = chi_int + chi_bd           (Lemma MF).
Pixel effects (components within ~h of the circle, near-degenerate saddles at level ~ell) can break (E) or the grid value
of chi in rare samples; such samples are recomputed on the grid of step h/2 and listed.
Run: OMP_NUM_THREADS=2 nice -n 10 python3 euler_check.py [nsamp] [R]
"""
import sys
import numpy as np
from scipy import ndimage

K = 256
PSI = 2 * np.pi * np.arange(K) / K
L1, L2 = np.cos(PSI), np.sin(PSI)
S8 = np.ones((3, 3), dtype=int)
S4 = ndimage.generate_binary_structure(2, 1)


def field(c, X, Y):
    """u, grad u, Hessian entries at points (X, Y) (1-d arrays)."""
    E = np.exp(1j * (np.outer(X, L1) + np.outer(Y, L2))) * c
    u = np.real(E.sum(1))
    g1 = np.real((E * (1j * L1)).sum(1))
    g2 = np.real((E * (1j * L2)).sum(1))
    h11 = np.real((E * (-L1 * L1)).sum(1))
    h12 = np.real((E * (-L1 * L2)).sum(1))
    h22 = np.real((E * (-L2 * L2)).sum(1))
    return u, g1, g2, h11, h12, h22


def grid(c, x):
    E1 = np.exp(1j * np.outer(x, L1))
    E2 = np.exp(1j * np.outer(x, L2))
    U = np.real((E1 * c) @ E2.T)
    G1 = np.real((E1 * (1j * L1 * c)) @ E2.T)
    G2 = np.real((E1 * (1j * L2 * c)) @ E2.T)
    return U, G1, G2


def critical_points(c, R, hc=0.05):
    x = np.arange(-R - 1, R + 1 + hc / 2, hc)
    U, G1, G2 = grid(c, x)
    g2 = G1 ** 2 + G2 ** 2
    loc = (g2 == ndimage.minimum_filter(g2, size=3)) & (g2 < 0.05)
    I, J = np.nonzero(loc)
    X, Y = x[I].copy(), x[J].copy()
    for _ in range(40):
        u, a, b, p, q, r = field(c, X, Y)
        det = p * r - q * q
        X -= (r * a - q * b) / det
        Y -= (-q * a + p * b) / det
    u, a, b, p, q, r = field(c, X, Y)
    ok = (np.hypot(a, b) < 1e-9)
    pts = []
    for xx, yy, uu, dd in zip(X[ok], Y[ok], u[ok], (p * r - q * q)[ok]):
        if all((xx - x0) ** 2 + (yy - y0) ** 2 > 1e-8 for x0, y0, _, _ in pts):
            pts.append((xx, yy, uu, dd))
    return pts


def boundary_term(c, R, ell, n=40000):
    phi = 2 * np.pi * np.arange(n) / n
    X, Y = R * np.cos(phi), R * np.sin(phi)
    u, a, b, _, _, _ = field(c, X, Y)
    dr = a * np.cos(phi) + b * np.sin(phi)
    up, um = np.roll(u, -1), np.roll(u, 1)
    mx = (u > up) & (u > um)
    mn = (u < up) & (u < um)
    sel = (u > ell) & (dr > 0)
    return int((mx & sel).sum() - (mn & sel).sum())


def topology(c, R, ell, h, n_arc=40000):
    x = np.arange(-R - 2, R + 2 + h / 2, h)
    U, _, _ = grid(c, x)
    XX, YY = np.meshgrid(x, x, indexing='ij')
    rr = np.hypot(XX, YY)
    disc = rr <= R
    inner = rr < R - 2 * h

    def contained(mask, struct):
        lab, n = ndimage.label(mask, structure=struct)
        outside = set(np.unique(lab[~inner]).tolist()) - {0}
        return n - len(outside)

    N_gt = contained(U > ell, S8)
    N_lt = contained(U < ell, S4)   # background of the 8-connected foreground {u >= ell}: 4-connectivity
    E = (U >= ell) & disc
    labE, nE = ndimage.label(E, structure=S8)
    comp = ~E
    labC, nC = ndimage.label(comp, structure=S4)
    border = set(np.unique(np.concatenate([labC[0], labC[-1], labC[:, 0], labC[:, -1]])).tolist()) - {0}
    holes = nC - len(border)
    # Each arc of the circle on which u >= ell lies in one component of E_R (continuum fact, proof of Lemma ∂);
    # pixel components touching the same arc are merged (this removes pixel cuts at shallow crossings).
    phi = 2 * np.pi * np.arange(n_arc) / n_arc
    prof = field(c, R * np.cos(phi), R * np.sin(phi))[0] >= ell
    arc_id = -np.ones(n_arc, dtype=int)
    if prof.all():
        arc_id[:] = 0
    elif prof.any():
        start = int(np.argmin(prof))   # a point with u < ell; walk around the circle from there
        cur = -1
        for t in range(1, n_arc + 1):
            j = (start + t) % n_arc
            if prof[j]:
                if not prof[(j - 1) % n_arc]:
                    cur += 1
                arc_id[j] = cur
    ring = disc & (rr > R - 2 * h)
    parent = list(range(nE + 1))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    first_of_arc, labels_on_arcs = {}, set()
    I, J = np.nonzero(ring & E)
    for i, j in zip(I, J):
        k = labE[i, j]
        a = arc_id[int(round(np.arctan2(x[j], x[i]) % (2 * np.pi) / (2 * np.pi) * n_arc)) % n_arc]
        if a < 0:
            continue
        labels_on_arcs.add(k)
        if a in first_of_arc:
            r1, r2 = find(first_of_arc[a]), find(k)
            if r1 != r2:
                parent[r2] = r1
        else:
            first_of_arc[a] = k
    classes = {find(k) for k in range(1, nE + 1)}
    merges = nE - len(classes)
    P_R = len({find(k) for k in labels_on_arcs})
    return N_gt, N_lt, len(classes) - holes, P_R, merges


def run(ell, R, nsamp, h=0.01, seed=7):
    rng = np.random.default_rng(seed)
    bad_E, bad_MF, rows, refined, merged = [], [], [], [], []
    for s in range(nsamp):
        c = (rng.standard_normal(K) + 1j * rng.standard_normal(K)) / np.sqrt(K)
        pts = critical_points(c, R)
        chi_int = sum(int(np.sign(d)) for (xx, yy, uu, d) in pts if xx * xx + yy * yy < R * R and uu > ell)
        ncrit = sum(1 for (xx, yy, uu, d) in pts if xx * xx + yy * yy < R * R)
        chi_bd = boundary_term(c, R, ell)
        N_gt, N_lt, chi, P_R, mg = topology(c, R, ell, h)
        if chi != chi_int + chi_bd or N_gt - N_lt != chi - P_R:
            refined.append((s, (N_gt, N_lt, chi, P_R)))
            N_gt, N_lt, chi, P_R, mg = topology(c, R, ell, h / 2)
        merged.append(mg)
        rows.append((N_gt, N_lt, chi, P_R, chi_int, chi_bd, ncrit))
        if N_gt - N_lt != chi - P_R:
            bad_E.append(s)
        if chi != chi_int + chi_bd:
            bad_MF.append(s)
    return rows, bad_E, bad_MF, refined, merged


if __name__ == '__main__':
    nsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    R = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
    for ell in (0.5, 1.0, -0.5):
        rows, bE, bMF, ref, mg = run(ell, R, nsamp)
        A = np.array(rows)
        print(f'ell = {ell}, R = {R:g}, {nsamp} samples: mean N_gt {A[:, 0].mean():.1f}, N_lt {A[:, 1].mean():.1f}, '
              f'chi {A[:, 2].mean():.1f}, P_R {A[:, 3].mean():.1f}, chi_int {A[:, 4].mean():.1f}, chi_bd {A[:, 5].mean():.1f}, '
              f'critical points in D(R) {A[:, 6].mean():.1f}')
        print(f'  identity (E)  N_gt - N_lt = chi - P_R      holds in {nsamp - len(bE)}/{nsamp} samples; failures: {bE}')
        print(f'  identity (MF) chi = chi_int + chi_bd       holds in {nsamp - len(bMF)}/{nsamp} samples; failures: {bMF}')
        print(f'  pixel components merged along boundary arcs (pixel cuts): {sum(mg)} in {sum(1 for m in mg if m)} samples')
        print(f'  samples re-run on the grid of step h/2 after a mismatch at step h (pixel effects): {len(ref)}',
              [(s, 'grid h:', t, 'grid h/2:', rows[s][:4]) for s, t in ref])
        for s in sorted(set(bE) | set(bMF)):
            print('   sample', s, '(N_gt, N_lt, chi, P_R, chi_int, chi_bd, ncrit) =', rows[s])
        sys.stdout.flush()
