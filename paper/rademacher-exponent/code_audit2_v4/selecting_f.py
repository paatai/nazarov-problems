"""Auditor 2 (v4 r1 confirmation): same replay as winner_structure.py (same random streams). For each returned set,
record the f that selected it (the previous iterate of alt()), and print, for the winners at mu = 2^-9 and 2^-10,
the largest |a_j| (j >= 7) of that f, and the number of runs of the X_+ and X_- sections.
Run:  PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 python3 selecting_f.py > selecting_f.txt
"""
import numpy as np
import winner_structure as ws
import general_search as gsm
from winner_structure2 import runs

sel = {}


def alt_rec(E, N, xi, b, P, kl_m, M, iters=60):
    lam_prev = np.inf
    best = None
    a_sel = None
    for _ in range(iters):
        lam, a = gsm.bottom(gsm.Tmat(E, N, b, P, kl_m))
        if best is None or lam < best[0]:
            best = (lam, a, E.copy())
            sel[id(best[2])] = a_sel
        if lam > lam_prev * (1 - 1e-10):
            break
        lam_prev = lam
        en = gsm.energies(a, xi, b, N)
        idx = np.argsort(en, axis=None)[:M]
        E = np.zeros_like(E)
        E.flat[idx] = True
        a_sel = a
    return best


state = {"e": 1}


def describe_sel(E, a, xi):
    state["e"] += 1
    if state["e"] < 9:
        return
    a_s = sel.get(id(E))
    R = E.shape[1]
    rows = {}
    for w in range(E.shape[0]):
        rows.setdefault(tuple(np.nonzero(E[w])[0]), []).append(w)
    out = []
    for key, wl in sorted(rows.items(), key=lambda t: -len(t[0])):
        if key:
            out.append(f"{len(wl)} patterns: {len(key)} cells in {len(runs(list(key), R))} runs")
    if a_s is None:
        print(f"e={state['e']}: set is the start set (no selecting f); " + "; ".join(out))
    else:
        an = np.abs(a_s) / np.linalg.norm(a_s)
        print(f"e={state['e']}: selecting f: max |a_j| for j >= 7 = {an[7:].max():.1e}, for j <= 6: "
              f"{' '.join('%.3f' % v for v in an[:7])}; " + "; ".join(out))


ws.alt = alt_rec
ws.describe = describe_sel
ws.EMAX = 10
ws.main()
