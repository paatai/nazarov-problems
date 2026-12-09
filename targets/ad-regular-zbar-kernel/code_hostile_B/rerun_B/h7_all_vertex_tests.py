"""Rotation-free H7(r0): six maps of ratio r1 fixing the hexagon vertices, a centre map z -> r0 z, 6 r1 + r0 = 1 (SSC for
0 < r1 < 1/6). The centre CM integral vanishes for every r0 by the 6-fold symmetry (K(e^{i pi/3} y) = -K(y)); the vertex
integrals are real (reflection symmetry) and equal up to the factor -1 per rotation step. We locate r0* where the vertex
integral vanishes (all first-level CM tests for K vanish) and then test the words of length 2 with rigorous bounds.
Output: h7_all_vertex_tests.txt
"""
import numpy as np
from ssc_tools import cm_integral, KZ

L = 6
hexa = np.exp(2j * np.pi * np.arange(6) / 6)


def ifs(r0):
    r1 = (1 - r0) / 6
    return [(r1 + 0j, v * (1 - r1), False) for v in hexa] + [(r0 + 0j, 0j, False)]


def phi(r0, w):
    return cm_integral(ifs(r0), w, KZ, L, 0j)


lines = ["H7(r0), base point 0, level %d; Phi_K(vertex 0) and Phi_K(centre) along r0" % L]
grid = np.linspace(0.02, 0.6, 30)
vals = []
for r0 in grid:
    v, e = phi(r0, (0,))
    c, ec = phi(r0, (6,))
    vals.append(v.real)
    lines.append("r0=%.3f  Phi(vertex)=%+.6f%+.1ei (err %.1e)   Phi(centre)=%+.1e%+.1ei" % (r0, v.real, v.imag, e, c.real, c.imag))
sgn = np.sign(vals)
idx = [i for i in range(len(vals) - 1) if sgn[i] != sgn[i + 1]]
if idx:
    a, b = grid[idx[0]], grid[idx[0] + 1]
    for _ in range(40):
        m = 0.5 * (a + b)
        if np.sign(phi(m, (0,))[0].real) == np.sign(phi(a, (0,))[0].real):
            a = m
        else:
            b = m
    r0s = 0.5 * (a + b)
    lines.append("vertex integral changes sign: r0* = %.8f (level-%d root)" % (r0s, L))
    best = (0, None, None)
    for i in range(7):
        for j in range(7):
            if i == j:
                continue
            val, err = phi(r0s, (i, j))
            lines.append("  r0*: w=%d%d  Phi_K=%+.4e%+.4ei  bound %.1e" % (i, j, val.real, val.imag, err))
            if abs(val) - err > best[0]:
                best = (abs(val) - err, (i, j), abs(val))
    lines.append("best length-2 word %s: |Phi_K| = %.3e, |Phi_K| - bound = %.3e (>0: certified non-zero)"
                 % (best[1], best[2], best[0]))
    v1, e1 = phi(r0s, (0,))
    dv = abs(phi(r0s + 1e-4, (0,))[0] - phi(r0s - 1e-4, (0,))[0]) / 2e-4
    lines.append("at r0*: |Phi(vertex)| = %.1e <= bound %.1e; d Phi(vertex)/d r0 = %.3f (root located to ~bound/derivative = %.1e)"
                 % (abs(v1), e1, dv, e1 / dv))
else:
    lines.append("no sign change of the vertex integral on the grid")
open("h7_all_vertex_tests.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))

if idx:
    from ssc_tools import J_ratio, richardson
    res = J_ratio(ifs(r0s), 5)
    jk = [r[2][0] for r in res]
    jc = [r[2][1] for r in res]
    extra = "energy at r0*: J_K(L=5)=%.6f, J_C(L=5)=%.6f, ratio %.5f (L=4: %.5f)" % (jk[-1], jc[-1], jk[-1] / jc[-1], jk[-2] / jc[-2])
    print(extra)
    open("h7_all_vertex_tests.txt", "a").write(extra + "\n")
