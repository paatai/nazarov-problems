# Curated by Paata Ivanisvili
"""Evidence only: Lebesgue constants of tau-Leja sequences of the closed unit disc with interior points.

Candidates: polar grid (angles x depths, depths 0 and 2^-l). At step m a candidate z is admissible if
|w_m(z)| >= tau * max over the grid of |w_m| (the maximum is on the circle). Rules for choosing:
  random   - a random admissible candidate
  deepest  - the admissible candidate with the largest depth (ties: random)
  cluster  - the admissible candidate closest to the point 1 (attack on nodes near 1)
Printed: n, Lambda_n on a fine grid of the circle, and log(Lambda_n)/log(n).
"""
import numpy as np

rng = np.random.default_rng(7)
NA, depths = 1536, np.concatenate([[0.0], 2.0**-np.arange(1, 10.0), [1.0]])
ang = 2*np.pi*np.arange(NA)/NA
cand = np.concatenate([(1-s)*np.exp(1j*ang) for s in depths])
dep = np.concatenate([np.full(NA, s) for s in depths])
fine = np.exp(2j*np.pi*np.arange(4096)/4096)


def run(tau, rule, x0, n):
    pts = [x0]
    lw = np.log(np.abs(cand - x0) + 1e-300)
    for m in range(1, n):
        adm = np.where(lw >= np.log(tau) + lw.max())[0]
        if rule == "random":
            i = rng.choice(adm)
        elif rule == "deepest":
            dm = dep[adm]
            i = rng.choice(adm[dm == dm.max()])
        else:
            i = adm[np.argmin(np.abs(cand[adm] - 1.0))]
        pts.append(cand[i])
        lw += np.log(np.abs(cand - cand[i]) + 1e-300)
    return np.array(pts)


def lebesgue(p):
    n = len(p)
    D = np.log(np.abs(p[:, None] - p[None, :]) + np.eye(n))
    ld = D.sum(axis=1)                      # log |w_n'(x_k)|
    E = np.log(np.abs(fine[:, None] - p[None, :]) + 1e-300)
    lw = E.sum(axis=1)
    return np.exp(lw[:, None] - E - ld[None, :]).sum(axis=1).max()


for tau in (0.5, 0.2, 0.05):
    for rule in ("random", "deepest", "cluster"):
        p = run(tau, rule, 0.3 + 0.2j, 256)
        out = []
        for n in (32, 64, 128, 256):
            L = lebesgue(p[:n])
            out.append("%d: %.3g (%.2f)" % (n, L, np.log(L)/np.log(n)))
        print("tau=%.2f %-8s" % (tau, rule), "  ".join(out), flush=True)
