"""Large multi-start search over (1-separated real frequencies, complex coefficients).

usage: OMP_NUM_THREADS=1 python3 search.py N starts gmax [out.json]
Initialisations cycle through: rand, int, dil, chirp, blocks.
Reports the best true ratio (fine quadrature) and the integer baseline.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, json, time
from multiprocessing import Pool
from core import optimize_joint, ratio, best_coeffs, lam_from_gaps

INITS = ["rand", "int", "dil", "chirp", "blocks"]


def init_gaps(kind, N, gmax, rng):
    if kind == "rand":
        return rng.uniform(0, gmax, N - 1)
    if kind == "int":
        return rng.uniform(0, 0.05, N - 1)
    if kind == "dil":
        g = rng.uniform(0.3, min(0.95, gmax))
        return np.clip(g + rng.normal(0, 0.05, N - 1), 0, gmax)
    if kind == "chirp":
        a, b = rng.uniform(0, min(1.0, gmax), 2)
        return np.linspace(a, b, N - 1)
    if kind == "blocks":
        g = np.zeros(N - 1)
        cuts = np.sort(rng.choice(np.arange(1, N - 1), size=rng.integers(1, max(2, N // 4)), replace=False))
        g[cuts - 1] = rng.uniform(0, min(1.0, gmax), len(cuts))
        return g
    raise ValueError(kind)


def one(args):
    N, s, gmax = args
    rng = np.random.default_rng(12345 + 7919 * s + N)
    kind = INITS[s % len(INITS)]
    g0 = init_gaps(kind, N, gmax, rng)
    a0 = rng.normal(size=N) + 1j * rng.normal(size=N)
    lam, a, _ = optimize_joint(N, g0=g0, a0=a0, gmax=gmax, eps=1e-3, maxiter=2000)
    lam, a, _ = optimize_joint(N, g0=np.clip(np.diff(lam) - 1, 0, gmax), a0=a, gmax=gmax, eps=1e-5, maxiter=4000)
    r = ratio(lam, a, M=int(16 * lam[-1] + 600))
    return float(r), kind, lam.tolist(), a.real.tolist(), a.imag.tolist()


if __name__ == "__main__":
    N = int(sys.argv[1]); starts = int(sys.argv[2]); gmax = float(sys.argv[3])
    out = sys.argv[4] if len(sys.argv) > 4 else f"search_N{N}_g{gmax}.json"
    t0 = time.time()
    with Pool(8) as P:
        res = P.map(one, [(N, s, gmax) for s in range(starts)], chunksize=1)
    res.sort(key=lambda r: r[0])
    by_kind = {}
    for r in res:
        by_kind.setdefault(r[1], r[0])
    best = res[0]
    lam = np.array(best[2]); a = np.array(best[3]) + 1j * np.array(best[4])
    rpol, apol = best_coeffs(lam, b0=a)
    rint, _ = best_coeffs(np.arange(N, dtype=float), b0=np.ones(N))
    print(f"N={N} gmax={gmax} starts={starts} time={time.time()-t0:.0f}s")
    print("  best per init:", {k: round(v, 4) for k, v in by_kind.items()})
    print(f"  best ratio {best[0]:.5f} (polished SOCP {rpol:.5f});  integer best {rint:.5f};  real/int {rpol/rint:.4f}")
    print("  gaps-1 of best:", np.round(np.diff(lam) - 1, 3).tolist())
    json.dump({"N": N, "gmax": gmax, "best_ratio": rpol, "int_ratio": rint, "lam": lam.tolist(),
               "a_re": apol.real.tolist(), "a_im": apol.imag.tolist(),
               "top10": [r[0] for r in res[:10]]}, open(out, "w"))
