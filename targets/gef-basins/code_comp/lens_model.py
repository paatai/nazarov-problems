"""Explicit double edge (lens) for U = log|g| - |z|^2/2 with g(z) = (z - a)(z - b) exp(P(z)).
Base design (from search_lens.py): a = -X, b = X, P(z) = p2 z^2 + p4 z^4 + p6 z^6 real and even, chosen so that on the
imaginary axis u(y) = U(iy) has a maximum at 0, minima (saddles of U) at +-y1 and maxima at +-y2.
  scan    : grid over (X, c0 = u''(0), y1, y2); success = descending separatrix of i*y1 ends at +X (then by the two
            reflection symmetries +-i*y1 both join -X and +X: a double edge).
  verify  : for one design, all critical points in a box, all four separatrices of every saddle near the lens traced
            with DOP853, endpoints, margins, then random NON-symmetric perturbations P -> P + sum c_k z^k (k <= 4) and
            a -> a + eta_a, b -> b + eta_b; the double edge must persist.
Usage: python3 lens_model.py scan | verify X p2 p4 p6"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
import itertools
import numpy as np
from scipy.integrate import solve_ivp
from search_lens import design, upp

HERE = os.path.dirname(os.path.abspath(__file__))


class Model:
    def __init__(self, a, b, P):
        """P: complex coefficients P[k] of z^k."""
        self.a, self.b = complex(a), complex(b)
        self.P = np.array(P, dtype=complex)
        n = len(self.P)
        self.P1 = np.array([k * self.P[k] for k in range(1, n)], dtype=complex)
        self.P2 = np.array([k * (k - 1) * self.P[k] for k in range(2, n)], dtype=complex)

    @staticmethod
    def _ev(c, z):
        return np.polyval(c[::-1], z) if len(c) else 0j

    def h(self, z):
        return 1 / (z - self.a) + 1 / (z - self.b) + self._ev(self.P1, z)

    def hp(self, z):
        return -1 / (z - self.a) ** 2 - 1 / (z - self.b) ** 2 + self._ev(self.P2, z)

    def U(self, z):
        return float(np.log(abs((z - self.a) * (z - self.b))) - abs(z) ** 2 / 2 + self._ev(self.P, z).real)

    def D(self, z):
        return 1 - abs(self.hp(z)) ** 2

    def newton(self, z, it=80):
        for _ in range(it):
            if min(abs(z - self.a), abs(z - self.b)) < 1e-6:
                return None
            F = self.h(z) - np.conj(z)
            A = self.hp(z)
            den = abs(A) ** 2 - 1
            if abs(den) < 1e-14:
                return None
            dz = (-np.conj(A) * F - np.conj(F)) / den
            z = z + dz * min(1.0, 0.2 / max(abs(dz), 1e-300))
            if abs(dz) < 1e-15:
                break
        return z if abs(self.h(z) - np.conj(z)) < 1e-11 else None

    def crit(self, box, ng=81):
        found = []
        for x0 in np.linspace(-box, box, ng):
            for y0 in np.linspace(-box, box, ng):
                z = self.newton(complex(x0, y0))
                if z is not None and abs(z.real) < box and abs(z.imag) < box and all(abs(z - w) > 1e-8 for w in found):
                    found.append(z)
        return found

    def trace(self, z0, sign, targets, rcap, Rmax, smax=60.0, max_step=0.005):
        def rhs(t, y):
            g = (np.conj(self.h(complex(y[0], y[1]))) - complex(y[0], y[1])) * sign
            m = abs(g)
            return [g.real / m, g.imag / m]

        evs = []
        for p, r in zip(targets, rcap):
            def ev(t, y, p=p, r=r):
                return abs(complex(y[0], y[1]) - p) - r
            ev.terminal = True
            evs.append(ev)

        def esc(t, y):
            return Rmax - abs(complex(y[0], y[1]))
        esc.terminal = True
        evs.append(esc)
        sol = solve_ivp(rhs, (0, smax), [z0.real, z0.imag], method="DOP853", events=evs, rtol=1e-12, atol=1e-13,
                        max_step=max_step)
        for k in range(len(targets)):
            if len(sol.t_events[k]):
                return k, sol
        return (-2 if len(sol.t_events[-1]) else -1), sol

    def separatrices(self, s, zeros, maxima, Rmax, desc_only=False):
        A = np.exp(-0.5j * np.angle(self.hp(s)))
        out = []
        dirs = ((1j * A, -1, zeros), (-1j * A, -1, zeros), (A, 1, maxima), (-A, 1, maxima))
        for v, sg, tg in dirs[:2] if desc_only else dirs:
            rc = [0.02] * len(tg) if sg < 0 else [min(2e-3, 0.3 * abs(self.D(m))) for m in tg]
            k, sol = self.trace(s + 1e-7 * v, sg, tg, rc, Rmax)
            out.append((k, sol.y[0] + 1j * sol.y[1]))
        return out


def base_model(X, p2, p4, p6):
    return Model(-X, X, [0, 0, p2, 0, p4, 0, p6])


def quick(X, p2, p4, p6, y1):
    M = base_model(X, p2, p4, p6)
    s = complex(0.0, y1)
    A = np.exp(-0.5j * np.angle(M.hp(s)))
    v = 1j * A if (1j * A).real > 0 else -1j * A
    k, _ = M.trace(s + 1e-7 * v, -1, [complex(X, 0), complex(-X, 0)], [0.02, 0.02], 6.0, max_step=0.02)
    return k, M


def scan():
    rows = []
    for X, c0, y1, y2 in itertools.product(np.arange(0.6, 1.55, 0.1), (-0.01, -0.02, -0.03, -0.05, -0.08),
                                           np.arange(0.08, 0.37, 0.04), np.arange(0.5, 1.65, 0.15)):
        if y2 < y1 + 0.3:
            continue
        p2, p4, p6 = design(X, c0, y1, y2)
        if p6 <= 0:
            continue
        u0, u1, u2 = upp(X, p2, p4, p6, 0.0), upp(X, p2, p4, p6, y1), upp(X, p2, p4, p6, y2)
        if not (-1.99 < u0 < -0.003 and u1 > 0.003 and -1.99 < u2 < -0.003):
            continue
        k, M = quick(X, p2, p4, p6, y1)
        if k != 0:
            continue
        Ds, D0, Dt = M.D(complex(0, y1)), M.D(0j), M.D(complex(0, y2))
        rows.append(dict(X=round(X, 3), c0=c0, y1=round(y1, 3), y2=round(y2, 3), p2=p2, p4=p4, p6=p6, D_s=Ds, D_0=D0,
                         D_top=Dt, score=min(-Ds, D0, Dt)))
    rows.sort(key=lambda r: -r["score"])
    print(f"{len(rows)} successful designs; best by min(|D|):")
    for r in rows[:12]:
        print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})
    with open(os.path.join(HERE, "results", "lens_model_scan.json"), "w") as fh:
        json.dump(rows, fh, indent=0)


def lens_check(M, box=2.4, Rmax=5.0, detail=False, rsad=1.2, ng=101, desc_only=False):
    """Critical points in [-box, box]^2; trace separatrices of saddles with |s| < rsad; return the pairs of zeros joined
    by more than one saddle, loops, and details."""
    cps = M.crit(box, ng=ng)
    zeros = [M.a, M.b]
    sad = [z for z in cps if M.D(z) < 0]
    mx = [z for z in cps if M.D(z) > 0]
    res = dict(n_sad=len(sad), n_max=len(mx), saddles=[], crit_near_lens=[[z.real, z.imag, M.D(z)] for z in cps
                                                                           if abs(z) < 0.5])
    pairs = {}
    for s in sad:
        if abs(s) > rsad:
            continue
        sep = M.separatrices(s, zeros, mx, Rmax, desc_only=desc_only)
        ends = [k for k, _ in sep] + ([] if not desc_only else [None, None])
        row = dict(s=[s.real, s.imag], D=M.D(s), zero_ends=ends[:2], max_ends=ends[2:])
        if detail:
            others = [w for w in sad + mx if abs(w - s) > 1e-9]
            row["min_dist_desc_to_other_crit"] = float(min(np.min(np.abs(p[:, None] - np.array(others)[None, :]))
                                                       for _, p in sep[:2]))
            row["max_ends_xy"] = [[mx[k].real, mx[k].imag, M.D(mx[k])] if k >= 0 else None for k in ends[2:]]
            row["desc_lengths"] = [float(np.sum(np.abs(np.diff(p)))) for _, p in sep[:2]]
        res["saddles"].append(row)
        if min(ends[:2]) >= 0:
            if ends[0] == ends[1]:
                res.setdefault("loops", []).append(row["s"])
            else:
                pairs.setdefault(tuple(sorted(ends[:2])), []).append(row["s"])
    res["pairs"] = {str(k): v for k, v in pairs.items()}
    res["double"] = any(len(v) >= 2 for v in pairs.values())
    if detail:
        res["maxima"] = [[m.real, m.imag, M.D(m)] for m in mx if abs(m) < 1.6]
    return res


def verify(X, p2, p4, p6, ntrial=20, seed=7):
    out = dict(model=dict(a=-X, b=X, P={"2": p2, "4": p4, "6": p6}))
    M = base_model(X, p2, p4, p6)
    out["base"] = lens_check(M, detail=True)
    rng = np.random.default_rng(seed)
    for eps in (1e-4, 3e-4, 1e-3, 3e-3, 1e-2):
        ok = 0
        fails = []
        for _ in range(ntrial):
            c = (rng.standard_normal(5) + 1j * rng.standard_normal(5)) * eps / np.sqrt(2)
            P = np.zeros(7, complex)
            P[[2, 4, 6]] = p2, p4, p6
            P[:5] += c
            ea, eb = (rng.standard_normal(2) + 1j * rng.standard_normal(2)) * eps / np.sqrt(2)
            r = lens_check(Model(-X + ea, X + eb, P), box=0.6, rsad=0.6, ng=49, desc_only=True)
            ok += int(r["double"])
            if not r["double"]:
                fails.append(dict(c=[[z.real, z.imag] for z in c], ea=[ea.real, ea.imag], eb=[eb.real, eb.imag],
                                  pairs=r["pairs"], crit_near_lens=r["crit_near_lens"]))
        out[f"perturb_eps_{eps}"] = dict(trials=ntrial, double_edge_persists=ok, fails=fails[:3])
        print(f"eps={eps}: double edge persists in {ok}/{ntrial} random non-symmetric perturbations", flush=True)
    return out


def robust_rank(ntrial=10, eps=1e-3, seed=11):
    """Robustness of the best successful designs per X: fraction of random non-symmetric perturbations of size eps
    that keep the double edge."""
    rows = json.load(open(os.path.join(HERE, "results", "lens_model_scan.json")))
    pick = []
    for X in sorted({r["X"] for r in rows}):
        for c0 in (-0.02, -0.01):
            cand = [r for r in rows if r["X"] == X and r["c0"] == c0]
            if cand:
                pick.append(max(cand, key=lambda r: min(-r["D_s"], r["D_top"])))
    rng = np.random.default_rng(seed)
    out = []
    for r in pick:
        X, p2, p4, p6 = r["X"], r["p2"], r["p4"], r["p6"]
        ok = 0
        for _ in range(ntrial):
            c = (rng.standard_normal(5) + 1j * rng.standard_normal(5)) * eps / np.sqrt(2)
            P = np.zeros(7, complex)
            P[[2, 4, 6]] = p2, p4, p6
            P[:5] += c
            ea, eb = (rng.standard_normal(2) + 1j * rng.standard_normal(2)) * eps / np.sqrt(2)
            ok += int(lens_check(Model(-X + ea, X + eb, P), box=0.6, rsad=0.6, ng=49, desc_only=True)["double"])
        out.append(dict(r, eps=eps, persists=ok, trials=ntrial))
        print(f"X={X} c0={r['c0']} y1={r['y1']} y2={r['y2']} D_s={r['D_s']:.3f} D_0={r['D_0']:.3f} "
              f"D_top={r['D_top']:.3f}: {ok}/{ntrial} at eps={eps}", flush=True)
    with open(os.path.join(HERE, "results", "lens_model_robust.json"), "w") as fh:
        json.dump(out, fh, indent=0)


if __name__ == "__main__":
    if sys.argv[1] == "scan":
        scan()
    elif sys.argv[1] == "robust":
        robust_rank()
    else:
        X, p2, p4, p6 = map(float, sys.argv[2:6])
        res = verify(X, p2, p4, p6)
        b = res["base"]
        print("base:", b["n_sad"], "saddles,", b["n_max"], "maxima in box; pairs:", b["pairs"], "loops:", b.get("loops"))
        for r in b["saddles"]:
            print("  saddle", np.round(r["s"], 6), "D=%.5f" % r["D"], "zeros", r["zero_ends"], "max", r["max_ends"],
                  "min dist desc->other crit %.4f" % r["min_dist_desc_to_other_crit"])
        print("  maxima near lens:", [[round(v, 5) for v in m] for m in b["maxima"]])
        with open(os.path.join(HERE, "results", "lens_model.json"), "w") as fh:
            json.dump(res, fh, indent=1)
