# Curated by Paata Ivanisvili
# LP with validation on an independent finer grid.  usage: python3 lp_run.py s d config
import numpy as np, sys, time, json
from lpgen import Family, build
from scipy.optimize import linprog

def grids(s, d, fine=False):
    D = d if np.isfinite(d) else 4 * s + 8
    tmax = 4 * D + 40
    if not fine:
        taus = np.concatenate([[1e-3, 1e-2, 3e-2, 0.1], np.linspace(0.2, tmax, int(6 * D) + 60), np.geomspace(tmax * 1.05, 1e4, 30)])
        Ls = list(range(0, int(1.5 * D) + 10)) + [int(x) for x in np.geomspace(1.5 * D + 12, 3000, 12)]
    else:
        taus = np.concatenate([np.geomspace(1e-4, 0.2, 15), np.linspace(0.2013, tmax, int(25 * D) + 300), np.geomspace(tmax * 1.01, 1e5, 80)])
        Ls = list(range(0, int(3 * D) + 20)) + [int(x) for x in np.geomspace(3 * D + 25, 1e5, 25)]
    return taus, sorted(set(Ls))

def config(name, s):
    if name == 'P':   # polynomial families only
        ks = np.arange(2.25, s + 2.0, 0.5); lams = []
    elif name == 'C':
        ks = np.arange(0.3, s + 3.0, 0.35); lams = [0.52, 0.6, 0.7, 0.8, 0.9, 0.98, 1.02, 1.1, 1.25, 1.5, 2.0, 3.0, 5.0]
    elif name == 'O':  # odd integers only (rational class)
        ks = np.arange(3, s + 2.0, 2.0); lams = []
    elif name == 'OP':  # odd integers + polynomial noninteger
        ks = np.concatenate([np.arange(3, s + 2.0, 2.0), np.arange(2.25, s + 2.0, 0.5)]); lams = []
    ks = [k if (abs(k - round(k)) > 0.04 or name in ('O', 'OP')) else k + 0.07 for k in ks]
    ks = [k for k in ks if abs((s - k) / 2 - round((s - k) / 2)) > 0.02 or (s - k) > 0]
    return ks, lams

def run(s, d, name, wexp=6.0, verbose=True):
    ks, lams = config(name, s)
    fams = [Family(1.0)] + [Family(k, lams=lams) for k in ks]
    fams = [f for f in fams if f.ns.shape[1] > 0]
    taus, Ls = grids(s, d)
    A = build(fams, s, d, Ls, taus)
    cs = np.abs(A).max(axis=0) + 1e-300; A = A / cs
    Lrep = np.repeat(np.array(Ls), len(taus)); trep = np.tile(taus, len(Ls))
    W = np.where(Lrep == 1, (1 + trep) ** -wexp, 0.0)
    n = A.shape[1]; t0 = time.time()
    r = linprog(np.r_[np.zeros(n), -1], A_ub=np.hstack([-A, W[:, None]]), b_ub=np.zeros(len(A)),
                bounds=[(-1, 1)] * n + [(None, 1)], method='highs-ds', options=dict(time_limit=900))
    out = dict(s=s, d=float(d), config=name, ncol=n, nrow=len(A), status=int(r.status), time=round(time.time() - t0, 1))
    if r.x is None or r.x[-1] <= 0:
        out['delta'] = None if r.x is None else float(r.x[-1]); print(json.dumps(out), flush=True); return out, None, None
    x = r.x[:-1] / cs
    out['delta'] = float(r.x[-1])
    # validation on a finer grid
    tf, Lf = grids(s, d, fine=True)
    Af = build(fams, s, d, Lf, tf)
    bf = (Af @ x).reshape(len(Lf), len(tf))
    # normalised: each row of build() is scaled by the max modulus of the family entries at that (l,tau)
    out['valid_min'] = float(bf.min())
    i, j = np.unravel_index(np.argmin(bf), bf.shape)
    out['valid_argmin'] = (int(Lf[i]), float(tf[j]))
    out['l1_min'] = float(bf[Lf.index(1)].min())
    print(json.dumps(out), flush=True)
    return out, fams, x

if __name__ == "__main__":
    s = float(sys.argv[1]); d = float(sys.argv[2]) if sys.argv[2] != 'inf' else np.inf
    for name in sys.argv[3].split(','):
        run(s, d, name)
