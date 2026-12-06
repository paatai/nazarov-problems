"""Numerical profile of C_N(Delta) = inf over Delta-separated N-point lam of
int_{-1/2}^{1/2}|sum a_j e^{2 pi i lam_j t}| dt / sum |a_j|/j
(equivalently the best constant on an interval of length Delta for 1-separated lam, up to the factor Delta).

usage: OMP_NUM_THREADS=1 NPROC=1 python3 -u delta_profile.py seed N D1 D2 ... > delta_profile_N32.txt
seed is a .json file (keys lam, a_re, a_im) or a text file of configs/ (columns lambda, Re a, Im a).
Starts: the seed configuration clipped or rescaled, plus four dilated lattices; the best of all is reported and its
configuration is written to configs/delta_N{N}_D{D}.txt.  Section 6.3 is recomputed from these files by
verify_tables.py.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, json
from multiprocessing import Pool
from core import optimize_joint, best_coeffs, ratio

HERE = os.path.dirname(os.path.abspath(__file__))


def run(args):
    D, N, g_seed, a_seed, kind = args
    gmin = D - 1.0
    gmax = max(3.0, 2 * D)
    rng = np.random.default_rng(int(100 * D) + kind)
    if kind == 0:
        g0 = np.clip(g_seed, gmin, gmax)
    elif kind == 1:
        g0 = np.clip(g_seed * D, gmin, gmax)
    else:
        step = rng.uniform(max(D, 1.0), 2 * np.ceil(D / 2 + 1e-9) * 1.0)
        g0 = np.full(N - 1, step - 1.0)
    a0 = a_seed + 0.05 * rng.normal(size=N)
    lam, a, _ = optimize_joint(N, g0=g0, a0=a0, gmax=gmax, gmin=gmin, eps=1e-3, maxiter=3000)
    lam, a, _ = optimize_joint(N, g0=np.clip(np.diff(lam) - 1, gmin, gmax), a0=a, gmax=gmax, gmin=gmin,
                               eps=1e-5, maxiter=6000)
    return D, float(ratio(lam, a, M=int(16 * lam[-1] + 600))), lam, a


def load_seed(path):
    if path.endswith(".json"):
        d = json.load(open(path))
        return np.array(d["lam"], float), np.array(d["a_re"]) + 1j * np.array(d["a_im"])
    d = np.loadtxt(path, ndmin=2)
    return d[:, 0], d[:, 1] + 1j * d[:, 2]


if __name__ == "__main__":
    lam, a = load_seed(sys.argv[1])
    N = int(sys.argv[2])
    Ds = [float(x) for x in sys.argv[3:]]
    assert len(lam) == N
    gs = np.diff(lam) - 1
    jobs = [(D, N, gs, a, k) for D in Ds for k in range(6)]
    out = []
    with Pool(int(os.environ.get("NPROC", "8"))) as P:
        for k, o in enumerate(P.imap(run, jobs, chunksize=1)):
            out.append(o)
            print(f"[{k + 1}/{len(jobs)}] Delta={o[0]:.2f} ratio={o[1]:.6f}", file=sys.stderr, flush=True)
    for D in Ds:
        cand = [o for o in out if o[0] == D]
        best = min(cand, key=lambda o: o[1])
        lamb, ab = best[2], best[3]
        rpol, apol = best_coeffs(lamb)
        if rpol < best[1]:
            ab = apol
        r = min(rpol, best[1])
        g = np.diff(lamb)
        hdr = f"N={N} Delta={D:.2f} reported_ratio={r:.8f}\nlambda  Re(a)  Im(a)"
        np.savetxt(os.path.join(HERE, "configs", f"delta_N{N}_D{D:.2f}.txt"),
                   np.column_stack([lamb - lamb[0], ab.real, ab.imag]), fmt="%.12f", header=hdr)
        print(f"N={N} Delta={D:.2f}: C_N(Delta) <= {r:.6f}   gaps in [{g.min():.3f},{g.max():.3f}]", flush=True)
