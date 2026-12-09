"""Constructor D: how large can the twisted bad subspace be on a window of N consecutive frequencies (X = Omega, p = 1)?
Adversarial twist search of twist_search2.worst_twist_dimension with all targets d = 1..N-1.
Lemma D3 bounds the dimension by c0^{-1}(log 6 + 2 log N + 4.2); Proposition D5 gives d-1 for lacunary windows of length M^d.
Run with: OMP_NUM_THREADS=2 nice -n 10 python3 twist_dim.py > twist_dim_out.txt
"""
import sys
import numpy as np
from twist_search2 import worst_twist_dimension

print("N | best #eig(M)<1/2 for targets d=1..N-1 | max | log N")
for N in [3, 4, 5, 6, 7, 8, 9, 10]:
    res = [worst_twist_dimension(N, d, iters=25, R=max(256, 8 * N * N), trials=3) for d in range(1, N)]
    print(f"{N:2d} | {res} | {max(res)} | {np.log(N):.2f}")
    sys.stdout.flush()
