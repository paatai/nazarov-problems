"""B6(b): the paper's open test family {x : (D1 x, D2 x) in box}, with (D1, D2) adapted to A_n.

For each (n, seed, m):
  per_min   min over all D in [1, n-1] of lambda([-m/2, m/2]^(D), A)  (via residue classes, [P, Lemma 2.1])
  bohr_min  min of lambda(E, A) over boxes E = {||D1 x|| <= h1, ||D2 x|| <= h2} with mu(E) = m
            (h1/h2 in {1.25m, 1, 1/(1.25m)}, scale fitted by bisection on the exact measure; boxes whose
            measure cannot reach m are skipped), over candidate pairs:
            pairs of the 6 moduli with the smallest per-values, the 3 most "parallelogram-rich" D2 for each
            of the 4 best D1 (count of a with a, a+D1, a+D2, a+D1+D2 in A), and 3 random pairs.
  clus      largest (D, L)-cluster of A (Lemma B3) for the minimizing pair, L = 1 and L = 2.
Expected from Theorem B4: bohr_min bounded below uniformly in n (no worse than per_min by more
than a bounded factor).

Usage: nice -n 10 timeout 600 python3 bohr2_adaptive.py > bohr2_adaptive.txt
"""
import itertools
import sys
import time

import numpy as np
from scipy.linalg import eigvalsh

from common import arcs_fhat, bohr2, gram, lam_min, random_A

P = 0.6
RUNS = [(1000, 0, 0.5), (1000, 1, 0.5), (1000, 0, 0.25), (2000, 0, 0.5), (2000, 1, 0.5),
        (2000, 0, 0.25), (4000, 0, 0.5), (4000, 1, 0.5), (4000, 0, 0.25), (8000, 0, 0.5), (8000, 0, 0.25)]

def arc_hat(r, m):
    r = np.asarray(r, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(r == 0, m, np.sin(np.pi * r * m) / (np.pi * r))


def per_values(A, n, m):
    out = np.full(n, m)
    for D in range(1, n):
        res = A % D
        order = np.argsort(res, kind="stable")
        rs, As = res[order], A[order]
        cuts = np.flatnonzero(np.diff(rs)) + 1
        best = m
        for grp in np.split(As, cuts):
            if grp.size < 2:
                continue
            q = grp // D
            T = arc_hat(q[None, :] - q[:, None], m)
            best = min(best, eigvalsh(T, subset_by_index=[0, 0])[0])
        out[D] = best
    return out


def fit_box(D1, D2, m, aspect):
    lo_t, hi_t = 0.0, 0.5 / max(np.sqrt(aspect), 1 / np.sqrt(aspect))
    for _ in range(40):
        t = 0.5 * (lo_t + hi_t)
        h1, h2 = t * np.sqrt(aspect), t / np.sqrt(aspect)
        lo, hi = bohr2(D1, D2, h1, h2)
        if np.sum(hi - lo) < m:
            lo_t = t
        else:
            hi_t = t
    h1, h2 = hi_t * np.sqrt(aspect), hi_t / np.sqrt(aspect)
    lo, hi = bohr2(D1, D2, h1, h2)
    return lo, hi, h1, h2


def max_cluster(A, D1, D2, L):
    diffs = {i * D1 + j * D2 for i in range(-L, L + 1) for j in range(-L, L + 1)} - {0}
    Aset = set(int(a) for a in A)
    seen, best = set(), 1
    for a in Aset:
        if a in seen:
            continue
        stack, comp = [a], 0
        seen.add(a)
        while stack:
            x = stack.pop()
            comp += 1
            for d in diffs:
                y = x + d
                if y in Aset and y not in seen:
                    seen.add(y)
                    stack.append(y)
        best = max(best, comp)
    return best


def main():
    t0 = time.time()
    print("n     N    seed m    | lam(arc)   per_min    D*    bohr_min   (D1,D2,h1,h2,mu)                 ratio  clus(L=1,2)")
    for n, seed, m in RUNS:
        rng = np.random.default_rng(31 + 1000 * seed + n)
        A, N = random_A(n, P, rng)
        lam_arc = lam_min(gram(A, arcs_fhat([0.0], [m], n)))
        pv = per_values(A, n, m)
        Dstar = int(np.argmin(pv[1:]) + 1)
        top = [int(d) for d in np.argsort(pv[1:])[:6] + 1]
        cands = set(tuple(sorted(c)) for c in itertools.combinations(top, 2))
        ind = np.zeros(2 * n + 2, bool)
        ind[A] = True
        for D1 in top[:4]:
            B1 = (ind[: n + 1] & ind[D1: D1 + n + 1]).astype(float)
            F = np.fft.rfft(B1, 4 * n)
            corr = np.fft.irfft(F * np.conj(F), 4 * n)[:n].round()
            corr[0] = -1
            corr[D1] = -1
            for D2 in np.argsort(-corr)[:3]:
                if D2 > 0:
                    cands.add(tuple(sorted((D1, int(D2)))))
        for _ in range(3):
            cands.add(tuple(sorted(int(x) for x in rng.integers(1, n, size=2))))
        results, skipped = [], 0
        for D1, D2 in sorted(cands):
            if D1 == D2:
                continue
            for asp in (1.25 * m, 1.0, 1 / (1.25 * m)):
                lo, hi, h1, h2 = fit_box(D1, D2, m, asp)
                if abs(np.sum(hi - lo) - m) > 1e-3 * m:
                    skipped += 1
                    continue
                fh = arcs_fhat(lo, hi, n)
                results.append((lam_min(gram(A, fh)), D1, D2, h1, h2, fh[0].real))
        results.sort()
        lb, D1, D2, h1, h2, mu = results[0]
        cl = (max_cluster(A, D1, D2, 1), max_cluster(A, D1, D2, 2))
        print(f"{n:<5} {N:<4} {seed:<4} {m:<4} | {lam_arc:<10.3e} {pv[Dstar]:<10.3e} {Dstar:<5} {lb:<10.3e} "
              f"({D1},{D2},{h1:.3f},{h2:.3f},{mu:.3f}){'':<6} {lb / pv[Dstar]:<6.3f} {cl}", flush=True)
        print("   next best: " + "; ".join(f"{v:.3e}@({a},{b})" for v, a, b, *_ in results[1:6]), flush=True)
        print(f"   #pairs {len(cands)}  #boxes {len(results)}  #skipped(measure m unreachable) {skipped}  "
              f"time {time.time() - t0:.0f}s", flush=True)
    print(f"# total time {time.time() - t0:.1f}s", file=sys.stderr)


if __name__ == "__main__":
    main()
