"""Numerical evidence (not a proof) for the test case of Section 9.

A = Erdos-Turan Sidon set {2px + (x^2 mod p) : 0 <= x < p}, B = {a + i(a) : a in A} with
1 <= i(a) <= 2p, B disjoint from A and R(B) <= 2.  For a set E that is a union of grid cells
[j/G, (j+1)/G), the matrix (chi_E^(x - y))_{x,y in S} is computed from exact Fourier
coefficients, so its smallest eigenvalue is the exact minimum of int_E |f|^2 / ||f||^2 over
f with spectrum in S, and its reciprocal is a lower bound for sup_{mu(E)=m} C(E, S).
Small eigenvalues are searched for by alternating minimization: f = bottom eigenvector,
E = the m*G cells where |f| (at the cell midpoints) is smallest.

Usage: python3 smallest_case.py > smallest_case.txt   (numpy only, fixed seed)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from collections import Counter
import numpy as np

G = 1 << 15


def erdos_turan(p):
    return np.array(sorted(2 * p * x + (x * x) % p for x in range(p)), dtype=np.int64)


def R_of(S):
    S = np.unique(np.asarray(S, dtype=np.int64))
    d = (S[:, None] - S[None, :]).ravel()
    d = d[d != 0]
    return max(Counter(d.tolist()).values()) if len(d) else 0


def K_anchor(A, B):
    """Unanchored cross multiplicity of the anchoring a + i(a) -> a (B[j] is anchored at A[j])."""
    cnt = Counter()
    for j, b in enumerate(B):
        for l, a in enumerate(A):
            if l != j:
                cnt[int(a - b)] += 1
    return max(cnt.values()) if cnt else 0


R_GRID = np.fft.fftfreq(G, d=1.0 / G).round().astype(np.int64)
with np.errstate(divide="ignore", invalid="ignore"):
    CELL = np.where(R_GRID == 0, 1.0 / G,
                    (1 - np.exp(-2j * np.pi * R_GRID / G)) / (2j * np.pi * R_GRID))


def gram(S, mask):
    """Exact matrix (chi_E^(x - y))_{x, y in S} for E = union of the cells j with mask[j]."""
    F = np.fft.fft(mask.astype(float)) * CELL  # chi_E^(r) for r in [-G/2, G/2)
    D = (S[:, None] - S[None, :]) % G
    return F[D]


def values_at_midpoints(S, coef):
    a = np.zeros(G, dtype=complex)
    a[S % G] = coef * np.exp(1j * np.pi * S / G)
    return np.abs(np.fft.ifft(a) * G)


def descend(S, mask, k, iters):
    best = np.inf
    for _ in range(iters):
        w, V = np.linalg.eigh(gram(S, mask))
        if w[0] >= best * (1 - 1e-9):
            break
        best, vec = w[0], V[:, 0]
        mask = np.zeros(G, bool)
        mask[np.argpartition(values_at_midpoints(S, vec), k)[:k]] = True
    return best, mask


def adversarial(S, m, rng, starts=6, iters=40, warm=None):
    S = np.asarray(S, dtype=np.int64)
    k = int(round(m * G))
    best, best_mask = np.inf, None
    inits = [] if warm is None else [warm]
    for s in range(starts):
        mask = np.zeros(G, bool)
        if s == 0:
            mask[:k] = True
        elif s == 1:
            mask[rng.permutation(G)[:k]] = True
        else:
            c = rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))
            mask[np.argpartition(values_at_midpoints(S, c), k)[:k]] = True
        inits.append(mask)
    for mask in inits:
        val, mk = descend(S, mask, k, iters)
        if val < best:
            best, best_mask = val, mk
    return best, best_mask


def random_displacements(A, q, rng, Rmax=2):
    Aset = set(A.tolist())
    while True:
        B = []
        ok = True
        for a in A:
            for _ in range(200):
                b = int(a + rng.integers(1, q + 1))
                if b in Aset or b in B:
                    continue
                if R_of(B + [b]) <= Rmax:
                    B.append(b)
                    break
            else:
                ok = False
                break
        if ok:
            return np.array(B, dtype=np.int64)


def local_search(A, B, m, rng, q, moves, Rmax=2):
    Aset = set(A.tolist())
    S = np.concatenate([A, B])
    cur, mask = adversarial(S, m, rng)
    for _ in range(moves):
        j = int(rng.integers(len(A)))
        Bn = B.copy()
        Bn[j] = A[j] + rng.integers(1, q + 1)
        if Bn[j] in Aset or len(set(Bn.tolist())) < len(Bn) or R_of(Bn) > Rmax:
            continue
        val, mk = adversarial(np.concatenate([A, Bn]), m, rng, starts=0, iters=10, warm=mask)
        if val < cur:
            B, cur, mask = Bn, val, mk
    final, _ = adversarial(np.concatenate([A, B]), m, rng, warm=mask)
    return min(cur, final), B


def next_prime(n):
    while any(n % d == 0 for d in range(2, int(n ** 0.5) + 1)):
        n += 1
    return n


if __name__ == "__main__":
    rng = np.random.default_rng(2026)
    primes = [7, 11, 13, 17, 19, 23, 29, 31]
    print(f"grid G = {G}; E ranges over unions of grid cells of measure m; values = smallest"
          " eigenvalue found (upper bound for inf_E lambda_min)")
    for m in (0.25, 0.5):
        print(f"\nm = {m}")
        print("p | dim | single Sidon | A u (A+1) | A u B random | A u B searched |"
              " R(B) | R(AuB) | #i(A) | K_phi  (last four for the searched B)")
        for p in primes:
            A = erdos_turan(p)
            single = erdos_turan(next_prime(2 * p))[: 2 * p]
            lam_single, _ = adversarial(single, m, rng)
            lam_shift, _ = adversarial(np.concatenate([A, A + 1]), m, rng)
            q = 2 * p
            B0 = random_displacements(A, q, rng)
            lam_rand, _ = adversarial(np.concatenate([A, B0]), m, rng)
            lam_srch, B = local_search(A, B0, m, rng, q, moves=150)
            assert len(set(B.tolist()) & set(A.tolist())) == 0 and R_of(B) <= 2
            print(f"{p} | {2 * p} | {lam_single:.2e} | {lam_shift:.2e} | {lam_rand:.2e} |"
                  f" {lam_srch:.2e} | {R_of(B)} | {R_of(np.concatenate([A, B]))} |"
                  f" {len(set((B - A).tolist()))} | {K_anchor(A, B)}", flush=True)
