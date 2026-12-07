"""Numerical evidence (not a proof) for the test case of Section 9.

A = Erdos-Turan Sidon set {2px + (x^2 mod p) : 0 <= x < p}, B = {a + i(a) : a in A} with
1 <= i(a) <= 2p, B disjoint from A and R(B) <= 2.  For a set E = {x : dx mod 1 in F}, where d >= 1
and F is a union of grid cells [j/G, (j+1)/G), the matrix (chi_E^(x - y))_{x,y in S} is computed
from exact Fourier coefficients (chi_E^(r) = chi_F^(r/d) if d | r, and 0 otherwise), so its
smallest eigenvalue is the exact minimum of int_E |f|^2 / ||f||^2 over f with spectrum in S, and
its reciprocal is a lower bound for sup_{mu(E)=m} C(E, S).

Search: alternating minimization, f = bottom eigenvector of T_E, new E = the sublevel set of |f| of
measure m, i.e. the m*G cells where |f| (at the cell midpoints) is smallest (d = 1).  Starting
sets: an arc, a random set, four sublevel sets of random trigonometric polynomials, and grid
versions of the periodized arcs {x : dx mod 1 in [0, m)} for the ten positive differences d of S
for which these arcs have the smallest exact value.  From the same ten periodized arcs the
alternation is also run within the sets E = {x : dx mod 1 in F}: L^2_S splits into the residue
classes mod d, f is taken in one class (the heaviest one), so |f(x)| = |g(dx)|, and the new F is
the set of the m*G cells where |g| (at the cell midpoints) is smallest.  The local searches over
the displacements and over single sets use only the first six starting sets, and each proposal is
evaluated by ten alternations from the current set; their final configurations are then evaluated
again from the final set and from the periodized arcs.

Bounds (Lemma 2.1(a),(c)): if S contains an l-term progression a + d{0, ..., l-1}, then
E = {x : dx mod 1 in F_l}, where F_l is the set found for {0, ..., l-1}, gives at most the value
v_l of F_l for {0, ..., l-1}; for l = 2, v_2 = beta(m) (an arc, Remark 6.2).  Every set below has
at least two elements, so every value is at most beta(m).  The reported value of a set S is the
smaller of the search value and v_l for the longest progression in S.

Usage: python3 smallest_case.py > smallest_case.txt   (numpy only, fixed seeds, one thread)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
from collections import Counter
import math
import numpy as np

G = 1 << 15
N_PERIODIZED = 10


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


def fhat(mask):
    """chi_F^(r) for F = union of the cells j with mask[j], r in [-G/2, G/2) (index r mod G)."""
    return np.fft.fft(mask.astype(float)) * CELL


def gram(S, mask, d=1):
    """Exact matrix (chi_E^(x - y))_{x, y in S} for E = {x : dx mod 1 in F}, F = union of the cells
    j with mask[j]; exact since |x - y| < G/2 for x, y in S."""
    D = S[:, None] - S[None, :]
    return np.where(D % d == 0, fhat(mask)[(D // d) % G], 0)


def values_at_midpoints(S, coef):
    a = np.zeros(G, dtype=complex)
    a[S % G] = coef * np.exp(1j * np.pi * S / G)
    return np.abs(np.fft.ifft(a) * G)


def positive_differences(S):
    D = (S[:, None] - S[None, :]).ravel()
    return np.unique(D[D > 0])


def arc_mask(k):
    mask = np.zeros(G, bool)
    mask[:k] = True  # the arc [0, k/G), exactly
    return mask


def periodized_arcs(S, k):
    """Exact values of the periodized arcs {x : dx mod 1 in [0, k/G)} for all positive differences
    d of S, as a sorted list of (value, d)."""
    S = np.asarray(S, dtype=np.int64)
    D = S[:, None] - S[None, :]
    Ah = fhat(arc_mask(k))
    vals = []
    for d in positive_differences(S).tolist():
        M = np.where(D % d == 0, Ah[(D // d) % G], 0)
        vals.append((float(f"{np.linalg.eigvalsh(M)[0]:.9e}"), d))
    return sorted(vals)


def periodized_mask(d, k):
    """Grid version of {x : dx mod 1 in [0, k/G)}: the k cells j with the smallest value of
    (d(j + 1/2)/G) mod 1, ties broken by j."""
    j = np.arange(G, dtype=np.int64)
    key = (d * (2 * j + 1)) % (2 * G) * G + j
    mask = np.zeros(G, bool)
    mask[np.argpartition(key, k)[:k]] = True
    return mask


def n_arcs(mask):
    """Number of arcs (maximal runs of cells, cyclically) of the set given by mask."""
    if mask.all():
        return 1
    return int(np.count_nonzero(mask & ~np.roll(mask, 1)))


def descend(S, mask, k, iters, d=1):
    best, best_mask = np.inf, mask
    for _ in range(iters):
        w, V = np.linalg.eigh(gram(S, mask, d))
        if w[0] >= best * (1 - 1e-9):
            break
        best, best_mask = w[0], mask
        v = V[:, 0]
        T, coef = S, v
        if d > 1:
            rho = int(np.argmax(np.bincount(S % d, weights=np.abs(v) ** 2, minlength=d)))
            sel = S % d == rho
            T, coef = (S[sel] - rho) // d, v[sel]
        mask = np.zeros(G, bool)
        mask[np.argpartition(values_at_midpoints(T, coef), k)[:k]] = True
    return best, best_mask


def adversarial(S, m, rng, starts=6, iters=40, warm=None, periodized=True):
    """Smallest value found; returns (value, (mask, d), label of the starting set), where the set
    found is E = {x : dx mod 1 in F} and F is given by mask."""
    S = np.asarray(S, dtype=np.int64)
    k = int(round(m * G))
    best, best_set, best_label = np.inf, None, None
    inits = [] if warm is None else [(warm, "warm")]
    for s in range(starts):
        mask = np.zeros(G, bool)
        if s == 0:
            mask[:k] = True
            label = "arc"
        elif s == 1:
            mask[rng.permutation(G)[:k]] = True
            label = "random set"
        else:
            c = rng.normal(size=len(S)) + 1j * rng.normal(size=len(S))
            mask[np.argpartition(values_at_midpoints(S, c), k)[:k]] = True
            label = "sublevel set"
        inits.append(((mask, 1), label))
    if periodized:
        for _, d in periodized_arcs(S, k)[:N_PERIODIZED]:
            inits.append(((periodized_mask(d, k), 1), f"grid periodized arc d = {d}"))
            inits.append(((arc_mask(k), d), f"periodized arc d = {d}"))
    for (mask, d), label in inits:
        val, mk = descend(S, mask, k, iters, d)
        if val < best:
            best, best_set, best_label = val, (mk, d), label
    return best, best_set, best_label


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
    """Local search over the displacements i(a), keeping B disjoint from A and R(B) <= Rmax
    (without the periodized arcs; the final configuration is evaluated by refine)."""
    Aset = set(A.tolist())
    cur, eset, label = adversarial(np.concatenate([A, B]), m, rng, periodized=False)
    for _ in range(moves):
        j = int(rng.integers(len(A)))
        Bn = B.copy()
        Bn[j] = A[j] + rng.integers(1, q + 1)
        if Bn[j] in Aset or len(set(Bn.tolist())) < len(Bn) or R_of(Bn) > Rmax:
            continue
        val, es, _ = adversarial(np.concatenate([A, Bn]), m, rng, starts=0, iters=10, warm=eset,
                                 periodized=False)
        if val < cur:
            B, cur, eset, label = Bn, val, es, "local search"
    final, es, lab = adversarial(np.concatenate([A, B]), m, rng, warm=eset, periodized=False)
    if final < cur:
        cur, eset, label = final, es, (label if lab == "warm" else lab)
    return cur, B, eset, label


def local_search_single(S, m, rng, moves, Rmax):
    """Local search over a single set S (same size, same range), keeping R(S) <= Rmax
    (without the periodized arcs; the final configuration is evaluated by refine)."""
    lo, hi = int(S.min()), int(S.max())
    cur, eset, label = adversarial(S, m, rng, periodized=False)
    for _ in range(moves):
        Sn = S.copy()
        Sn[int(rng.integers(len(S)))] = rng.integers(lo, hi + 1)
        if len(set(Sn.tolist())) < len(Sn) or R_of(Sn) > Rmax:
            continue
        val, es, _ = adversarial(Sn, m, rng, starts=0, iters=10, warm=eset, periodized=False)
        if val < cur:
            S, cur, eset, label = Sn, val, es, "local search"
    final, es, lab = adversarial(S, m, rng, warm=eset, periodized=False)
    if final < cur:
        cur, eset, label = final, es, (label if lab == "warm" else lab)
    return cur, S, eset, label


def refine(S, m, cur, eset, label):
    """Evaluate the final configuration of a local search from its final set and from the
    periodized arcs (no random numbers are used)."""
    val, es, lab = adversarial(S, m, None, starts=0, warm=eset)
    if val < cur:
        return val, es, (label if lab == "warm" else lab)
    return cur, eset, label


def profile(S, eset):
    """For the bottom eigenvector of T_E: its participation number, the number t of frequencies
    carrying 99% of its mass, and the smallest eigenvalue of T_E (same E) restricted to these t
    frequencies, together with R of this t-element set."""
    mask, d = eset
    w, V = np.linalg.eigh(gram(S, mask, d))
    prob = np.abs(V[:, 0]) ** 2
    order = np.argsort(prob)[::-1]
    t = int(np.searchsorted(np.cumsum(prob[order]), 0.99)) + 1
    top = np.sort(S[order[:t]])
    lam_top = np.linalg.eigvalsh(gram(top, mask, d))[0]
    return w[0], 1.0 / float(np.sum(prob ** 2)), t, lam_top, R_of(top)


def longest_progression(S):
    """Largest l such that S contains a + d{0, ..., l-1} with d >= 1, with the first such (a, d)."""
    Ss = sorted(set(np.asarray(S).tolist()))
    Sset = set(Ss)
    best = (1, None, None)
    for i, a in enumerate(Ss):
        for b in Ss[i + 1:]:
            d = b - a
            if a - d in Sset:
                continue
            l = 2
            while a + l * d in Sset:
                l += 1
            if l > best[0]:
                best = (l, a, d)
    return best


def next_prime(n):
    while any(n % d == 0 for d in range(2, int(n ** 0.5) + 1)):
        n += 1
    return n


def beta(m):
    return m - math.sin(math.pi * m) / math.pi


def sci(v):
    """LaTeX \\sci{x.y}{z} for v = x.y * 10^(-z), rounded from the double v."""
    mant, ex = f"{v:.1e}".split("e")
    return f"$\\sci{{{mant}}}{{{-int(ex)}}}$"


if __name__ == "__main__":
    LMAX = 8
    print(f"grid G = {G}; every value is the smallest eigenvalue of T_E for an explicit set"
          " E = {x : dx mod 1 in F} of measure m, F a union of grid cells (smallest found)")

    print("\ncalibration: single arithmetic progressions {0, ..., l-1}, for which R = l - 1"
          " (smallest value v_l found; 10 starting sets and the periodized arcs, at most 60 steps"
          " each)")
    rng2 = np.random.default_rng(1)
    calib = {}
    for m in (0.25, 0.5):
        calib[m] = {}
        for l in range(2, LMAX + 1):
            v, (mask, d), lab = adversarial(np.arange(l), m, rng2, starts=10, iters=60)
            calib[m][l] = v
            print(f"m = {m}, l = {l}: v_l = {v:.4e} [{lab}; d = {d}, F has {n_arcs(mask)} arcs]",
                  flush=True)
        print(f"m = {m}: beta(m) = {beta(m):.6e}")

    rng = np.random.default_rng(2026)
    primes = [7, 11, 13, 17, 19, 23, 29, 31]
    reported = {}
    for m in (0.25, 0.5):
        print(f"\nm = {m}; for each set: search value [starting set of the best run; d and the"
              " number of arcs of F for the set found]; longest progression (l; a, d) and v_l;"
              " best periodized arc (exact); reported = min(search, v_l)")
        k = int(round(m * G))

        def report(name, S, val, eset, label, extra=""):
            l, a, d = longest_progression(S)
            bound = calib[m][min(l, LMAX)]
            pv, pd = periodized_arcs(S, k)[0]
            rep = min(val, bound)
            assert rep <= beta(m) * (1 + 1e-9)
            print(f"  {name}: search {val:.4e} [{label}; d = {eset[1]}, {n_arcs(eset[0])} arcs];"
                  f" progression ({l}; {a}, {d}), v_l = {bound:.4e}; periodized arc {pv:.4e}"
                  f" (d = {pd}); reported {rep:.4e}"
                  + (f" (v_l smaller by the factor {bound / val:.9f})" if bound < val else "")
                  + extra, flush=True)
            return rep

        for p in primes:
            print(f"p = {p}, dim = {2 * p}")
            A = erdos_turan(p)
            single = erdos_turan(next_prime(2 * p))[: 2 * p]
            row = {}
            lam_single, es, lab = adversarial(single, m, rng)
            row["Sidon"] = report("Sidon", single, lam_single, es, lab)
            shift = np.concatenate([A, A + 1])
            lam_shift, es, lab = adversarial(shift, m, rng)
            row["shift"] = report("A u (A+1)", shift, lam_shift, es, lab)
            q = 2 * p
            B0 = random_displacements(A, q, rng)
            U0 = np.concatenate([A, B0])
            lam_rand, es, lab = adversarial(U0, m, rng)
            row["random"] = report("A u B random", U0, lam_rand, es, lab,
                                   f"; R(AuB) = {R_of(U0)}")
            lam_srch, B, eset, lab = local_search(A, B0, m, rng, q, moves=150)
            U = np.concatenate([A, B])
            assert len(set(B.tolist()) & set(A.tolist())) == 0 and R_of(B) <= 2
            print(f"  (local search over the displacements: {lam_srch:.4e})")
            lam_srch, eset, lab = refine(U, m, lam_srch, eset, lab)
            lam_u, part_u, t_u, top_u, Rt_u = profile(U, eset)
            RU = R_of(U)
            ni, K = len(set((B - A).tolist())), K_anchor(A, B)
            row["searched"] = report(
                "A u B searched", U, lam_u, eset, lab,
                f"; R(B) = {R_of(B)}, R(AuB) = {RU}, #i(A) = {ni}, K_phi = {K};"
                f" participation {part_u:.1f}, t = {t_u}, lambda_min on the t main frequencies"
                f" {top_u:.4e}, R of these {Rt_u}")
            row["RU"], row["ni"], row["K"] = RU, ni, K
            lam_ss, S1, eset1, lab = local_search_single(single, m, rng, moves=150, Rmax=RU)
            print(f"  (local search over single sets: {lam_ss:.4e})")
            lam_ss, eset1, lab = refine(S1, m, lam_ss, eset1, lab)
            lam_s, part_s, t_s, top_s, Rt_s = profile(S1, eset1)
            row["single"] = report(
                "single S searched, R(S) <= R(AuB)", S1, lam_s, eset1, lab,
                f"; R(S) = {R_of(S1)}; participation {part_s:.1f}, t = {t_s},"
                f" lambda_min on the t main frequencies {top_s:.4e}, R of these {Rt_s}")
            row["RS"] = R_of(S1)
            row["i0"], row["i"], row["S"] = (B0 - A).tolist(), (B - A).tolist(), S1.tolist()
            reported[(m, p)] = row

    print("\nTable 1 (m = 1/4; reported values, rounded from the doubles):")
    for p in primes:
        r = reported[(0.25, p)]
        print(f"${p}$ & " + " & ".join(sci(r[c]) for c in ("Sidon", "shift", "random", "searched"))
              + f" & ${r['RU']}$ & ${r['ni']}$ & ${r['K']}$ & {sci(r['single'])} & ${r['RS']}$\\\\")
    print("\nm = 1/2: ranges of the reported values over p (rounded outward to three decimals)")
    for c in ("Sidon", "shift", "random", "searched", "single"):
        vals = [reported[(0.5, p)][c] for p in primes]
        print(f"  {c}: [{math.floor(min(vals) * 1000) / 1000:.3f},"
              f" {math.ceil(max(vals) * 1000) / 1000:.3f}] (min {min(vals):.4e},"
              f" max {max(vals):.4e})")
    for m in (0.25, 0.5):
        print(f"progressions at m = {m}, rounded: "
              + ", ".join(f"l={l}: {v:.1e}" for l, v in calib[m].items()))
    print("\nconfigurations: displacements i(a) of the random and of the searched B (in increasing"
          " order of a in A_p), and the searched single set S")
    for (m, p), r in reported.items():
        print(f"m = {m}, p = {p}: random i = {' '.join(map(str, r['i0']))}; searched i ="
              f" {' '.join(map(str, r['i']))}; S = {' '.join(map(str, r['S']))}")
