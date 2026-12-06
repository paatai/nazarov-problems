"""Explicit search for a double edge ("lens") in g(z) = (z^2 - X^2) exp(P(z)), P(z) = p2 z^2 + p4 z^4 + p6 z^6 (real),
U = log|g| - |z|^2/2.  By symmetry the imaginary axis is invariant; on it u(y) = log(y^2+X^2) - (1/2+p2) y^2 + p4 y^4
- p6 y^6, and since Delta U = -2 a local max of u is a maximum of U iff -2 < u'' < 0, a local min of u is a saddle.
Design: u has max at 0, min at y1, max at y2.  Then check in 2-D (closed-form h = g'/g, Newton, ODE tracing) that the
saddles +-i y1 send both descending separatrices to -X and +X (double edge) and that the face of the maximum 0 has
degree 2.  Usage: python3 search_lens.py"""
import os
import sys

sys.dont_write_bytecode = True

import json
import math
import itertools
import numpy as np
from scipy.integrate import solve_ivp


def design(X, c0, y1, y2):
    t1, t2 = y1 * y1, y2 * y2
    p2 = (2 / X ** 2 - 1 - c0) / 2
    r1 = (1 + 2 * p2) - 2 / (t1 + X ** 2)
    r2 = (1 + 2 * p2) - 2 / (t2 + X ** 2)
    A = np.array([[4 * t1, -6 * t1 ** 2], [4 * t2, -6 * t2 ** 2]])
    p4, p6 = np.linalg.solve(A, [r1, r2])
    return p2, p4, p6


def upp(X, p2, p4, p6, y):
    t = y * y
    psi = 2 / (t + X ** 2) - (1 + 2 * p2) + 4 * p4 * t - 6 * p6 * t * t
    dpsi = -2 / (t + X ** 2) ** 2 + 4 * p4 - 12 * p6 * t
    return psi + 2 * t * dpsi


class Model:
    def __init__(self, X, p2, p4, p6):
        self.X, self.p = X, (p2, p4, p6)

    def h(self, z):
        X, (p2, p4, p6) = self.X, self.p
        return 1 / (z - X) + 1 / (z + X) + 2 * p2 * z + 4 * p4 * z ** 3 + 6 * p6 * z ** 5

    def hp(self, z):
        X, (p2, p4, p6) = self.X, self.p
        return -1 / (z - X) ** 2 - 1 / (z + X) ** 2 + 2 * p2 + 12 * p4 * z ** 2 + 30 * p6 * z ** 4

    def U(self, z):
        X, (p2, p4, p6) = self.X, self.p
        return math.log(abs(z * z - X * X)) - abs(z) ** 2 / 2 + (p2 * z ** 2 + p4 * z ** 4 + p6 * z ** 6).real

    def grad(self, z):
        return np.conj(self.h(z)) - z

    def crit(self, box, ng=41):
        found = []
        for x0 in np.linspace(-box, box, ng):
            for y0 in np.linspace(-box, box, ng):
                z = complex(x0, y0)
                if min(abs(z - self.X), abs(z + self.X)) < 1e-3:
                    continue
                for _ in range(60):
                    if min(abs(z - self.X), abs(z + self.X)) < 1e-6:
                        break
                    F = self.h(z) - np.conj(z)
                    a = self.hp(z)
                    den = abs(a) ** 2 - 1
                    if abs(den) < 1e-14:
                        break
                    dz = (-np.conj(a) * F - np.conj(F)) / den
                    lam = min(1.0, 0.25 / max(abs(dz), 1e-300))
                    z = z + lam * dz
                    if abs(dz) < 1e-14 or abs(z) > 3 * box:
                        break
                if min(abs(z - self.X), abs(z + self.X)) < 1e-6:
                    continue
                if abs(z) < box and abs(self.h(z) - np.conj(z)) < 1e-11:
                    if all(abs(z - w) > 1e-7 for w in found):
                        found.append(z)
        return [(z, 1 - abs(self.hp(z)) ** 2) for z in found]

    def trace(self, z0, sign, targets, rcap, Rmax, smax=80.0):
        def rhs(t, y):
            g = self.grad(complex(y[0], y[1])) * sign
            a = abs(g)
            return [g.real / a, g.imag / a]

        evs = []
        for k, (p, r) in enumerate(zip(targets, rcap)):
            def ev(t, y, p=p, r=r):
                return abs(complex(y[0], y[1]) - p) - r
            ev.terminal = True
            evs.append(ev)

        def esc(t, y):
            return Rmax - abs(complex(y[0], y[1]))
        esc.terminal = True
        evs.append(esc)
        sol = solve_ivp(rhs, (0, smax), [z0.real, z0.imag], events=evs, rtol=1e-10, atol=1e-12, max_step=0.02)
        for k in range(len(targets)):
            if len(sol.t_events[k]):
                return k, sol
        return -1, sol


def analyze(X, p2, p4, p6, box=3.2, Rmax=4.5):
    M = Model(X, p2, p4, p6)
    cps = M.crit(box)
    zeros = [complex(X, 0), complex(-X, 0)]
    sad = [z for z, D in cps if D < 0]
    mx = [z for z, D in cps if D > 0]
    rz = [0.05, 0.05]
    rm = [1e-3] * len(mx)
    res = dict(X=X, p2=p2, p4=p4, p6=p6, n_sad=len(sad), n_max=len(mx), saddles=[], maxima=[[z.real, z.imag] for z in mx],
               D_max=[1 - abs(M.hp(z)) ** 2 for z in mx])
    deg = np.zeros(len(mx), int)
    for s in sad:
        hp = M.hp(s)
        A = np.exp(-0.5j * np.angle(hp))
        ends = []
        for v, sg, tg, rc in ((1j * A, -1, zeros, rz), (-1j * A, -1, zeros, rz), (A, 1, mx, rm), (-A, 1, mx, rm)):
            k, _ = M.trace(s + 1e-6 * v, sg, tg, rc, Rmax)
            ends.append(k)
        for k in ends[2:]:
            if k >= 0:
                deg[k] += 1
        res["saddles"].append(dict(s=[s.real, s.imag], D=1 - abs(hp) ** 2, zeros=ends[:2], maxima=ends[2:]))
    res["deg"] = deg.tolist()
    i0 = [k for k, z in enumerate(mx) if abs(z) < 1e-6]
    res["deg_center"] = int(deg[i0[0]]) if i0 else -1
    pair = [tuple(sorted(d["zeros"])) for d in res["saddles"] if min(d["zeros"]) >= 0 and d["zeros"][0] != d["zeros"][1]]
    res["n_saddles_joining_minusX_plusX"] = pair.count((0, 1))
    res["n_loops"] = sum(1 for d in res["saddles"] if d["zeros"][0] == d["zeros"][1] and d["zeros"][0] >= 0)
    return res


def quick(X, p2, p4, p6, y1, y2, Rmax=6.0):
    """By the symmetries z -> -conj(z) and z -> conj(z), the saddles +-i y1 both join -X and +X iff the descending
    separatrix of i y1 that leaves to the right ends at +X."""
    M = Model(X, p2, p4, p6)
    s = complex(0.0, y1)
    hp = M.hp(s)
    A = np.exp(-0.5j * np.angle(hp))
    v = 1j * A
    if v.real < 0:
        v = -v
    k, sol = M.trace(s + 1e-7 * v, -1, [complex(X, 0), complex(-X, 0)], [0.02, 0.02], Rmax)
    D = dict(D_s=1 - abs(hp) ** 2, D_0=1 - abs(M.hp(0j)) ** 2, D_top=1 - abs(M.hp(complex(0, y2))) ** 2)
    return k, D, sol


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "quick":
    rows = []
    grid = ((1.2, 1.4, 1.6, 1.8, 2.0, 2.2), (-1.5, -1.0, -0.5), (0.5, 0.7, 0.9, 1.2, 1.5), (1.3, 1.6, 1.9, 2.3, 2.7))
    if len(sys.argv) > 2 and sys.argv[2] == "cusp":
        grid = ((0.7, 0.85, 1.0, 1.2, 1.4), (-0.02, -0.05, -0.1, -0.2), (0.04, 0.08, 0.15, 0.25), (0.6, 0.9, 1.2, 1.6))
    for X, c0, y1, y2 in itertools.product(*grid):
        if y2 < y1 + 0.3:
            continue
        p2, p4, p6 = design(X, c0, y1, y2)
        if p6 <= 0:
            continue
        a, b, c = upp(X, p2, p4, p6, 0.0), upp(X, p2, p4, p6, y1), upp(X, p2, p4, p6, y2)
        if not (-1.99 < a < -0.005 and b > 0.005 and -1.99 < c < -0.005):
            continue
        k, D, sol = quick(X, p2, p4, p6, y1, y2)
        rows.append(dict(X=X, c0=c0, y1=y1, y2=y2, p2=p2, p4=p4, p6=p6, end=k, upp=[a, b, c], **D))
        print(f"X={X} c0={c0} y1={y1} y2={y2} p=({p2:.4f},{p4:.4f},{p6:.5f}) u''=({a:.2f},{b:.2f},{c:.2f}) "
              f"D_s={D['D_s']:.3f} D_0={D['D_0']:.3f} D_top={D['D_top']:.3f} -> end {k} "
              f"({'+X: DOUBLE EDGE' if k == 0 else ('-X' if k == 1 else 'escape')})", flush=True)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "results", "search_lens_quick.json"), "w") as fh:
        json.dump(rows, fh, indent=0)
    sys.exit(0)

if __name__ == "__main__":
    cands = []
    for X, c0, y1, y2 in itertools.product((1.2, 1.4, 1.6, 1.8, 2.0), (-1.5, -1.0, -0.5), (0.6, 0.9, 1.2, 1.5),
                                           (1.5, 1.9, 2.3, 2.7)):
        if y2 < y1 + 0.5:
            continue
        p2, p4, p6 = design(X, c0, y1, y2)
        if p6 <= 0:
            continue
        a, b, c = upp(X, p2, p4, p6, 0.0), upp(X, p2, p4, p6, y1), upp(X, p2, p4, p6, y2)
        if -1.9 < a < -0.1 and b > 0.1 and -1.9 < c < -0.1:
            cands.append((X, c0, y1, y2, p2, p4, p6, a, b, c))
    print("1-D admissible designs:", len(cands))
    out = []
    for X, c0, y1, y2, p2, p4, p6, a, b, c in cands:
        r = analyze(X, p2, p4, p6, box=max(3.2, y2 + 0.8), Rmax=max(4.5, y2 + 2.0))
        r.update(c0=c0, y1=y1, y2=y2, upp=[a, b, c])
        out.append(r)
        print(f"X={X} c0={c0} y1={y1} y2={y2}: saddles {r['n_sad']} maxima {r['n_max']} deg(0)={r['deg_center']} "
              f"#saddles joining -X,+X = {r['n_saddles_joining_minusX_plusX']} loops={r['n_loops']}", flush=True)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "results", "search_lens.json"), "w") as fh:
        json.dump(out, fh, indent=0)
