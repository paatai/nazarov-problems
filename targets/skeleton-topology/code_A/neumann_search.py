"""Random + greedy search over polynomial conformal maps for the minimum of U_tt at the boundary maximum, among domains
whose boundary function b is unimodal (exactly one critical point on dD minus a0).  Loop saddle iff U_tt < -2."""
import numpy as np, sys, warnings
warnings.filterwarnings("ignore")
from neumann import saddle_test, univalent


def score(c):
    if not univalent(c):
        return None
    Utt, ncrit, S, j = saddle_test(c)
    if abs(S['compat']) > 1e-8:
        return None
    return Utt, ncrit


def unimodal(ncrit):
    return ncrit == 1


if __name__ == "__main__":
    seed = int(sys.argv[1]); ntr = int(sys.argv[2]); deg = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    rng = np.random.default_rng(seed)
    best = (np.inf, None); best_any = (np.inf, None)
    for it in range(ntr):
        amp = rng.uniform(0.05, 0.6)
        c = [(rng.normal() + 1j * rng.normal()) * amp / k ** 1.5 for k in range(2, deg + 1)]
        r = score(c)
        if r is None:
            continue
        Utt, nc = r
        if Utt < best_any[0]:
            best_any = (Utt, c, nc)
        if unimodal(nc) and Utt < best[0]:
            best = (Utt, c)
    print("seed", seed, "best unimodal U_tt = %.4f" % best[0], "coeffs", np.round(best[1], 4) if best[1] is not None else None)
    print("best any (nc=%s) U_tt = %.4f" % (best_any[2] if best_any[1] is not None else None, best_any[0]))
    # greedy local refinement of best unimodal
    if best[1] is not None:
        c = np.array(best[1]); cur = best[0]
        for step in range(400):
            trial = c + 0.03 * (rng.normal(size=c.size) + 1j * rng.normal(size=c.size)) / np.arange(2, c.size + 2)
            r = score(list(trial))
            if r is not None and unimodal(r[1]) and r[0] < cur:
                c, cur = trial, r[0]
        print("after greedy: U_tt = %.4f coeffs %s" % (cur, np.round(c, 4)))
