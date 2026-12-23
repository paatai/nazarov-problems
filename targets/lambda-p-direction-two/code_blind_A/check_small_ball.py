# Curated by Paata Ivanisvili
# Numerical tests (evidence only) for blind_reconstruction_A.md: Lemma 1, Lemma 2, Lemma 3, P2, Section 3.1.
# Run: OMP_NUM_THREADS=2 nice -n 10 python3 check_small_ball.py
import itertools
import math

import numpy as np

rng = np.random.default_rng(127)
B = math.sqrt(2) * math.gamma(0.5) / math.gamma(0.75) ** 2


def lemma1_ratio(zeros, D, M=1 << 14):
    # int |q|^{-1/(2D)} * ||q||_2^{1/(2D)}; midpoint grid shifted so that it avoids the singularities used below
    th = 2 * np.pi * (np.arange(M) + 0.5) / M
    z = np.exp(1j * th)
    q = np.ones(M, complex)
    for a in zeros:
        q *= z - a
    return np.mean(np.abs(q) ** (-1 / (2 * D))) * np.mean(np.abs(q) ** 2) ** (1 / (4 * D))


def test_lemma1():
    worst = 0
    for D in (1, 2, 3, 5, 8, 15):
        r_same = lemma1_ratio([1.0] * D, D)
        w = r_same
        for _ in range(400):
            d = rng.integers(0, D + 1)
            mod = np.exp(rng.normal(0, 0.3, d) * rng.integers(0, 2))
            ph = np.exp(1j * rng.normal(0, rng.choice([0.01, 0.3, 3.0]), d))
            w = max(w, lemma1_ratio(mod * ph, D))
        print(f"Lemma 1: D={D:2d}  ratio for (z-1)^D {r_same:.4f}  largest ratio found {w:.4f}  B={B:.4f}")
        worst = max(worst, w)
    assert worst <= B


def field_code(p, k):
    # {(x, x^2)} in F_{p^k}^2 written in base-p coordinates; k = 1, 2 (p = 3 mod 4: F_{p^2} = F_p[i])
    pts = []
    if k == 1:
        for x in range(p):
            pts.append((x, x * x % p))
    elif k == 2:
        assert p % 4 == 3
        for a in range(p):
            for b in range(p):
                pts.append((a, b, (a * a - b * b) % p, 2 * a * b % p))
    return np.array(pts)


def is_sidon(F):
    seen = {}
    for i in range(len(F)):
        for j in range(i, len(F)):
            key = tuple(F[i] + F[j])
            if key in seen:
                return False
            seen[key] = (i, j)
    return True


def min_dist(F):
    return min(int(np.sum(F[i] != F[j])) for i in range(len(F)) for j in range(i))


def product_code(F, L):
    # random subset of F^L with large distance (greedy)
    r = F.shape[1] * L
    out = []
    for _ in range(4000):
        cand = np.concatenate([F[rng.integers(len(F))] for _ in range(L)])
        if all(np.sum(cand != c) >= 0.5 * r for c in out):
            out.append(cand)
        if len(out) >= 60:
            break
    return np.array(out)


def lemma3_exact(F, c, sigma):
    r = F.shape[1]
    freq = {}
    for i in range(len(F)):
        for j in range(len(F)):
            key = tuple(F[i] - F[j])
            freq[key] = freq.get(key, 0) + c[i] * np.conj(c[j])
    lhs = sum(abs(v) ** 2 * (1 - sigma) ** sum(1 for a in k if a) for k, v in freq.items() if any(k))
    l4 = sum(abs(v) ** 2 for v in freq.values())
    return lhs, l4


def small_ball(F, c, eps, N=400000, chunk=50000):
    cnt = np.zeros(len(eps))
    neg = 0.0
    D = F.max()
    for _ in range(N // chunk):
        th = 2 * np.pi * rng.random((chunk, F.shape[1]))
        v = np.abs(np.exp(1j * th @ F.T) @ c)
        for i, e in enumerate(eps):
            cnt[i] += np.count_nonzero(v <= e)
        neg += np.sum(v ** (-1 / (2 * D)))
    return cnt / N, neg / N


def flat_zero_coeffs(F):
    # unit vector c such that f = sum c_m z^m has a zero of the largest possible order at z = (1, ..., 1)
    N, r = F.shape
    rows = []
    deg = 0
    best = None
    while True:
        new = []
        for idx in itertools.combinations_with_replacement(range(r), deg):
            new.append(np.prod(F[:, idx], axis=1).astype(float) if deg else np.ones(N))
        rows += [v / (np.linalg.norm(v) or 1) for v in new]
        A = np.array(rows)
        _, s, vh = np.linalg.svd(A)
        rank = int(np.sum(s > 1e-9))
        if rank >= N:
            return best, deg
        best = vh[-1]
        deg += 1


def test_p2():
    eps = np.array([0.5, 0.2, 0.1, 0.05, 0.02, 0.01, 0.003, 0.001])
    F2 = field_code(3, 2)
    fam = [("(x,x^2), F_9", F2), ("(x,x^2), F_49", field_code(7, 2))]
    for L in (2, 3, 4, 6):
        fam.append((f"greedy subset of F_9-code^{L}", product_code(F2, L)))
    for name, F in fam:
        n = F.max() + 1
        r = F.shape[1]
        d = min_dist(F)
        kappa = d / r
        g = kappa / (4 * (n - 1) * math.log(3))
        print(f"\n{name}: n={n} r={r} |F|={len(F)} min dist={d} (kappa={kappa:.2f}) Sidon={is_sidon(F)} gamma={g:.4f}")
        tests = []
        c = rng.normal(size=len(F)) + 1j * rng.normal(size=len(F))
        tests.append(("gaussian c", c))
        tests.append(("c = 1", np.ones(len(F), complex)))
        if len(F) <= 60:
            fz, order = flat_zero_coeffs(F)
            tests.append((f"zero of order {order}", fz.astype(complex)))
        for lab, c in tests:
            c = c / np.linalg.norm(c)
            lhs, l44 = lemma3_exact(F, c, 0.4)
            assert lhs <= (1 - 0.4) ** (kappa * r) * (l44 - 1) + 1e-9
            sb, neg = small_ball(F, c, eps)
            bound = 6 * l44 * eps ** g
            assert np.all(sb <= bound)
            assert neg <= B ** r
            i, j = 2, 5
            slope = math.log(max(sb[i], 1e-9) / max(sb[j], 1e-9)) / math.log(eps[i] / eps[j])
            print(f"  {lab:18s} ||f||_4^4={l44:.3f}  P(|f|<=eps)={np.array2string(sb, precision=5, suppress_small=True)}"
                  f"  empirical exponent {slope:.2f}  E|f|^(-1/2D)={neg:.3f} (B^r={B**r:.1f})")


def test_finite_sets():
    # Section 3.1: norm of the Dirichlet kernel, inequality (3.2)
    for q in (4.2, 5.0, 6.0, 10.0):
        qp = q / (q - 1)
        for n in (3, 11, 101, 1009):
            M = 1 << 18
            th = 2 * np.pi * (np.arange(M) + 0.5) / M
            v = np.abs(np.sin(n * th / 2) / np.sin(th / 2))
            nrm = np.mean(v ** qp) ** (1 / qp)
            assert nrm <= q * n ** (1 / q)
    print("\n(3.2) holds on the tested grid of (q, n)")


if __name__ == "__main__":
    test_lemma1()
    test_p2()
    test_finite_sets()
