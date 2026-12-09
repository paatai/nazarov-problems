"""Check of Lemma 7.1 (skew shift): for S_k(z) = a z + (1-a) v_k with vertex set invariant under zeta = e^{2 pi i/n}
(v_{k+1} = zeta v_k for the n polygon vertices, optional centre vertex 0 fixed), the level-L points with base point 0
satisfy  S^{(a zeta)}_w(0) = c * S^{(a)}_{Tw}(0),  c = (1 - a zeta)/(1 - a),  (Tw)_j = w_j + (j-1) mod n (centre fixed).
Output: skew_shift_check.txt
"""
import itertools
import numpy as np


def level_points(a, verts, L):
    out = {}
    for w in itertools.product(range(len(verts)), repeat=L):
        z = 0j
        for k in reversed(w):
            z = a * z + (1 - a) * verts[k]
        out[w] = z
    return out


def T(w, n):
    return tuple((wj + j) % n if wj < n else wj for j, wj in enumerate(w))


lines = []
for name, n, centre, alpha, L in [("H6", 6, False, 0.3, 5), ("H7", 6, True, 1.1, 4), ("T3", 3, False, 0.7, 7),
                                  ("Sq4", 4, False, 0.2, 6)]:
    r = 1.0 / (n + (1 if centre else 0)) if name != "T3" else 1.0 / 3
    if name == "Sq4":
        r = 0.25
    zeta = np.exp(2j * np.pi / n)
    verts = [zeta ** k for k in range(n)] + ([0j] if centre else [])
    a = r * np.exp(1j * alpha)
    P = level_points(a, verts, L)
    Q = level_points(a * zeta, verts, L)
    c = (1 - a * zeta) / (1 - a)
    dev = max(abs(Q[w] - c * P[T(w, n)]) for w in Q)
    lines.append("%-4s alpha=%.2f L=%d: max |S'_w(0) - c S_Tw(0)| = %.2e   (|c|^-2 = %.6f)" % (name, alpha, L, dev, abs(c) ** -2))
open("skew_shift_check.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
