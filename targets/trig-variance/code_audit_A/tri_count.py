"""Component count of the zero set of a function on the torus R^2/(2 pi Z)^2 (audit code, independent of code_A).

Method: each cell of the periodic n x n grid is split into 4 triangles through its centre (values at the centre are
exact samples of f, not averages). The zero set of the piecewise-linear interpolant on this triangulation is a disjoint
union of closed polygons; each crossed triangle contributes one segment joining its two crossed edges. Components are
counted with scipy's connected_components on the graph whose nodes are the crossed edges.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def count_components(V, C):
    """V[i, j] = f(2 pi i/n, 2 pi j/n); C[i, j] = f at the centre of cell (i, j). Returns the number of components."""
    n = V.shape[0]
    s = V > 0
    sc = C > 0
    s10 = np.roll(s, -1, axis=0)                       # node (i+1, j)
    s01 = np.roll(s, -1, axis=1)                       # node (i, j+1)
    s11 = np.roll(s10, -1, axis=1)                     # node (i+1, j+1)
    idx = np.arange(n * n).reshape(n, n)
    # edge ids: H[i,j]=(i,j)-(i+1,j); W[i,j]=(i,j)-(i,j+1); D0..D3 = centre of cell (i,j) to its corners
    H = idx
    W = n * n + idx
    D = [2 * n * n + 4 * idx + d for d in range(4)]
    crossH = s != s10
    crossW = s != s01
    crossD = [sc != s, sc != s10, sc != s11, sc != s01]
    H_top = np.roll(H, -1, axis=1)                     # H[i, j+1]
    W_right = np.roll(W, -1, axis=0)                   # W[i+1, j]
    cH_top = np.roll(crossH, -1, axis=1)
    cW_right = np.roll(crossW, -1, axis=0)
    tris = [
        ((H, crossH), (D[0], crossD[0]), (D[1], crossD[1])),             # bottom
        ((W_right, cW_right), (D[1], crossD[1]), (D[2], crossD[2])),     # right
        ((H_top, cH_top), (D[2], crossD[2]), (D[3], crossD[3])),         # top
        ((W, crossW), (D[3], crossD[3]), (D[0], crossD[0])),             # left
    ]
    rows, cols = [], []
    for (ea, fa), (eb, fb), (ec, fc) in tris:
        for (e1, f1), (e2, f2) in (((ea, fa), (eb, fb)), ((ea, fa), (ec, fc)), ((eb, fb), (ec, fc))):
            m = f1 & f2
            rows.append(e1[m])
            cols.append(e2[m])
    rows = np.concatenate(rows)
    cols = np.concatenate(cols)
    if rows.size == 0:
        return 0
    nodes, inv = np.unique(np.concatenate([rows, cols]), return_inverse=True)
    r, c = inv[: rows.size], inv[rows.size:]
    G = coo_matrix((np.ones(r.size, dtype=np.int8), (r, c)), shape=(nodes.size, nodes.size))
    ncomp, _ = connected_components(G, directed=False)
    return ncomp


def grid_values(func, n):
    x = 2 * np.pi * np.arange(n) / n
    X, Y = np.meshgrid(x, x, indexing="ij")
    h = 2 * np.pi / n
    return func(X, Y), func(X + h / 2, Y + h / 2)


TESTS = [
    ("cos x + 0.3", lambda x, y: np.cos(x) + 0.3, 2),
    ("cos x + cos y + 0.5", lambda x, y: np.cos(x) + np.cos(y) + 0.5, 1),
    ("sin x sin y + 0.1", lambda x, y: np.sin(x) * np.sin(y) + 0.1, 2),
    ("cos 2x + 0.3", lambda x, y: np.cos(2 * x) + 0.3, 4),
    ("cos x cos 3y + 0.2", lambda x, y: np.cos(x) * np.cos(3 * y) + 0.2, 6),
    ("cos(x+2y) + 0.5", lambda x, y: np.cos(x + 2 * y) + 0.5, 2),
    ("cos 4x + cos 4y + 1.2", lambda x, y: np.cos(4 * x) + np.cos(4 * y) + 1.2, 16),
    ("cos x + 0.5 cos 2y", lambda x, y: np.cos(x) + 0.5 * np.cos(2 * y), 2),
    ("cos x + 0.999", lambda x, y: np.cos(x) + 0.999, 2),
    ("sin x + sin y + 1.9", lambda x, y: np.sin(x) + np.sin(y) + 1.9, 1),
    ("cos x cos y + 0.5 cos 2x", lambda x, y: np.cos(x) * np.cos(y) + 0.5 * np.cos(2 * x), None),
]


if __name__ == "__main__":
    import sys
    out = []
    for name, f, expected in TESTS:
        counts = [count_components(*grid_values(f, n)) for n in (64, 128, 256, 512)]
        status = "n/a" if expected is None else ("OK" if all(c == expected for c in counts) else "MISMATCH")
        out.append(f"{name:28s} expected={expected!s:5s} counts(n=64,128,256,512)={counts} {status}")
    text = "\n".join(out)
    print(text)
    if len(sys.argv) > 1:
        open(sys.argv[1], "w").write(text + "\n")
