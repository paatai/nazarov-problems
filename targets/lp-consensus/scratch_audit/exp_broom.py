"""Theorem B (broom, p1=2, p2=3, eps=1/4) experiments at scaled-down n.

For each n (L = ceil(sqrt n), k = ceil(0.22 n), hub/handle start at 0):
  p=2: run to consensus; record tau_2 (checkpoint upper estimate, granularity N/200), T_1, osc(f_{T_1}),
       max hub value; compare E tau_2/N with ln n + 3, and test 'tau_2 <= T_1' (osc(f_{T_1}) <= 1/4).
  p=3: run to T = floor(0.05 N sqrt n); tau_3 > T iff osc(f_T) > 1/4 (maximum principle).
       Estimate P(tau_3 > T), T*P/(N sqrt n) (claimed E tau_3 >= 0.0038 N sqrt n), and the same
       on the proof's event A = {s_1 <= 0.1 N, k' >= 0.85 k}.
"""
import sys
import math
import numpy as np
from multiprocessing import Pool
from sim_audit import broom_run


def job(args):
    n, k, L, p, eps, seed, T_end, chk = args
    return broom_run(n, k, L, p, eps, seed, T_end, chk, 0)


if __name__ == "__main__":
    spec = sys.argv[1] if len(sys.argv) > 1 else "1000:1000,4000:1000"
    for item in spec.split(","):
        n, runs = (int(x) for x in item.split(":"))
        L = math.ceil(math.sqrt(n))
        k = math.ceil(0.22 * n)
        N = n + L + 1
        lnn = math.log(n)
        with Pool(8) as pool:
            r2 = np.array(pool.map(job, [(n, k, L, 2.0, 0.25, 10**7 + s, int(60 * N * (lnn + 3)), max(1, N // 200))
                                         for s in range(runs)], chunksize=1))
        tau2 = r2[:, 0]
        assert (tau2 >= 0).all(), "p=2 run did not finish"
        oscT1 = r2[:, 13]
        hubmax2 = r2[:, 9]
        print(f"n={n} L={L} N={N} runs={runs}  p=2: E tau2/N={tau2.mean()/N:.3f}+-{tau2.std()/N/math.sqrt(runs):.3f} "
              f"(ln n+3={lnn+3:.2f}); max tau2/N={tau2.max()/N:.2f}; "
              f"frac runs with T1 reached={np.mean(oscT1>=0):.3f}; max osc(f_T1)={oscT1[oscT1>=0].max() if (oscT1>=0).any() else float('nan'):.4f}; "
              f"max hub value (all runs)={hubmax2.max():.4f}", flush=True)
        T = int(math.floor(0.05 * N * math.sqrt(n)))
        with Pool(8) as pool:
            r3 = np.array(pool.map(job, [(n, k, L, 3.0, 0.25, 2 * 10**7 + s, T, max(1, N // 50))
                                         for s in range(runs)], chunksize=1))
        slow = r3[:, 7] > 0.25          # osc(f_stop) > 1/4; stop = T unless consensus earlier
        stop_at_T = r3[:, 10] == T
        slow = slow & stop_at_T
        s1 = r3[:, 1]
        kp = r3[:, 2]
        A = (s1 > 0) & (s1 <= math.floor(0.1 * N)) & (kp >= 0.85 * k)
        P = slow.mean()
        se = math.sqrt(P * (1 - P) / runs)
        print(f"          p=3: T={T} (=0.05 N sqrt n); P(tau3>T)={P:.3f}+-{se:.3f}  => T*P/(N sqrt n)={T*P/(N*math.sqrt(n)):.4f} (claim E tau3/(N sqrt n)>=0.0038); "
              f"P(A)={A.mean():.3f} (proof uses >=0.0952-40/k); P(tau3>T | A)={slow[A].mean() if A.any() else float('nan'):.3f}; "
              f"on A&slow: min hub over [s1,T]={r3[A&slow,4].min() if (A&slow).any() else float('nan'):.4f}, "
              f"min f_T(hub)={r3[A&slow,5].min() if (A&slow).any() else float('nan'):.4f}, max f_T(z_L)={r3[A&slow,6].max() if (A&slow).any() else float('nan'):.2e}; "
              f"P(slow & not A)={np.mean(slow & ~A):.3f}", flush=True)
        np.save(f"broom_r2_{n}.npy", r2)
        np.save(f"broom_r3_{n}.npy", r3)
