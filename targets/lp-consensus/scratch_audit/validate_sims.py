"""Validate specialised simulators against the general-graph simulator (identical random streams)."""
import numpy as np
from sim_audit import general_run, star_run, broom_run, star_csr, broom_csr

mism = 0
tot = 0
# star
for n in [5, 20, 60]:
    ip, ix = star_csr(n)
    f0 = np.zeros(n + 1)
    f0[0] = 1.0
    for p in [1.5, 2.0, 3.0, 7.0]:
        for eps in [0.25, 0.05]:
            for s in range(40):
                a = general_run(ip, ix, f0, p, eps, s, 10**8)
                b = star_run(n, p, eps, s, 10**8)[0]
                tot += 1
                if a != b:
                    mism += 1
                    print("star mismatch", n, p, eps, s, a, b)
print("star: mismatches", mism, "of", tot)

mism = 0
tot = 0
for (n, L, k) in [(10, 3, 3), (30, 5, 7), (50, 8, 11)]:
    ip, ix = broom_csr(n, L)
    f0 = np.zeros(n + L + 1)
    f0[:k] = 1.0
    for p in [2.0, 3.0]:
        for eps in [0.25, 0.1]:
            for s in range(30):
                a = general_run(ip, ix, f0, p, eps, s, 10**8)
                out = broom_run(n, k, L, p, eps, s, 10**8, 1, 0)
                b = int(out[0])
                tot += 1
                if a != b:
                    mism += 1
                    print("broom mismatch", n, L, k, p, eps, s, a, b)
print("broom: mismatches", mism, "of", tot)
