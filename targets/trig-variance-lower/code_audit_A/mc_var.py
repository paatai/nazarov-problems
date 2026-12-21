"""Audit numerics (evidence only): Monte Carlo for Var N(f_L) / L^2 on T^2 and a check of Lemma 5.1 (V - N in {0, 1}).

The field Re sum_{k in Lambda_L} z_k e^{i k.x} (z_k i.i.d. standard complex Gaussian; same law as f_L up to a constant
factor, which does not change zero sets) is sampled on an n x n periodic grid by one inverse FFT.

N (nodal components): marching squares on the periodic grid.  Nodes are the grid edges with a sign change; inside each
cell the 2 or 4 crossing edges are joined by segments; a saddle cell (4 crossings) is resolved by the sign of the bilinear
saddle value.  N = number of connected components of this graph.
V (nodal domains): grid vertices joined to horizontal/vertical neighbours of the same sign, plus the diagonal of a saddle
cell whose corners have the sign of the saddle value (the same rule, so V and N describe one curve system).
Usage: python3 mc_var.py cutoff L samples grid_factor seed
"""
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def sample_field(L, n, cutoff, rng):
    A = np.zeros((n, n), dtype=complex)
    k = np.arange(-L, L + 1)
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    mask = np.ones_like(K1, dtype=bool) if cutoff == "cube" else (K1 ** 2 + K2 ** 2 <= L * L)
    z = rng.standard_normal(mask.sum()) + 1j * rng.standard_normal(mask.sum())
    A[K1[mask] % n, K2[mask] % n] = z
    return np.fft.ifft2(A).real * n * n


def count(f):
    n = f.shape[0]
    s = f > 0
    idx = np.arange(n * n).reshape(n, n)
    a = f
    b = np.roll(f, -1, axis=1)
    c = np.roll(np.roll(f, -1, axis=0), -1, axis=1)
    d = np.roll(f, -1, axis=0)
    sa, sb, sc, sd = a > 0, b > 0, c > 0, d > 0
    # node ids: H[i,j] (edge (i,j)-(i,j+1)) -> idx; V[i,j] (edge (i,j)-(i+1,j)) -> n*n + idx
    top = idx
    bottom = np.roll(idx, -1, axis=0)
    left = n * n + idx
    right = n * n + np.roll(idx, -1, axis=1)
    act_top, act_right = sa != sb, sb != sc
    act_bottom, act_left = sd != sc, sa != sd
    nact = act_top.astype(int) + act_right + act_bottom + act_left
    saddle = nact == 4
    den = a + c - b - d
    sv = np.where(saddle, (a * c - b * d) / np.where(den == 0, 1e-300, den), 0.0)
    center_like_a = (sv > 0) == sa
    rows, cols = [], []
    two = nact == 2
    edges = [(act_top, top), (act_right, right), (act_bottom, bottom), (act_left, left)]
    # two-crossing cells: join the two active edges
    first = np.full((n, n), -1)
    second = np.full((n, n), -1)
    for act, ids in edges:
        put1 = two & act & (first < 0)
        first[put1] = ids[put1]
        put2 = two & act & ~put1 & (first >= 0) & (second < 0)
        second[put2] = ids[put2]
    rows.append(first[two]); cols.append(second[two])
    # saddle cells
    m1 = saddle & center_like_a
    m2 = saddle & ~center_like_a
    rows += [top[m1], left[m1], top[m2], right[m2]]
    cols += [right[m1], bottom[m1], left[m2], bottom[m2]]
    r = np.concatenate(rows); cc = np.concatenate(cols)
    active = np.zeros(2 * n * n, dtype=bool)
    active[top[act_top]] = True
    active[left[act_left]] = True
    G = coo_matrix((np.ones(len(r)), (r, cc)), shape=(2 * n * n, 2 * n * n))
    ncomp, lab = connected_components(G, directed=False)
    N = len(np.unique(lab[active]))
    # domains
    right_v = np.roll(idx, -1, axis=1)
    down_v = np.roll(idx, -1, axis=0)
    diag_v = np.roll(right_v, -1, axis=0)
    rr = [idx[sa == sb], idx[sa == sd]]
    cc2 = [right_v[sa == sb], down_v[sa == sd]]
    rr.append(idx[m1]); cc2.append(diag_v[m1])          # a-c diagonal when the saddle has the sign of a
    rr.append(right_v[m2]); cc2.append(down_v[m2])      # b-d diagonal otherwise
    r2 = np.concatenate(rr); c2 = np.concatenate(cc2)
    G2 = coo_matrix((np.ones(len(r2)), (r2, c2)), shape=(n * n, n * n))
    V, _ = connected_components(G2, directed=False)
    return N, V


if __name__ == "__main__":
    cutoff, L, S, gf, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    rng = np.random.default_rng(seed)
    n = gf * L
    Ns, Vs = [], []
    for _ in range(S):
        N, V = count(sample_field(L, n, cutoff, rng))
        Ns.append(N); Vs.append(V)
    Ns, Vs = np.array(Ns, float), np.array(Vs, float)
    dv = Vs - Ns
    var = Ns.var(ddof=1)
    m4 = ((Ns - Ns.mean()) ** 4).mean()
    se_var = np.sqrt(max(m4 - var ** 2 * (S - 3) / (S - 1), 0) / S)
    print(f"{cutoff} L={L} grid={n} samples={S}: EN/L^2={Ns.mean() / L**2:.4f}  VarN/L^2={var / L**2:.4f} +- {se_var / L**2:.4f}  "
          f"V-N values {sorted(set(dv.astype(int)))} (frac V-N=1: {np.mean(dv == 1):.3f})", flush=True)
