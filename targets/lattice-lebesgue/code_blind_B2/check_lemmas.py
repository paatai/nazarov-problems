"""Numerical sanity checks (evidence only) of the paper's Lemma W, Lemma Q and of
the elementary inequalities used in blind_reconstruction_B2.md.

Run:  nice -n 10 timeout 600 python3 check_lemmas.py
"""
import numpy as np
from scipy import integrate

A = (8 / np.pi) ** 4


def bhat(x):
    y = np.pi * np.asarray(x, dtype=float) / 8
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def tail_sum(L, T, power, jmax_factor=4000):
    """sum_{|j|>=T} bhat(j/L)^2 |j|^power, with an integral bound for the far tail."""
    j0 = int(np.ceil(T))
    jmax = int(jmax_factor * max(T, L))
    s = 0.0
    for start in range(j0, jmax, 10**7):
        j = np.arange(start, min(start + 10**7, jmax), dtype=float)
        s += np.sum(bhat(j / L) ** 2 * j**power)
    # remainder: bhat^2 <= A L^4 j^-4
    rem = A * L**4 * (jmax - 1.0) ** (power - 3) / (3 - power)
    return 2 * (s + rem)


print("Lemma W(a): sum_j bhat(j/L)^2 vs 16L/3")
for L in [8, 16, 64, 256, 1024]:
    j = np.arange(-400 * L, 400 * L + 1, dtype=float)
    s = np.sum(bhat(j / L) ** 2)
    print(f"  L={L:5d}  sum={s:.6f}  16L/3={16*L/3:.6f}")

print("Lemma W(b) with T = M*L: tail vs 28.04(1+3/T) L^4 T^-3")
for L in [8, 64, 512]:
    for M in [1, 4, 32, 256]:
        T = M * L
        t = tail_sum(L, T, 0)
        bnd = 28.04 * (1 + 3 / T) * L**4 / T**3
        print(f"  L={L:4d} M={M:4d} tail={t:.4e} bound={bnd:.4e} ok={t <= bnd}")

print("Lemma W(d): sum_j bhat(j/L)^2 |j| vs 14 L^2")
for L in [8, 16, 64, 256]:
    s = tail_sum(L, 1, 1) / 1.0  # sum over |j|>=1 (j=0 term is 0)
    print(f"  L={L:4d}  sum/L^2={s/L**2:.4f}  (claimed <= 14)")


def rho(L, u):
    """periodized density rho_L(u) = L*beta(L u), beta(x)=8(1-8|x|)_+ ; u in (-1/2,1/2]"""
    return L * 8 * np.clip(1 - 8 * np.abs(L * u), 0, None)


print("Lemma Q: int_{S_L}|g_L| via Re g=1/2, Im g = (1/2) int rho_L(u) cot(pi(s-u)) du")
for L in [8, 16, 64, 512, 4096]:
    def img(s):
        f = lambda u: rho(L, u) / np.tan(np.pi * (s - u))
        v, _ = integrate.quad(f, -1 / (8 * L), 1 / (8 * L), limit=200)
        return 0.5 * v

    def absg(s):
        return np.hypot(0.5, img(s))

    I, _ = integrate.quad(absg, 1 / (2 * L), 1 / L, limit=200)
    I *= 2  # both halves of S_L
    mn = min(img(s) / L for s in np.linspace(1 / (2 * L), 1 / L, 41))
    print(f"  L={L:5d}  int_S_L |g_L| = {I:.5f} (paper: >= 0.1321)  min Im g/L = {mn:.4f}")

print("Windowed interval bound |G_B(s)| <= 1/(2(||s|| - 1/(8L)))")
rng = np.random.default_rng(1)
worst = 0.0
for trial in range(300):
    L = 2 ** rng.integers(3, 8)
    lo = rng.integers(-300, 300)
    hi = lo + rng.integers(0, 400)
    v2 = rng.integers(-400, 400)
    x = np.arange(lo, hi + 1)
    wts = bhat((x - v2) / L)
    s = rng.uniform(1 / (8 * L) * 1.05, 0.5, size=200) * rng.choice([-1, 1], size=200)
    G = np.abs(np.exp(2j * np.pi * np.outer(s, x)) @ wts)
    bnd = 1 / (2 * (np.abs(s) - 1 / (8 * L)))
    worst = max(worst, np.max(G / bnd))
print(f"  max ratio |G|/bound over 300x200 random tests = {worst:.4f} (must be <= 1)")

print("Diamond columns: |R_k1 symdiff R_v1| <= 2|k1-v1|")
for N in [7, 8, 31, 64]:
    c = (N - 1) / 2
    ks = np.arange(-2 * N, 3 * N)
    def col(k1):
        h = N - 1 - abs(k1 - c)
        return set(x for x in ks if abs(x - c) <= h)
    cols = {k1: col(k1) for k1 in range(-N, 2 * N + 1)}
    ok = all(len(cols[a] ^ cols[b]) <= 2 * abs(a - b) for a in cols for b in cols)
    inQ = all((x, y) in {(k1, k2) for k1 in cols for k2 in cols[k1]}
              for x in range(N) for y in range(N))
    print(f"  N={N:3d}  Lipschitz bound holds: {ok};  Q_N in R: {inQ}")

print("S'_a contains S_a + [-2^{-a-3}, 2^{-a-3}] (a>=3): checked on a fine grid")
for a in range(3, 9):
    s = np.linspace(2.0 ** (-a - 1), 2.0 ** (-a) * (1 - 1e-12), 2001)
    y = np.linspace(-(2.0 ** (-a - 3)), 2.0 ** (-a - 3), 201)
    t = np.abs(s[:, None] + y[None, :])
    ok = np.all((t >= 3 / 8 * 2.0 ** (-a) - 1e-15) & (t < 9 / 8 * 2.0 ** (-a)))
    print(f"  a={a}: {ok}")
