"""Constructor C: the endpoint (Mellin) mechanism.

lam_j = s*j + kappa*ln(j + j0), j0 = max(1, 10|kappa|) (j = 1..N), so every gap is within 10% of s.
For s = 1 and kappa > 0 the set is 1-separated (twist increasing);
kappa < 0 gives gaps 1 - |kappa|/(j+j0) < 1 (NOT admissible; run only as a check of the mechanism).
For s = 2 both signs are admissible.
Coefficients optimised for fixed Lambda (multi-start L-BFGS, extra Mellin starts a_j = j^{i gamma}).
Also: Littlewood-type test a_j = j^{i gamma} (no optimisation), int_I |f| / H_N.
"""
import numpy as np, sys, time, json
sys.path.insert(0, '.')
from ccore import *


def mellin_starts(lam, gammas):
    """a = lam^{i gamma} * e(-lam/2): b_lam = a_lam e(lam/2) is smooth, so the mass sits at the endpoints t = +-1/2."""
    N = len(lam)
    h = hardy_profile(N)
    out = []
    for g in gammas:
        ph = np.exp(1j * g * np.log(lam)) * np.exp(-1j * np.pi * lam)
        out.append(("emel%+.1f" % g, h * ph))
        out.append(("emelflat%+.1f" % g, ph.astype(complex)))
    return out


def run(Ns, kappas, svals, rng):
    res = {}
    for N in Ns:
        rz = best_fixed(np.arange(N, dtype=float), rng, nrand=1 if N < 1024 else 0)[0]
        j = np.arange(1, N + 1, dtype=float)
        for s in svals:
            for kap in kappas:
                j0 = max(1.0, 10 * abs(kap))
                lam = s * j + kap * np.log(j + j0)
                sep = float(np.min(np.diff(lam)))
                gam = [-6, -3, -1, 1, 3, 6] if N < 1024 else [-3, 3]
                r, a, nm = best_fixed(lam, rng, nrand=1 if N < 1024 else 0, extra=mellin_starts(lam, gam))
                # endpoint Mellin-Littlewood family, no optimisation: a = lam^{i gamma} e(-lam/2), |a_j| = 1
                gg = np.linspace(-8, 8, 33)
                lw = []
                for g in gg:
                    aa = np.exp(1j * g * np.log(lam)) * np.exp(-1j * np.pi * lam)
                    lw.append(l1_comp(lam, aa) / W(aa))
                lw = np.array(lw)
                gbest = gg[np.argmin(lw)]
                print("N=%4d s=%d kappa=%+.2f minGap=%.3f  rho_opt=%.5f ratio_int=%.4f (start %s)  "
                      "endpoint-Mellin |a|=1: min_gamma rho=%.4f at gamma=%+.1f (gamma=0: %.4f)" %
                      (N, s, kap, sep, r, r / rz, nm, lw.min(), gbest, lw[16]), flush=True)
                res["N%d_s%d_k%+.2f" % (N, s, kap)] = dict(N=N, s=s, kappa=kap, min_gap=sep, rho=r, int=rz,
                                                           mellin_lw_min=float(lw.min()), gamma_best=float(gbest))
    return res


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    t0 = time.time()
    out = {}
    out.update(run([64, 256], [-1.0, -0.5, 0.0, 0.5, 1.0], [1], rng))
    out.update(run([64, 256], [-1.0, 0.0, 1.0], [2], rng))
    out.update(run([1024], [-0.5, 0.5], [1], rng))
    json.dump(out, open("out_mellin.json", "w"))
    print("total %.0fs" % (time.time() - t0))
