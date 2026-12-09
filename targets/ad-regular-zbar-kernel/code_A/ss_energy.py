"""Energy per scale J for self-similar sets, for K(z)=conj(z)/z^2 and for the Cauchy kernel.

IFS: S_j(z) = a_j * (conj(z) if refl_j else z) + b_j, natural weights rho_j=|a_j| (sum rho_j = 1).
Level-L discretisation: points S_w(x0), |w|=L, weights rho_w. With
  Q_L = ||T_L 1||^2_{L^2(mu_L)} - D_L = (1/3) * (sum over ordered distinct triples of w w w p)
one has exactly P^(L) = P^(L-1) + J^(L), J^(L) = split-triple sum of the level-L discretisation,
so J^(L) = 3 (Q_L - Q_{L-1}) -> J_0 (energy per scale) as L -> infinity.
"""
import numpy as np


def points(ifs, L, x0=0.0 + 0.0j):
    pts = np.array([x0], dtype=complex)
    w = np.array([1.0])
    for _ in range(L):
        new_p, new_w = [], []
        for (a, b, refl) in ifs:
            q = np.conj(pts) if refl else pts
            new_p.append(a * q + b)
            new_w.append(abs(a) * w)
        pts = np.concatenate(new_p)
        w = np.concatenate(new_w)
    return pts, w


def Q_value(pts, w, kernel, chunk=1500):
    """returns (||T1||^2 - D, D) for the discrete measure sum w_i delta_{x_i}"""
    N = len(pts)
    tot = 0.0
    diag = 0.0
    for s in range(0, N, chunk):
        x = pts[s:s + chunk, None]
        d = x - pts[None, :]
        idx = np.arange(s, min(s + chunk, N))
        d[np.arange(len(idx)), idx] = 1.0  # placeholder, removed below
        k = kernel(d)
        k[np.arange(len(idx)), idx] = 0.0
        T = k @ w
        wi = w[s:s + chunk]
        tot += np.sum(wi * np.abs(T)**2)
        diag += np.sum(wi * (np.abs(k)**2 @ (w**2)))
    return tot - diag, diag


KZ = lambda d: np.conj(d) / d**2
KC = lambda d: 1.0 / d


def J_levels(ifs, Lmax, x0=None, kernels=(KZ, KC)):
    if x0 is None:
        a, b, refl = ifs[0]
        x0 = b / (1 - a) if not refl else b  # fixed point of S_1 if no reflection
    res = []
    prevQ = None
    for L in range(1, Lmax + 1):
        pts, w = points(ifs, L, x0)
        Qs = [Q_value(pts, w, k)[0] for k in kernels]
        if prevQ is not None:
            res.append((L, len(pts), [3 * (q - p) for q, p in zip(Qs, prevQ)]))
        prevQ = Qs
    return res


def corner_ifs(vertices, ratio, rot=0.0, refl=False):
    a = ratio * np.exp(1j * rot)
    return [(a, v * (1 - a) if not refl else v - a * np.conj(v), refl) for v in vertices]


if __name__ == "__main__":
    import sys
    out = []
    fams = {}
    tri = np.exp(2j * np.pi * np.arange(3) / 3 + 1j * np.pi / 2)
    fams['three-corner equilateral, ratio 1/3'] = corner_ifs(tri, 1 / 3)
    sq = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]) / 2
    fams['four-corner (Garnett), ratio 1/4'] = corner_ifs(sq, 1 / 4)
    hexa = np.exp(2j * np.pi * np.arange(6) / 6)
    fams['six-corner hexagon, ratio 1/6'] = corner_ifs(hexa, 1 / 6)
    fams['three-corner + centre, ratio 1/4'] = corner_ifs(np.concatenate([tri, [0]]), 1 / 4)
    fams['three-corner equilateral, ratio 1/3, rot 60deg'] = corner_ifs(tri, 1 / 3, rot=np.pi / 3)
    fams['three-corner equilateral, ratio 1/3, rot 180deg'] = corner_ifs(tri, 1 / 3, rot=np.pi)
    Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    for name, ifs in fams.items():
        m = len(ifs)
        L = max(3, min(Lmax, int(np.log(20000) / np.log(m))))
        r = J_levels(ifs, L)
        out.append(name)
        for (Lv, N, (jk, jc)) in r:
            out.append("  L=%d N=%6d  J_K=%.6f  J_C=%.6f  ratio=%.5f" % (Lv, N, jk, jc, jk / jc))
        print('\n'.join(out[-len(r) - 1:]), flush=True)
    open(__file__.replace('.py', '.txt'), 'w').write('\n'.join(out) + '\n')
