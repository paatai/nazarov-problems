# Curated by Paata Ivanisvili
# Second check of optional addition 4 (a single weight, no rearrangement). Exact integer arithmetic, exhaustive enumeration.
# The weight has 2^D pieces with integer values, T is a set of pieces. A configuration consists of the positions (p,q) on the
# pieces; at a node K with P_K in R one may stop with the cost m_K|q-p|. The cost on a piece is w*g, g = |q-p| if the piece
# is not in T or if P is in R, and in S: g = p+q (one-sided), g = p+q-2pq (two-sided); this is the smallest cost for a
# constant weight. Multipliers in [-1,1]: ALL configurations with positions in (1/N)Z^2 in the box [-L,L+1]^2.
# Signs: all configurations with positions in (1/(N k))Z^2 in the same box. (Signs satisfy linear equations, so the
# best positions can have larger denominators; on the same lattice, k = 1, signs can be worse only for this reason.)
# Claim that is tested: for every value of <psi> the best cost for signs is <= the best cost for multipliers.
# One-sided level sets: a configuration with p+q = s and cost c can be multiplied by r > 0 (then p+q = rs, cost rc). So the
# exact smallest cost for signs is at most s*c1, c1 = min(cost/s) over all enumerated configurations with signs; this removes
# the restriction to a lattice. It is compared with every configuration with multipliers ("by homogeneity").
# Positive control: with BOTH means prescribed the best cost for signs is larger for some starts.
# usage: python3 single_weight_enumeration.py SIDES D N L TRIALS SEED k1 k2 ...
import sys, numpy as np
sides, D, N, L, trials, seed = map(int, sys.argv[1:7]); ks = list(map(int, sys.argv[7:]))
rng = np.random.default_rng(seed)
BIG = np.int64(1) << 60

def leaf(w, inT, n):
    c = np.arange((2 * L + 1) * n + 1, dtype=np.int64) - L * n
    p, q = np.meshgrid(c, c, indexing='ij')
    g = n * np.abs(q - p)                                # cost times n^2
    if inT:
        if sides == 1: S = (p > 0) & (q > 0); val = n * (p + q)
        else: S = (p > 0) & (p < n) & (q > 0) & (q < n); val = n * (p + q) - 2 * p * q
        g = np.where(S, val, g)
    return w * g

def combine(a, b, mult):
    m = a.shape[0]; out = np.full((2 * m - 1, 2 * m - 1), BIG, dtype=np.int64)
    def step(i, j):
        ia0, ia1 = max(0, i), min(m, m + i); ja0, ja1 = max(0, j), min(m, m + j)
        s = slice(2 * ia0 - i, 2 * (ia1 - 1) - i + 1, 2); t = slice(2 * ja0 - j, 2 * (ja1 - 1) - j + 1, 2)
        np.minimum(out[s, t], a[ia0:ia1, ja0:ja1] + b[ia0 - i:ia1 - i, ja0 - j:ja1 - j], out=out[s, t])
    r = range(-(m - 1), m)
    if mult:
        for i in r:
            for j in r:
                if i * j <= 0: step(i, j)
    else:
        for i in r: step(i, 0)
        for j in r: step(0, j)
    return out

def node(h, k, W, T, mult, n):
    if h == 0: return leaf(W[k], T[k], n)
    out = combine(node(h - 1, 2 * k, W, T, mult, n), node(h - 1, 2 * k + 1, W, T, mult, n), mult)
    m = out.shape[0]; u = n * 2 ** h; c = np.arange(m, dtype=np.int64) - L * u
    p, q = np.meshgrid(c, c, indexing='ij')
    R = ((p <= 0) | (q <= 0)) if sides == 1 else ((p <= 0) | (q <= 0) | (p >= u) | (q >= u))
    return np.where(R, np.minimum(out, min(W[k * 2 ** h:(k + 1) * 2 ** h]) * n * np.abs(q - p)), out)

def line_minima(a, n):                                   # minimum of the cost over all starts with p+q = r/(n 2^D)
    size = a.shape[0]; off = L * n * 2 ** D; f = np.fliplr(a)
    return lambda r: int(f.diagonal(size - 1 - (r + 2 * off)).min())

unit = N * 2 ** D; cases = 0; worse = {k: 0 for k in ks}; top = {k: 0.0 for k in ks}; control = 0; equal = 0; hom = 0; homtop = 0.0
for t in range(trials):
    n = 2 ** D
    W = [int(x) for x in rng.integers(1, 10, n)]; T = [bool(x) for x in rng.random(n) < rng.choice([0.4, 0.6, 0.9])]
    if not any(T): T[int(rng.integers(n))] = True
    M = node(D, 0, W, T, True, N); lm = line_minima(M, N); best = {}; exact = {}; kk = int(np.lcm.reduce(ks))
    for k in ks:
        A = node(D, 0, W, T, False, N * k); la = line_minima(A, N * k)
        for r in range(1, 2 * unit):
            x, y = la(r * k), lm(r) * k * k              # both are costs times (N k)^2 2^D
            best[r] = min(best.get(r, BIG), x / (k * k)); exact[r] = min(exact.get(r, 1 << 80), x * (kk // k) ** 2)
            if x > y: worse[k] += 1; top[k] = max(top[k], x / y - 1)
        if k == ks[-1]:
            sub = A[::k, ::k]; o = L * unit; e = o + unit
            if (sub[o + 1:e, o + 1:e] > M[o + 1:e, o + 1:e] * k * k).any(): control += 1
    if sides == 1:
        num, den = min(((x_, r_) for (r_, x_) in exact.items()), key=lambda z: z[0] / z[1])
        for r in range(1, 2 * unit):
            if num * r > lm(r) * den * kk * kk: hom += 1; homtop = max(homtop, float(num * r / (lm(r) * den * kk * kk) - 1))
    for r in range(1, 2 * unit):
        cases += 1; equal += best[r] <= lm(r) + 1e-9
print(f'sides={sides} D={D} N={N} box=[{-L},{L+1}]^2 weights={trials} seed={seed}, values of <psi>: {cases}')
for k in ks: print(f'  signs on the lattice 1/{N*k}: worse than multipliers on the lattice 1/{N} in {worse[k]} cases, largest ratio-1 = {top[k]:.4f}')
print(f'  signs on at least one of these lattices are as good as multipliers in {equal} of {cases} cases')
if sides == 1: print(f'  by homogeneity: signs worse than multipliers in {hom} of {cases} cases, largest ratio-1 = {homtop:.4f}')
print(f'  positive control, both means prescribed, signs on 1/{N*ks[-1]}: signs worse at some start in (0,1)^2 for {control} of {trials} weights')
