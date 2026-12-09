"""Four-corner set (ratio 1/4, corners +-1+-i): CM integrals Phi_K(w), Phi_C(w) for short words, and the real kernels
k = Re(a K + b C).  Find the real kernels in this 4-dim family for which ALL four vertex tests vanish, and check that some
word of length 2 still gives a non-zero CM integral (as Corollary B' predicts), with rigorous discretisation bounds."""
import numpy as np
from itertools import product
from ssc_tools import KZ, KC, cm_integral

vs = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j])
ifs = [(0.25 + 0j, v * 0.75, False) for v in vs]
L = 8
X0 = 0j  # symmetric discretisation (cell centres)
out = []
words = [(0,), (1,), (2,), (3,)] + [w for w in product(range(4), repeat=2) if w[0] != w[1]]
PK, PC, EK, EC = {}, {}, {}, {}
for w in words:
    PK[w], EK[w] = cm_integral(ifs, w, KZ, L, X0)
    PC[w], EC[w] = cm_integral(ifs, w, KC, L, X0)
    out.append("w=%-7s Phi_K=% .7f%+.7fi (err<=%.1e)  Phi_C=% .7f%+.7fi (err<=%.1e)"
               % (''.join(str(c + 1) for c in w), PK[w].real, PK[w].imag, EK[w], PC[w].real, PC[w].imag, EC[w]))


def real_rows(w):
    # Re(a Phi_K + b Phi_C) as a linear form in (Re a, Im a, Re b, Im b)
    k, c = PK[w], PC[w]
    return np.array([k.real, -k.imag, c.real, -c.imag])


Mv = np.array([real_rows(w) for w in words[:4]])
u, s, vt = np.linalg.svd(Mv)
out.append("\nvertex-test matrix (4 corners x (Re a, Im a, Re b, Im b)) singular values: " + " ".join("%.3e" % x for x in s))
nulldim = int(np.sum(s < 1e-6 * s[0]))
Nsp = vt[4 - nulldim:]                        # orthonormal basis of the (numerical) null space
out.append("null space dimension of the vertex tests: %d" % nulldim)
M2 = np.array([real_rows(w) for w in words[4:]]) @ Nsp.T
s2 = np.linalg.svd(M2, compute_uv=False)
errmax = max(max(EK[w], EC[w]) for w in words[4:]) * 2
out.append("length-2 tests restricted to that null space: singular values " + " ".join("%.3e" % x for x in s2)
           + ";  every unit (a,b) in it has some |Phi_k(w)| >= s_min/sqrt(12) = %.3e  vs error <= %.1e"
           % (s2[-1] / np.sqrt(len(words) - 4), errmax))
null = vt[-1]
out.append("smallest-singular direction (a,b) = (%.6f%+.6fi, %.6f%+.6fi)" % (null[0], null[1], null[2], null[3]))
if s[-1] < 1e-8 * s[0]:
    out.append("=> a real kernel Re(aK+bC) with all four vertex integrals = 0 exists; test words of length 2:")
    best = 0
    for w in words[4:]:
        val = real_rows(w) @ null
        err = abs(null[0] + 1j * null[1]) * EK[w] + abs(null[2] + 1j * null[3]) * EC[w]
        best = max(best, abs(val) - err)
        out.append("   w=%s  Phi_k = % .3e  (bound %.1e)" % (''.join(str(c + 1) for c in w), val, err))
    out.append("   max over length-2 words of (|Phi_k| - error bound) = %.3e  (>0 means certified non-zero)" % best)
else:
    out.append("=> no non-zero kernel in the family kills all four vertex tests (matrix nonsingular)")
# kernels k_t: vertex test at corner 1 vanishes at t_*
k1, c1 = PK[(0,)], PC[(0,)]
tstar = -0.75 - 0.25 * k1.real / c1.real
out.append("\nk_t = Re K/4 + (t+3/4) Re C: vertex-1 integral vanishes at t_* = %.6f" % tstar)
for w in words[1:]:
    val = 0.25 * PK[w].real + (tstar + 0.75) * PC[w].real
    out.append("   t_*: w=%-3s Phi = % .3e (bound %.1e)" % (''.join(str(c + 1) for c in w), val, 0.25 * EK[w] + abs(tstar + .75) * EC[w]))
open(__file__.replace('.py', '.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
