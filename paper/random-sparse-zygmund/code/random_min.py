"""Numerical evidence (not a proof) for Nazarov's question on polynomials with random sparse spectrum.

A = uniformly random subset of {1..n} with floor(n^p) elements.  For E a union of grid cells
[j/G,(j+1)/G) (or E = {x : dx mod 1 in F} with F a union of cells), the Gram matrix
(chi_E^(a'-a))_{a,a' in A} is computed exactly from the Fourier coefficients of the cells, so its
smallest eigenvalue is the exact value of min_{f in L^2_A} int_E|f|^2/||f||^2 for that explicit E;
the minimum over the sets E found is an upper bound for inf_{mu(E)=m} lambda_min(T_E).

Search: alternating minimization (bottom eigenvector f -> sublevel set of |f| of measure m).
Starts: an arc, a random cell set, 4 sublevel sets of random polynomials with spectrum in A, and
the periodized arcs {dx mod 1 in [0,m)} for the NPER differences d with the smallest exact value;
for these the alternation is also run inside the residue class structure (f in one class mod d).

Reported per (p, n, seed, m): best value, its start type, longest AP in A (over all differences)
and the progression value v_l (computed here for {0..l-1}), the participation number of the bottom
eigenvector, and the number of eigenvalues of T_E below m/10, m/100, m/1000 for the best E.

Usage: python3 random_min.py [quick] > random_min.txt   (numpy only, fixed seeds, <= 2 threads;
progress and timing go to stderr)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import time
import numpy as np

G = 1 << 15
R_GRID = np.fft.fftfreq(G, d=1.0 / G).round().astype(np.int64)
with np.errstate(divide="ignore", invalid="ignore"):
    CELL = np.where(R_GRID == 0, 1.0 / G,
                    (1 - np.exp(-2j * np.pi * R_GRID / G)) / (2j * np.pi * R_GRID))
NALT = 30
NPER = 6


def fhat(mask):
    return np.fft.fft(mask.astype(float)) * CELL


def gram(S, mask, d=1):
    D = S[:, None] - S[None, :]
    if d == 1:
        return fhat(mask)[D % G]
    return np.where(D % d == 0, fhat(mask)[(D // d) % G], 0)


def values_at_midpoints(S, coef):
    a = np.zeros(G, dtype=complex)
    np.add.at(a, S % G, coef * np.exp(1j * np.pi * S / G))
    return np.abs(np.fft.ifft(a) * G)


def lowest_mask(vals, k):
    mask = np.zeros(G, bool)
    mask[np.argpartition(vals, k)[:k]] = True
    return mask


def bottom(S, mask, d=1):
    M = gram(S, mask, d)
    w, V = np.linalg.eigh(M)
    return w, V


def alternate(S, mask, k, nalt=NALT):
    best = None
    for _ in range(nalt):
        w, V = bottom(S, mask)
        val = w[0]
        if best is None or val < best[0] - 1e-15:
            best = (val, mask.copy(), w, V[:, 0])
        elif val >= best[0] - 1e-15:
            break
        mask = lowest_mask(values_at_midpoints(S, V[:, 0]), k)
    return best


def alternate_periodized(S, d, k, nalt=NALT):
    """E = {x : dx mod 1 in F}; L^2_S splits by residues mod d.  Each step: bottom eigenvector over
    all classes (block diagonal), restricted to its class rho: f = e_rho * g(dx); new F = sublevel
    set of |g|."""
    S = np.asarray(S, dtype=np.int64)
    mask = np.zeros(G, bool)
    mask[:k] = True
    best = None
    for _ in range(nalt):
        w, V = bottom(S, mask, d)
        val = w[0]
        if best is None or val < best[0] - 1e-15:
            best = (val, mask.copy())
        elif val >= best[0] - 1e-15:
            break
        v = V[:, 0]
        rho = S[np.argmax(np.abs(v))] % d
        sel = (S % d) == rho
        Sr = (S[sel] - rho) // d
        mask = lowest_mask(values_at_midpoints(Sr, v[sel]), k)
    return best


def class_value_arc(S, d, Ah, m):
    """Exact value of the periodized arc {dx mod 1 in [0,m)} on L^2_S (block diagonal over the
    residue classes mod d; two-element classes {x, x+jd} have value m - |Ah[j]|)."""
    S = np.asarray(S, dtype=np.int64)
    res = S % d
    order = np.lexsort((S, res))
    r_sorted, s_sorted = res[order], S[order]
    bounds = np.flatnonzero(np.diff(r_sorted)) + 1
    starts = np.concatenate(([0], bounds))
    ends = np.concatenate((bounds, [len(S)]))
    sizes = ends - starts
    best = m
    two = starts[sizes == 2]
    if len(two):
        j = (s_sorted[two + 1] - s_sorted[two]) // d
        best = min(best, float(m - np.abs(Ah[j % G]).max()))
    for a, b in zip(starts[sizes >= 3], ends[sizes >= 3]):
        T = (s_sorted[a:b] - r_sorted[a]) // d
        D = T[:, None] - T[None, :]
        best = min(best, float(np.linalg.eigvalsh(Ah[D % G])[0]))
    return best


def longest_ap_fast(S, n):
    pos = np.zeros(n + 1, bool)
    pos[S] = True
    bestl, bestd = 1, 1
    S = np.asarray(S, dtype=np.int64)
    for d in range(1, n):
        if (bestl) * d > n:
            break
        cur = pos[S]  # all True
        l = 1
        shifted = S + d
        alive = np.ones(len(S), bool)
        while True:
            nxt = S + l * d
            ok = np.zeros(len(S), bool)
            inr = nxt <= n
            ok[inr] = pos[nxt[inr]]
            alive &= ok
            if not alive.any():
                break
            l += 1
        if l > bestl:
            bestl, bestd = l, d
    return bestl, bestd


def prog_values(k, lmax=9):
    out = {}
    for l in range(2, lmax + 1):
        S = np.arange(l, dtype=np.int64)
        best = 1.0
        rng = np.random.default_rng(7)
        starts = [np.zeros(G, bool)]
        starts[0][:k] = True
        starts[0] = np.roll(starts[0], -k // 2)
        for _ in range(3):
            mm = np.zeros(G, bool)
            mm[rng.choice(G, k, replace=False)] = True
            starts.append(mm)
        for st in starts:
            b = alternate(S, st, k, nalt=60)
            best = min(best, b[0])
        out[l] = best
    return out


def run_case(p, n, seed, m, PV):
    rng = np.random.default_rng(1000 * seed + n)
    N = int(np.floor(n ** p))
    S = np.sort(rng.choice(np.arange(1, n + 1), N, replace=False)).astype(np.int64)
    k = int(round(m * G))
    results = []
    d1best = []
    # starts with d = 1
    arc = np.zeros(G, bool)
    arc[:k] = True
    b = alternate(S, arc, k)
    results.append(("arc", b[0]))
    d1best.append(b)
    mm = np.zeros(G, bool)
    mm[rng.choice(G, k, replace=False)] = True
    b = alternate(S, mm, k)
    results.append(("random", b[0]))
    d1best.append(b)
    for t in range(4):
        c = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        b = alternate(S, lowest_mask(values_at_midpoints(S, c), k), k)
        results.append((f"sub{t}", b[0]))
        d1best.append(b)
    # periodized arcs: exact values for all d <= n (classes), keep the NPER best
    Ah = fhat(arc)
    vals = []
    for d in range(1, n):
        vals.append((class_value_arc(S, d, Ah, m), d))
    vals.sort()
    per = vals[:NPER]
    for v, d in per:
        results.append((f"per_d{d}", v))
        b = alternate_periodized(S, d, k)
        results.append((f"perF_d{d}", b[0]))
    best = min(results, key=lambda t: t[1])
    # final analysis of best E (recompute for d=1 types only)
    l, dl = longest_ap_fast(S, n)
    out = dict(p=p, n=n, N=N, seed=seed, m=m, best=float(best[1]), start=best[0],
               lmax=l, dl=dl, vl=PV.get(l, float('nan')))
    # diagnostics for the best d=1 set: participation number of the bottom eigenvector, its
    # frequency span, and eigenvalue counts below m/10, m/100, m/1000
    bb = min(d1best, key=lambda t: t[0])
    w, v = bb[2], bb[3]
    pw = np.abs(v) ** 2
    out["part"] = float(1.0 / np.sum(pw ** 2))
    top = np.argsort(pw)[::-1]
    cum = np.cumsum(pw[top])
    k99 = int(np.searchsorted(cum, 0.99) + 1)
    sup = np.sort(S[top[:k99]])
    out["k99"] = k99
    out["span99"] = int(sup[-1] - sup[0])
    out["cnt"] = tuple(int(np.sum(w < m * t)) for t in (0.1, 0.01, 0.001))
    out["d1"] = float(bb[0])
    return out, results


def main():
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    plan = {0.55: [512, 1024, 2048, 4096, 8192, 16000],
            0.6: [512, 1024, 2048, 4096, 8192, 16000],
            0.75: [256, 512, 1024, 2048, 4096, 8192]}
    if quick:
        plan = {0.75: [256, 512]}
    seeds = [1, 2, 3] if not quick else [1]
    ms = [0.25, 0.5]
    t0 = time.time()
    PVs = {}
    for m in ms:
        PVs[m] = prog_values(int(round(m * G)))
        print(f"# progression values m={m}: " + ", ".join(f"v{l}={v:.3e}" for l, v in PVs[m].items()), flush=True)
    print("# p n N seed m best start lmax d_lmax v_lmax | d1best part k99 span99 cnt(<m/10,<m/100,<m/1000)"
          " | all start values", flush=True)
    for p, ns in plan.items():
        for n in ns:
            for seed in seeds:
                for m in ms:
                    out, res = run_case(p, n, seed, m, PVs[m])
                    tag = " ".join(f"{r[0]}:{r[1]:.2e}" for r in res)
                    print(f"{p} {n} {out['N']} {seed} {m} {out['best']:.3e} {out['start']} "
                          f"{out['lmax']} {out['dl']} {out['vl']:.3e} | {out['d1']:.3e} {out['part']:.1f} "
                          f"{out['k99']} {out['span99']} {out['cnt']} | {tag}", flush=True)
                    print(f"[{time.time()-t0:.0f}s] p={p} n={n} seed={seed} m={m}", file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
