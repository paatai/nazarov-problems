# Curated by Paata Ivanisvili
# Test 11: continuity of Psi_A, V, g_A along paths of states that cross from the regime without mass points to the
# regime with a mass point outside [-2,2] (A=(2-x)^2, (4-x^2)^2) or at an interior zero of A (A=x^2, (x-1)^2 x^2).
# Largest jump of Psi_A between neighbouring points for N and 2N points: it must decrease with the step.
import numpy as np
from krein_min import *
rng = np.random.default_rng(77)
def path(W, s0, s1, N):
    out = []; reg = []
    for tau in np.linspace(0, 1, N + 1):
        s = (1 - tau) * s0 + tau * s1
        k = W.k
        o = minimizer(W, s[:k], 1 + s[k:])
        if o.res > 1e-8: continue
        out.append(np.concatenate([o.Psi, [o.V, o.g]])); reg.append(len(o.intervals) > 0)
    out = np.array(out)
    jump = np.max(np.abs(np.diff(out, axis=0)), axis=0)
    return jump, sum(reg), len(reg), sum(1 for a, b in zip(reg[:-1], reg[1:]) if a != b)
for name, z, eps in (('(2-x)^2', [2, 2], 0.05), ('x^2', [0, 0], 0.1), ('x^2(x-1)^2', [0, 0, 1, 1], 0.05), ('(4-x^2)^2', [2, 2, -2, -2], 0.02)):
    W = Weight(z); k = W.k
    for tr in range(2):
        s0 = eps * rng.uniform(-1, 1, 2 * k); s1 = eps * rng.uniform(-1, 1, 2 * k)
        if name == '(2-x)^2':
            s0 = np.array([-0.4 * eps, 0.5 * eps * (0.2 + tr)]); s1 = np.array([0.8 * eps, -0.8 * eps])
        s0[k:] /= 2; s1[k:] /= 2
        L = np.linalg.norm(s1 - s0)
        r = []
        for N in (40, 80, 160):
            j, nr, n, tr_ = path(W, s0, s1, N)
            r.append(f"N={N}: jumps Psi ({j[0]:.1e},{j[1]:.1e}) V {j[2]:.1e} g {j[3]:.1e} [{nr}/{n} with eigenvalue, {tr_} transitions]")
        print(f"{name:11s} |s1-s0|={L:.3f}; " + "; ".join(r), flush=True)
