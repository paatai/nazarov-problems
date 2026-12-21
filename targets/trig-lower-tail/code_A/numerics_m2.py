"""Numerical evidence for targets/trig-lower-tail/constructor_A.md, m = 2. Evidence only, not part of any proof.

(1) Lemma PP: for random phi in H_L, sum over the unit squares U of [0, 2*pi*L)^2 of sup_U |phi(./L)|^2,
    divided by 4^m V_L ||phi||_2^2 (the lemma says the ratio is <= 1).
(2) Monte Carlo for N(f_L)/V_L, cube and ball cutoffs. N is estimated as (number of nodal domains) - 1 on a periodic
    grid of spacing about 0.12 in the variable y = L x; on the torus the true N is this number or this number + 1.
"""
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

TWO_PI = 2.0 * np.pi


def frequencies(L, body):
    n = int(np.floor(L))
    a = np.arange(-n, n + 1)
    k1, k2 = np.meshgrid(a, a, indexing="ij")
    k1, k2 = k1.ravel(), k2.ravel()
    if body == "ball":
        keep = k1 ** 2 + k2 ** 2 <= L * L
        k1, k2 = k1[keep], k2[keep]
    return k1, k2


def grid_values(g, k1, k2, G):
    """sqrt(2/D) Re sum_k g_k e^{ik.x} on the G x G grid of [0, 2pi)^2. With g_k i.i.d. standard complex Gaussian
    this has the law of f_L (same covariance K_L, since Lambda_L = -Lambda_L)."""
    D = k1.size
    A = np.zeros((G, G), dtype=complex)
    np.add.at(A, (k1 % G, k2 % G), g)
    return np.sqrt(2.0 / D) * np.real(np.fft.ifft2(A) * G * G)


def sample_on_grid(k1, k2, G, rng):
    D = k1.size
    g = (rng.standard_normal(D) + 1j * rng.standard_normal(D)) / np.sqrt(2.0)
    return grid_values(g, k1, k2, G)


def periodic_count(mask, structure):
    lab, n = ndimage.label(mask, structure=structure)
    if n == 0:
        return 0
    G = mask.shape[0]
    shifts = [-1, 0, 1] if structure.sum() == 9 else [0]
    rows, cols = [], []
    for s in shifts:
        a, b = lab[0, :], np.roll(lab[G - 1, :], s)
        ok = (a > 0) & (b > 0)
        rows.append(a[ok]); cols.append(b[ok])
        a, b = lab[:, 0], np.roll(lab[:, G - 1], s)
        ok = (a > 0) & (b > 0)
        rows.append(a[ok]); cols.append(b[ok])
    r = np.concatenate(rows) - 1
    c = np.concatenate(cols) - 1
    graph = coo_matrix((np.ones(r.size), (r, c)), shape=(n, n))
    ncomp, _ = connected_components(graph, directed=False)
    return ncomp


FOUR = ndimage.generate_binary_structure(2, 1)
EIGHT = ndimage.generate_binary_structure(2, 2)


def nodal_count(f):
    # dual digital connectivities (4 for {f>0}, 8 for {f<0}) keep the domain count consistent
    return periodic_count(f > 0, FOUR) + periodic_count(f < 0, EIGHT) - 1


def check_pp(L=6.0, trials=20, sub=8, seed=1):
    rng = np.random.default_rng(seed)
    out = []
    for body in ("cube", "ball"):
        k1, k2 = frequencies(L, body)
        D = k1.size
        side = int(np.floor(TWO_PI * L))
        t = (np.arange(side * sub + 1) / sub)  # points of [0, side], sub per unit, endpoints included
        ratios = []
        for _ in range(trials):
            g = (rng.standard_normal(D) + 1j * rng.standard_normal(D)) / np.sqrt(2.0)
            E1 = np.exp(1j * np.outer(t / L, k1))  # (T, D)
            E2 = np.exp(1j * np.outer(t / L, k2))
            vals = np.sqrt(2.0 / D) * np.real((E1 * g) @ E2.T)  # vals[i, j] = phi_L(t_i, t_j)
            sq = vals ** 2
            tot = 0.0
            for i in range(side):
                for j in range(side):
                    tot += sq[i * sub:(i + 1) * sub + 1, j * sub:(j + 1) * sub + 1].max()
            phi = grid_values(g, k1, k2, 4 * int(np.floor(L)) + 8)  # grid mean of phi^2 is exact here
            norm2 = np.mean(phi ** 2)
            ratios.append(tot / (16.0 * (TWO_PI * L) ** 2 * norm2))
        out.append((body, D, max(ratios), float(np.mean(ratios))))
    return out


def monte_carlo(Ls=(8.0, 16.0, 24.0), samples=100, seed=7):
    rng = np.random.default_rng(seed)
    rows = []
    for body in ("cube", "ball"):
        for L in Ls:
            k1, k2 = frequencies(L, body)
            G = int(np.ceil(TWO_PI * L / 0.12 / 16.0)) * 16
            V = (TWO_PI * L) ** 2
            x = np.array([nodal_count(sample_on_grid(k1, k2, G, rng)) / V for _ in range(samples)])
            rows.append((body, L, G, float(x.mean()), float(x.std()), float(x.std() * np.sqrt(V)),
                         float(np.quantile(x, 0.05)), float(x.min())))
    return rows


if __name__ == "__main__":
    print("Lemma PP check (m=2, L=6): body, D, max ratio, mean ratio  [lemma: ratio <= 1]")
    for row in check_pp():
        print("  %-4s D=%4d  max=%.4f  mean=%.4f" % row)
    print("Monte Carlo N(f_L)/V_L (m=2): body, L, grid, mean, sd, sd*sqrt(V_L), 5% quantile, min")
    for row in monte_carlo():
        print("  %-4s L=%4.0f G=%5d  mean=%.5f  sd=%.5f  sd*sqrt(V)=%.4f  q05=%.5f  min=%.5f" % row)
