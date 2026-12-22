# Curated by Paata Ivanisvili
# Hostile audit A of targets/semi-one-sided-4, independent test of Theorems 1, 2 and Corollary 3 (own code, no file of code_A is used).
# PRIMAL side: the quadratic program
#     K = max { |h^(N)| : ||h|| <= 1, int_F |h|^2 <= rho^2, h^(p) = 0 for p < N unless N-p in {1..L} or in {k_1..k_n} },
# with the frequencies cut at N+M (so the computed K is a lower bound for the true maximum; M is increased until it is stable).
# F is a union of cells of the grid Z/G; its Fourier coefficients are exact up to rounding. By Lagrange duality for two convex
# quadratic constraints K^2 = min_{0<=s<=1} e_N^T (s I + (1-s) rho^{-2} A_F)^{-1} e_N.
# DUAL side: delta = Omega/Omega(0) from the power series exp(l*(Herglotz series of chi_F)), P(x), the certificate v_n of Theorem 1,
# the exact least norm of a certificate (Gram matrix).
# Tested: (1) K <= sqrt2 rho^nu ||v_min|| ; (2) ||v_min|| <= ||v_n|| <= S_0 prod P(k_i)/P(k_i-k_{i-1}-1) ; (3) the last product <= S_0 P(k_n)^r ;
# (4) (delta v_n)^(k) = 0 ; (5) S_0 <= 2^L rho^{-2(1-nu)} ; (6) K <= bound of Theorem 2.
# Sets F: random unions of cells, arcs, resonant sets {sum cos(2 pi k_i x + phi_i) < tau}, and a local search that MAXIMIZES K/bound.
import sys, math
import numpy as np
from mpmath import mp, mpf, mpc
mp.dps = 60

def chi_hat(mask, m):
    """Fourier coefficients of chi_F, F = union of cells [j/G,(j+1)/G), at the integers m (array)."""
    G = len(mask); m = np.asarray(m)
    J = np.nonzero(mask)[0]
    out = np.empty(m.shape, complex)
    z = m == 0
    out[z] = mask.mean()
    mm = m[~z].astype(float)
    cell = (1 - np.exp(-2j * np.pi * mm / G)) / (2j * np.pi * mm)
    out[~z] = cell * np.exp(-2j * np.pi * np.outer(mm, J) / G).sum(axis=1)
    return out

def primal(mask, l, L, ks, M):
    """K computed from the quadratic program; index = frequency - N."""
    fr = np.array(sorted([-k for k in ks] + [-j for j in range(1, L + 1)]) + list(range(0, M + 1)))
    dif = fr[:, None] - fr[None, :]
    u, inv = np.unique(dif, return_inverse=True)
    A = chi_hat(mask, u)[inv].reshape(dif.shape)        # A[a,b] = int_F e((b-a)x)-type entry (Hermitian up to conjugation)
    A = (A + A.conj().T) / 2
    w, V = np.linalg.eigh(A); w = np.clip(w, 0, 1)
    c = np.abs(V[list(fr).index(0)]) ** 2
    r2 = math.exp(2 * l)
    f = lambda s: float((c / (s + (1 - s) * r2 * w)).sum())
    a, b = 0.0, 1.0                                       # f is convex in s
    g = (math.sqrt(5) - 1) / 2
    x1, x2 = b - g * (b - a), a + g * (b - a); f1, f2 = f(x1), f(x2)
    for _ in range(90):
        if f1 < f2: b, x2, f2 = x2, x1, f1; x1 = b - g * (b - a); f1 = f(x1)
        else: a, x1, f1 = x1, x2, f2; x2 = a + g * (b - a); f2 = f(x2)
    return math.sqrt(min(f1, f2, f(1.0)))

def delta_series(mask, l, Q):
    """Taylor coefficients of exp(l*(chi_F + i*conj)) / value at 0 : log delta = 2 l sum_{m>=1} chi_hat(m) z^m."""
    ch = chi_hat_mp(mask, Q)
    lam = [mpc(0)] + [2 * l * ch[m] for m in range(1, Q + 1)]
    d = [mpc(1)] + [mpc(0)] * Q
    for m in range(1, Q + 1):                             # m d_m = sum j lam_j d_{m-j}
        d[m] = sum((j * lam[j] * d[m - j] for j in range(1, m + 1)), mpc(0)) / m
    return d

def chi_hat_mp(mask, Q):
    G = len(mask); J = [int(j) for j in np.nonzero(mask)[0]]
    root = [mp.expjpi(-2 * mpf(j) / G) for j in range(G)]
    out = [mpf(int(sum(mask))) / G]
    for m in range(1, Q + 1):
        s = sum((root[(m * j) % G] for j in J), mpc(0))
        out.append(s * (1 - root[m % G]) / (2j * mp.pi * m))
    return out

def norm(v): return mp.sqrt(sum((abs(x) ** 2 for x in v), mpf(0)))

def certificate(d, L, ks):
    P2 = []; s = mpf(0)
    for x in d: s += abs(x) ** 2; P2.append(s)
    v = [mpc(0)] * (max(ks + [L]) + 1); v[0] = mpc(1)      # v_0 = truncated series of 1/delta
    for k in range(1, L + 1): v[k] = -sum((d[k - m] * v[m] for m in range(k)), mpc(0))
    S0 = norm(v); prod = S0; prev = L
    for k in ks:
        p_i = k - prev - 1
        R = sum((v[m] * d[k - m] for m in range(prev + 1)), mpc(0))
        for p in range(p_i + 1): v[k - p] -= R * mp.conj(d[p]) / P2[p_i]
        prod *= mp.sqrt(P2[k] / P2[p_i]); prev = k
    res = max([abs(sum((d[k - m] * v[m] for m in range(k + 1)), mpc(0))) for k in list(range(1, L + 1)) + ks] or [mpf(0)])
    return v, S0, prod, res, (mp.sqrt(P2[ks[-1]]) if ks else mpf(1))

def least_norm(d, zeros):
    """min ||v|| over v in H^2, v(0)=1, (delta v)^(k)=0 for k in zeros = 1/dist(e_0, span of (conj d_{k-m})_m)."""
    n = len(zeros)
    if n == 0: return mpf(1)
    # condition: sum_{m>=1} v_m d_{k-m} = -d_k ; minimal norm solution via the Gram matrix of the rows (d_{k-m})_{m>=1}
    B = mp.matrix(n, n); b = mp.matrix(n, 1)
    for i, k in enumerate(zeros):
        b[i] = -d[k]
        for j, q in enumerate(zeros):
            B[i, j] = sum((d[k - m] * mp.conj(d[q - m]) for m in range(1, min(k, q) + 1)), mpc(0))
    y = mp.lu_solve(B, b)
    val = sum((mp.conj(b[i]) * y[i] for i in range(n)), mpc(0))
    return mp.sqrt(1 + mp.re(val))

def sep_index(L, ks):
    kap = lambda j: 0 if j < 0 else ([L] + ks)[j]
    r = 1
    while not all(kap(i) - kap(i - 1) > kap(i - r) for i in range(1, len(ks) + 1)): r += 1
    return r

def theorem2(l, nu, L, r):
    return math.sqrt(2) * math.exp(-l * (nu - r * (1 - nu))) if L == 0 else math.sqrt(2) * 2 ** L * math.exp(-l * (nu - (r + 2) * (1 - nu)))

def make_set(kind, G, beta, ks, rng):
    bad = max(1, int(round(beta * G)))
    if kind == 'random': J = rng.permutation(G)[:bad]
    elif kind == 'arc': s = rng.integers(G); J = (s + np.arange(bad)) % G
    else:
        x = (np.arange(G) + .5) / G; S = sum(np.cos(2 * np.pi * k * x + rng.uniform(0, 2 * np.pi)) for k in ks)
        J = np.argsort(-S)[:bad]
    mask = np.ones(G, int); mask[J] = 0
    return mask

if __name__ == '__main__':
    mode = sys.argv[1]; rng = np.random.default_rng(int(sys.argv[2]))
    heads = [(0, [1]), (0, [1, 2]), (0, [1, 2, 3, 5]), (0, [1, 2, 3, 5, 7, 11]), (0, [1, 3, 7, 15]), (0, [2, 5, 11]), (0, [1, 2, 3, 5, 8, 13]),
             (0, [3, 4, 6, 9]), (1, [2, 3, 5]), (2, [3, 5, 8]), (2, [5, 11]), (3, [7, 15]), (3, [4, 6, 9, 14])]
    if mode == 'grid':
        cnt = viol = 0; worst = {}
        for L, ks in heads:
            r = sep_index(L, ks); wr = 0; tight = 0
            for beta in (0.05, 0.12, 0.2, 0.35):
                for l in (0.5, 2.0, 5.0):
                    for kind in ('random', 'arc', 'resonant'):
                        mask = make_set(kind, 60, beta, ks, rng); nu = mask.mean(); cnt += 1
                        K = primal(mask, l, L, ks, 220)
                        d = delta_series(mask, mpf(l), ks[-1]); v, S0, prod, res, Pn = certificate(d, L, ks)
                        vm = least_norm(d, sorted(set(range(1, L + 1)) | set(ks)))
                        e = 1 + 1e-9; rho = math.exp(-l)
                        ok = (K <= math.sqrt(2) * rho ** nu * float(vm) * e, vm <= norm(v) * e, norm(v) <= prod * e, prod <= S0 * Pn ** r * e,
                              S0 <= 2 ** L * mp.exp(2 * (1 - nu) * l) * e, res < mpf(10) ** -35, K <= theorem2(l, nu, L, r) * e)
                        if not all(ok): viol += 1; print('VIOLATION', L, ks, beta, l, kind, ok)
                        wr = max(wr, K / theorem2(l, nu, L, r)); tight = max(tight, K / (math.sqrt(2) * rho ** nu * float(vm)))
            print(f'L={L} k={ks} r={r}: max K/(bound of Theorem 2) = {wr:.4f}, max K/(sqrt2 rho^nu * least norm) = {tight:.4f}', flush=True)
        print('cases', cnt, 'violations', viol)
    if mode == 'search':
        l = float(sys.argv[3]); G = 48
        for L, ks in heads:
            r = sep_index(L, ks); best = 0
            for start in range(3):
                bad = int(rng.choice([2, 4, 6, 8])); mask = make_set('random' if start else 'resonant', G, bad / G, ks, rng)
                nu = mask.mean(); cur = primal(mask, l, L, ks, 110)
                for it in range(120):
                    m2 = mask.copy(); i = rng.choice(np.nonzero(mask == 0)[0]); j = rng.choice(np.nonzero(mask == 1)[0]); m2[i], m2[j] = 1, 0
                    c = primal(m2, l, L, ks, 110)
                    if c > cur: cur, mask = c, m2
                best = max(best, cur / theorem2(l, nu, L, r))
            print(f'l={l} L={L} k={ks} r={r}: after a local search over F, max K/(bound of Theorem 2) = {best:.4f}', flush=True)
