"""Experiment 6: the cluster constants of exp5 for single spectra, for comparison (m = 1/4, arc J = [0, 1/4)).

kappa_cl(class, W) = min of lambda_min(T_J) on L^2_S found by local search over S in [0, W) in the class, where the class
is "R(S) <= R0" (one spectrum) or "Sidon u (R <= 2)" (Question 9.1, exp5).  Values are upper bounds for the best
constants of the corresponding uniform inequalities (Nazarov's constant for one spectrum; c_91 for the test case).
Usage: python3 exp6.py R0 W1,W2,... seed
"""
import sys, time, math
import numpy as np
from exp5 import lam_arc, arb_certificate, R_list


def local_search_R(W, m, R0, rng, iters=3000):
    best_S = [0, 1] if R0 >= 1 else [0]
    cur = list(best_S)
    cur_val = lam_arc(cur, m)
    best_val = cur_val
    for it in range(iters):
        T = 0.5 * (1 - it / iters) + 1e-3
        cand = set(cur)
        mv = rng.integers(3)
        if mv == 0 or len(cand) < 3:
            cand.add(int(rng.integers(W)))
        elif mv == 1:
            cand.discard(int(rng.choice(sorted(cand))))
        else:
            cand.discard(int(rng.choice(sorted(cand))))
            cand.add(int(rng.integers(W)))
        cand = sorted(cand)
        if len(cand) < 2 or cand == cur or R_list(cand) > R0:
            continue
        val = lam_arc(cand, m)
        if val < cur_val or rng.random() < math.exp(-(math.log(val) - math.log(cur_val)) / T):
            cur, cur_val = cand, val
            if val < best_val:
                best_S, best_val = list(cand), val
    return best_S, best_val


def main():
    R0 = int(sys.argv[1])
    Ws = [int(x) for x in sys.argv[2].split(",")]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    rng = np.random.default_rng(seed)
    m = 0.25
    for W in Ws:
        t0 = time.time()
        S, val = local_search_R(W, m, R0, rng)
        q = arb_certificate(S, m)
        print("R(S) <= %d, W = %d: lambda_min = %.6e, #S = %d, R(S) = %d, S = %s, certified upper bound %s (%.1fs)" % (
            R0, W, val, len(S), R_list(S), S, q.str(8, radius=True), time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
