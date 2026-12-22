# Curated by Paata Ivanisvili
# Exploration only: list Pisot numbers theta in (2.1, TMAX) of degree <= DMAX (one root > 1, all others in the open unit disc, constant
# coefficient != 0, so the polynomial is irreducible) and the pairs theta1 < theta2 with 1 < (theta1-2)(theta2-2) < PMAX that look
# multiplicatively independent, together with a rational approximation SB/SA of log theta2/log theta1 with error < TOL in log b.
#   python3 pisot_pairs.py DMAX TMAX PMAX SMAX TOL > pairs.txt      (also writes pisot_list.txt)
import sys, itertools
import numpy as np
DMAX = int(sys.argv[1]); TMAX = float(sys.argv[2]); PMAX = float(sys.argv[3]); SMAX = int(sys.argv[4]); TOL = float(sys.argv[5])
from math import comb, log, ceil, floor
P = {}
for d in range(1, DMAX + 1):
    if d == 1:
        for n in range(3, int(TMAX) + 1): P[(1, -n)] = float(n)
        continue
    B = [comb(d - 1, k) * TMAX + (comb(d - 1, k - 1) if k >= 1 else 0) for k in range(0, d + 1)]
    # coefficient of x^(d-k): e_k(roots), |e_k| <= C(d-1,k-1)*theta + C(d-1,k)
    bound = [int(floor(comb(d - 1, k - 1) * TMAX + comb(d - 1, k))) for k in range(1, d + 1)]
    rngs = [range(-bound[0], 1)] + [range(-bb, bb + 1) for bb in bound[1:]]
    rngs[-1] = [c for c in rngs[-1] if c != 0]
    coeffs = np.array(list(itertools.product(*rngs)), dtype=float)
    for chunk in range(0, len(coeffs), 200000):
        C = coeffs[chunk:chunk + 200000]
        M = np.zeros((len(C), d, d))
        M[:, 0, :] = -C
        for i in range(d - 1): M[:, i + 1, i] = 1
        ev = np.linalg.eigvals(M)
        ab = np.abs(ev)
        k = np.argmax(ab, 1)
        r = ev[np.arange(len(C)), k]
        ab2 = ab.copy(); ab2[np.arange(len(C)), k] = 0
        good = (np.abs(r.imag) < 1e-9) & (r.real > 2.1) & (r.real < TMAX) & (ab2.max(1) < 1 - 1e-9)
        for i in np.nonzero(good)[0]: P[(1,) + tuple(int(c) for c in C[i])] = float(r.real[i])
L = sorted(P.items(), key=lambda t: t[1])
with open("pisot_list.txt", "w") as f:
    for p, t in L: f.write(f"{t:.12f} {list(p)}\n")
th = np.array([t for p, t in L]); pol = [p for p, t in L]
out = []
for i, t1 in enumerate(th):
    if t1 >= 3: break
    j0 = np.searchsorted(th, 2 + 1 / (t1 - 2) + 1e-9); j1 = np.searchsorted(th, 2 + PMAX / (t1 - 2))
    for j in range(max(i + 1, j0), j1):
        t2 = th[j]; r = log(t2) / log(t1)
        dep = any(abs(r * q - round(r * q)) < 1e-9 for q in range(1, 41))
        if dep: continue
        for q in range(1, SMAX + 1):
            p = round(q * r)
            if p >= 1 and p + q <= SMAX and abs(p * log(t1) / q - log(t2)) < TOL:
                out.append(((t1 - 2) * (t2 - 2), t1, t2, q, p, pol[i], pol[j])); break
out.sort()
for o in out: print(f"{o[1]:.12f} {o[2]:.12f} {o[3]} {o[4]}")
with open("pairs_meta.txt", "w") as f:
    for o in out: f.write(f"{o[0]:.6f} {o[1]:.9f} {o[2]:.9f} {o[3]} {o[4]} {list(o[5])} {list(o[6])}\n")
print(f"# {len(L)} Pisot numbers, {len(out)} pairs", file=sys.stderr)
