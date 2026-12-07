"""Numerical checks quoted in the paper (evidence only; nothing here is used as a proof step).

Single-threaded (numpy + mpmath).  Run:  python3 checks.py > checks.txt   (about 15 s).

1. Constants: lambda, kappa(1), the crossing point in Proposition 5.2(c), the q = 3 example of Corollary 7.6.
2. Lemma 3.1 / 3.2: brute force over all switching sequences for random configurations on circles.
3. Proposition 7.5: the Sudler-product identity versus a direct O(q^2) evaluation of I_1.
4. Hypothesis (H): the finite range N <= 21 in 50-digit arithmetic, and min P_N^(1/z(N)) for N <= 10^5.
5. The composition minimum f(N) = I_1 at N = F_m - 1 (exact dynamic programming in floating point).
6. Theorem C: |Q(a)|, ||Q||, Lambda'_{n-1} and Lambda_n for discrete disc Leja sequences started at a.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import itertools
import numpy as np
from mpmath import mp, mpf, sqrt, sin, pi, exp, log, findroot

mp.dps = 50
np.seterr(divide="ignore", invalid="ignore")


def section(title):
    print("\n== " + title)


# ---------------------------------------------------------------- 1. constants
section("1. constants")
lam = findroot(lambda x: exp(exp(x)) * (exp(x) - 1) - 1, 0.25)
print("lambda (root of e^{e^x}(e^x-1)=1) = %s" % mp.nstr(lam, 20))
print("kappa(1) = 9/8; 1 + 2*kappa(1) = %s; 1 + 4*kappa(1) = %s" % (1 + mpf(9) / 4, 1 + mpf(9) / 2))
t_star = 16 / sqrt(65)
print("Prop 5.2(c): 16/t = 2/sqrt(4-t^2) at t = 16/sqrt(65) = %s, common value %s = sqrt(65) = %s"
      % (mp.nstr(t_star, 12), mp.nstr(16 / t_star, 12), mp.nstr(sqrt(65), 12)))
ts = np.linspace(1e-6, 2 - 1e-9, 200001)
print("max_t min(16/t, 2/sqrt(4-t^2)) on a grid = %.10f" % np.max(np.minimum(16 / ts, 2 / np.sqrt(4 - ts ** 2))))
alpha = (sqrt(5) - 1) / 2
P1 = abs(2 * sin(pi * alpha))
P2 = P1 * abs(2 * sin(2 * pi * alpha))
print("golden alpha: P_1 = %s, P_2 = %s, P_1^2 = %s" % (mp.nstr(P1, 15), mp.nstr(P2, 15), mp.nstr(P1 ** 2, 15)))
print("q = 3: I_1 = min(P_2, P_1^2) = %s > 2" % mp.nstr(min(P2, P1 ** 2), 15))
print("2*65^(1/4)*e^2 = %s" % mp.nstr(2 * mpf(65) ** 0.25 * exp(2), 10))


# ---------------------------------------------------------------- helpers for I_tau
def switching_sequences(q):
    for r in range(q):
        for inner in itertools.combinations(range(1, q), r):
            yield (0,) + inner + (q,)


def ratio(y, ns):
    num = 1.0
    for l in range(len(ns) - 1):
        for j in range(ns[l], ns[l + 1]):
            num *= abs(y[ns[l + 1]] - y[j])
    den = np.prod(np.abs(y[0] - y[1:]))
    return num / den


def exps(ns, q):
    e = np.zeros(q + 1)
    m = len(ns) - 1
    for l in range(1, m):
        e[ns[l]] = ns[l] - ns[l - 1]
    e[q] = q - ns[m - 1] - 1
    return e


def itau_brute(y, tau):
    q = len(y) - 1
    return min(tau ** (-(len(ns) - 1)) * ratio(y, ns) for ns in switching_sequences(q))


def log_itau_dp(y, tau):
    """G(j,s) = log|y_s-y_j| + min(G(j-1,s), G(j-1,j)+log(1/tau)); log I = G(q-1,q)+log(1/tau)-sum log|y_0-y_j|."""
    q = len(y) - 1
    lt = np.log(1.0 / tau)
    G = np.zeros(q + 1)                      # G(-1, s) = 0 for all s
    for j in range(q):
        Gnew = np.full(q + 1, np.inf)
        s = np.arange(j + 1, q + 1)
        Gnew[s] = np.log(np.abs(y[s] - y[j])) + np.minimum(G[s], (G[j] + lt) if j >= 1 else np.inf)
        if j == 0:
            Gnew[s] = np.log(np.abs(y[s] - y[0]))
        G = Gnew
    return G[q] + lt - np.sum(np.log(np.abs(y[0] - y[1:])))


# ---------------------------------------------------------------- 2. Lemmas 3.1, 3.2
section("2. Lemma 3.1 identity and antipodal transfer (random circle configurations, brute force)")
rng = np.random.default_rng(1)
err_id, worst_gap, cnt = 0.0, -np.inf, 0
for trial in range(300):
    q = int(rng.integers(1, 10))
    c = complex(rng.normal(), rng.normal())
    r = float(np.exp(rng.normal()))
    th = rng.uniform(0, 2 * np.pi, q + 1)
    y = c + r * np.exp(1j * th)
    p = 2 * c - y[0]
    if np.min(np.abs(y[1:] - p)) < 1e-9:
        continue
    phi = lambda z: 1j * (p + z - 2 * c) / (p - z)
    t = phi(y)
    dphi = lambda z: np.abs(2j * (p - c)) / np.abs(z - p) ** 2
    for ns in switching_sequences(q):
        lhs = ratio(y, ns)
        rhs = ratio(t, ns) * np.prod((dphi(y[0]) / dphi(y[1:])) ** (exps(ns, q)[1:] / 2))
        err_id = max(err_id, abs(np.log(lhs) - np.log(rhs)))
        cnt += 1
    for tau in (1.0, 0.7, 0.4):
        worst_gap = max(worst_gap, np.log(itau_brute(y, tau)) - np.log(itau_brute(t, tau)))
        dp = log_itau_dp(y, tau)
        err_id = max(err_id, abs(dp - np.log(itau_brute(y, tau))))
print("checked %d (configuration, switching sequence) pairs; max log-error of identity / DP = %.2e" % (cnt, err_id))
print("max over configurations of log I_tau(y) - log I_tau(phi y) = %.2e (should be <= 0)" % worst_gap)


# ---------------------------------------------------------------- 3. Proposition 7.5
section("3. Sudler identity versus direct evaluation of I_1 (golden rotation)")
af = (np.sqrt(5.0) - 1) / 2


def logP_table(L):
    d = np.arange(1, L + 1, dtype=np.float64)
    frac = np.mod(d * af, 1.0)
    return np.concatenate([[0.0], np.cumsum(np.log(np.abs(2 * np.sin(np.pi * frac))))])


def composition_dp(Nmax, logP):
    f = np.zeros(Nmax + 1)
    arg = np.zeros(Nmax + 1, dtype=np.int64)
    for N in range(1, Nmax + 1):
        cand = f[N - 1::-1] + logP[1:N + 1]          # l = 1..N
        k = int(np.argmin(cand))
        f[N], arg[N] = cand[k], k + 1
    return f, arg


logP = logP_table(20000)
f, arg = composition_dp(17710, logP)
maxerr = 0.0
for q in range(1, 120):
    y = np.concatenate([[0.0 + 0j], np.exp(2j * np.pi * np.arange(q) * af)])
    maxerr = max(maxerr, abs(log_itau_dp(y, 1.0) - f[q - 1]))
print("q <= 119: max |log I_1 (direct DP) - log f(q-1)| = %.2e" % maxerr)


# ---------------------------------------------------------------- 4. hypothesis (H)
section("4. hypothesis (H): min P_N^(1/z(N))")
fib = [1, 2]
while fib[-1] < 10 ** 6:
    fib.append(fib[-1] + fib[-2])


def zeck(N):
    parts = []
    for F in reversed(fib):
        if F <= N:
            parts.append(F)
            N -= F
    return parts


vals = []
Pm = mpf(1)
for N in range(1, 22):
    Pm *= abs(2 * sin(pi * N * alpha))
    vals.append((Pm ** (mpf(1) / len(zeck(N))), N, Pm))
mn = min(vals)
print("50 digits, N <= 21: min P_N^(1/z(N)) = %s at N = %d; min P_N = %s"
      % (mp.nstr(mn[0], 12), mn[1], mp.nstr(min(v[2] for v in vals), 12)))
L = 100000
lp = logP_table(L)
z = np.array([0] + [len(zeck(N)) for N in range(1, L + 1)])
ratio_z = lp[1:] / z[1:]
k = int(np.argmin(ratio_z))
print("double precision, N <= %d: min P_N^(1/z(N)) = %.6f at N = %d; min P_N = %.6f"
      % (L, np.exp(ratio_z[k]), k + 1, np.exp(lp[1:].min())))


# ---------------------------------------------------------------- 5. golden rotation growth
section("5. I_1 for y_0 = 0, y_j = exp(2 pi i (j-1) alpha), q - 1 = F_m - 1")
print("   q-1     log I_1   log I_1/log q   optimal composition = Zeckendorf digits?")
for F in fib:
    N = F - 1
    if N < 2 or N > 17710:
        continue
    parts, M = [], N
    while M > 0:
        parts.append(int(arg[M]))
        M -= int(arg[M])
    print("%6d  %9.4f   %8.4f        %s" % (N, f[N], f[N] / np.log(N + 1), sorted(parts) == sorted(zeck(N))))


# ---------------------------------------------------------------- 6. Theorem C
section("6. Theorem C: discrete Leja sequences for the closed disc started at a (grid on the unit circle)")
M = 20000
G = np.exp(2j * np.pi * (np.arange(M) + 0.37) / M)
Z = np.exp(2j * np.pi * (np.arange(4 * M) + 0.11) / (4 * M))


def lebesgue(x, Zp):
    L = np.log(np.abs(Zp[None, :] - x[:, None]))
    S = L.sum(axis=0)
    D = np.log(np.abs(x[:, None] - x[None, :]))
    np.fill_diagonal(D, 0.0)
    E = S[None, :] - L - D.sum(axis=1)[:, None]
    fin = np.isfinite(S)
    return float(np.exp(E[:, fin]).sum(axis=0).max())


print("    a    n   |Q(a)|   ||Q||_T   Lambda'_{n-1}  Lambda_n   bound (1+L')^{1/tau_a}+L'/tau_a")
for a in (0.3, 0.7, 0.9):
    pts = [a + 0j]
    lpv = np.log(np.abs(G - a))
    for kk in range(1, 64):
        i = int(np.argmax(lpv))
        pts.append(G[i])
        lpv = lpv + np.log(np.abs(G - G[i]))
    pts = np.array(pts)
    ta = (1 - a) / (1 + a)
    for n in (16, 33, 64):
        x = pts[:n]
        Qa = np.prod(np.abs(a - x[1:]))
        Qn = np.max(np.prod(np.abs(Z[None, :] - x[1:, None]), axis=0))
        Lp = lebesgue(x[1:], Z)
        Ln = lebesgue(x, Z)
        print("  %.1f  %3d  %7.3f  %8.3f   %9.3f   %9.3f   %.3e" % (a, n, Qa, Qn, Lp, Ln, (1 + Lp) ** (1 / ta) + Lp / ta))
print("\nDONE")
