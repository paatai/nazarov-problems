# Curated by Paata Ivanisvili
# Sanity checks for the blind reconstruction A (bump condition for arbitrary measures).
# They test the constants and the examples; they are not part of any proof.
import numpy as np

rng = np.random.default_rng(20261221)


def psi(t, p=1.5):
    return (1.0 + np.abs(np.log(t))) ** p


def S_psi(p=1.5, kmax=2_000_000):
    # 1/psi(1) + sum over all k of 1/psi(2^k); the tail is added by an integral bound
    k = np.arange(1, kmax + 1, dtype=float)
    s = 2.0 * np.sum((1.0 + k * np.log(2.0)) ** (-p)) + 1.0
    tail = 2.0 * (1.0 + kmax * np.log(2.0)) ** (1.0 - p) / ((p - 1.0) * np.log(2.0))
    return 1.0 + s + tail


# ---------------------------------------------------------------- Young functions
def A_lin(t):
    return t


def A_log(t):
    # convex, A(0)=0, comparable with t^2/(1+log^+ t)^2 at infinity
    # A(t) = int_0^t a(u)du with a increasing, a(u) = 2u/(1+log^+ u)^2 made monotone
    t = np.asarray(t, dtype=float)
    return np.interp(t, _grid, _vals)


_g = np.concatenate([[0.0], np.exp(np.linspace(np.log(1e-6), np.log(1e9), 400001))])
_a = 2 * _g / (1 + np.log(np.maximum(_g, 1.0))) ** 2
_a = np.maximum.accumulate(_a)
_grid = _g
_vals = np.concatenate([[0.0], np.cumsum(0.5 * (_a[1:] + _a[:-1]) * np.diff(_g))])


def kappa(A, name):
    # tau with A(tau) <= 1/2, tau <= 1
    lo, hi = 0.0, 1.0
    if A(np.array([1.0]))[0] <= 0.5:
        tau = 1.0
    else:
        for _ in range(80):
            mid = 0.5 * (lo + hi)
            if A(np.array([mid]))[0] <= 0.5:
                lo = mid
            else:
                hi = mid
        tau = lo
    if name == "lin":
        return tau, 1.0 / tau
    u = np.exp(np.linspace(np.log(tau), np.log(1e9), 400001))
    f = A(u) * u ** -3
    val = np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(u))
    # tail: A(u) <= 2 u^2/(1+log u)^2 * (1+o(1)); int du/(u (1+log u)^2) = 1/(1+log U)
    val += 2.5 / (1 + np.log(1e9))
    return tau, val


def lux(A, vals, name):
    # Luxemburg norm of a vector on a uniform probability space (rows = cubes)
    if name == "lin":
        return vals.mean(axis=1)
    out = np.zeros(vals.shape[0])
    pos = vals.max(axis=1) > 0
    v = vals[pos]
    lo = np.full(v.shape[0], 1e-12) * v.max(axis=1)
    hi = 10 * v.max(axis=1)
    for _ in range(70):
        mid = np.sqrt(lo * hi)
        m = A(v / mid[:, None]).mean(axis=1)
        good = m <= 1
        hi = np.where(good, mid, hi)
        lo = np.where(good, lo, mid)
    out[pos] = hi
    return out


def lemma1(depth, A, name, kind, lam_kind):
    M = 2 ** depth
    h = 1.0 / M
    s = np.exp(rng.normal(size=M) * rng.choice([0.5, 2.0, 5.0]))
    if kind in ("sparse", "singular"):
        s *= rng.random(M) < 0.2
    if kind == "singular":
        s *= 0.0
    if kind == "cascade" or kind == "singular":
        w = np.ones(1)
        for _ in range(depth):
            q = rng.beta(0.3, 0.3, size=w.size)
            w = np.stack([w * 2 * q, w * 2 * (1 - q)], axis=1).ravel()
        if kind == "cascade":
            s = w
        else:
            sing = w * h * np.exp(rng.normal() * 5)
    if kind != "singular":
        sing = np.where(rng.random(M) < 0.05, np.exp(rng.normal(size=M) * 3) * h, 0.0)
    s = s * np.exp(rng.normal() * 5)
    mass = s * h + sing
    G = np.zeros((M, M))
    # Carleson sequence
    lam = []
    for g in range(depth + 1):
        n = 2 ** g
        if lam_kind == "all":
            w = np.ones(n)
        elif lam_kind == "random":
            w = rng.random(n) ** 8
        else:  # chain towards the heaviest cell
            c = int(np.argmax(mass)) >> (depth - g)
            w = np.zeros(n)
            w[c] = 1.0
        lam.append(w / n)
    # Carleson constant
    acc = lam[depth].copy()
    Lam = np.max(acc * M)
    for g in range(depth - 1, -1, -1):
        acc = lam[g] + acc.reshape(-1, 2).sum(axis=1)
        Lam = max(Lam, np.max(acc * 2 ** g))
    for g in range(depth + 1):
        n = 2 ** g
        cells = M // n
        sm = mass.reshape(n, cells).sum(axis=1)
        av = sm * n
        nor = lux(A, np.sqrt(s).reshape(n, cells), name)
        for i in range(n):
            if sm[i] <= 0 or lam[g][i] == 0:
                continue
            inv = max(1.0 / psi(av[i]), nor[i] ** 2 / av[i])
            a = lam[g][i] / Lam * av[i] * inv
            r = np.sqrt(mass[i * cells:(i + 1) * cells])
            G[i * cells:(i + 1) * cells, i * cells:(i + 1) * cells] += a / sm[i] ** 2 * np.outer(r, r)
    return np.linalg.eigvalsh(G)[-1]


print("Test 1: Lemma 1, largest value of the quadratic form / (Lambda ||h||^2) and the bound")
Sp = S_psi()
for A, name in ((A_lin, "lin"), (A_log, "log")):
    tau, kap = kappa(A, name)
    bound = 8 * Sp + 16 * kap
    worst = 0.0
    for kind in ("generic", "sparse", "singular", "cascade"):
        for lk in ("all", "random", "chain"):
            for _ in range(6):
                worst = max(worst, lemma1(7, A, name, kind, lk))
    print(f"  A={name}: tau={tau:.3f} kappa={kap:.3f} S_psi={Sp:.3f}  worst={worst:.3f}  bound={bound:.1f}")


# ---------------------------------------------------------------- Theorem 1 for n=1, K=1/(x-y), atoms
def D_atoms(x, m, y, w, p=1.5):
    # sup over intervals of the product of the two beta's (purely atomic measures);
    # for a given set of atoms the length is taken minimal (tpsi(t) is monotone up to a constant)
    z = np.concatenate([x, y])
    mm = np.concatenate([m, np.zeros_like(w)])
    ww = np.concatenate([np.zeros_like(m), w])
    o = np.argsort(z)
    z, mm, ww = z[o], mm[o], ww[o]
    cm = np.concatenate([[0], np.cumsum(mm)])
    cw = np.concatenate([[0], np.cumsum(ww)])
    best = 0.0
    N = z.size
    for i in range(N - 1):
        L = z[i + 1:] - z[i]
        a = (cm[i + 2:] - cm[i]) / L
        b = (cw[i + 2:] - cw[i]) / L
        ok = (a > 0) & (b > 0)
        if ok.any():
            best = max(best, np.max(a[ok] * psi(a[ok], p) * b[ok] * psi(b[ok], p)))
    return best


def norm_T(x, m, y, w, delta=0.0):
    d = y[:, None] - x[None, :]
    K = np.where(np.abs(d) > delta, 1.0 / np.where(d == 0, 1, d), 0.0)
    return np.linalg.norm(np.sqrt(w)[:, None] * K * np.sqrt(m)[None, :], 2)


print("Test 2: ||T_mu||/D^{1/2} for the Hilbert kernel and atomic measures")
for N in (50, 100, 200, 400):
    x = 2.0 * np.arange(N)
    y = x + 1
    one = np.ones(N)
    r1 = norm_T(x, one, y, one) / np.sqrt(D_atoms(x, one, y, one))
    worst = 0.0
    for _ in range(8):
        xx = np.sort(rng.random(N))
        yy = np.sort(rng.random(N))
        mx = np.exp(rng.normal(size=N) * 2) / N
        wy = np.exp(rng.normal(size=N) * 2) / N
        worst = max(worst, norm_T(xx, mx, yy, wy) / np.sqrt(D_atoms(xx, mx, yy, wy)))
    k = np.arange(-N // 2, N // 2 + 1)
    # mu = delta_0, nu = sum 4^k (1+|k|)^{-3} delta_{2^k}: both measures singular, D stays bounded
    xk = np.array([0.0])
    k2 = k[np.abs(k) <= 200]
    yk = 2.0 ** k2
    wk = 4.0 ** k2 / (1.0 + np.abs(k2)) ** 3
    r3 = norm_T(xk, np.ones(1), yk, wk) / np.sqrt(D_atoms(xk, np.ones(1), yk, wk))
    print(f"  N={N:4d}  lattice {r1:.3f}   random (worst of 8) {worst:.3f}   one atom, dyadic nu {r3:.3f}")

# ---------------------------------------------------------------- Theorem 2 (iv), finite measures, n=1
print("Test 3: finite measures of Section 7.4, n=1: sup of <mu>_Q and <nu>_Q over Q that meet both")
for KK in (4, 8, 12, 16):
    X, m, Y, w = [], [], [], []
    hs = 0.0
    for kk in range(1, KK + 1):
        Nk = 2 * kk
        hk = 2.0 ** (-kk - 1) / Nk
        for j in range(Nk):
            (X if j % 2 == 0 else Y).append(2.0 ** (-kk) + j * hk)
            (m if j % 2 == 0 else w).append(hk)
    X, m, Y, w = map(np.array, (X, m, Y, w))
    z = np.concatenate([X, Y]); mm = np.concatenate([m, 0 * w]); ww = np.concatenate([0 * m, w])
    o = np.argsort(z); z, mm, ww = z[o], mm[o], ww[o]
    cm = np.concatenate([[0], np.cumsum(mm)]); cw = np.concatenate([[0], np.cumsum(ww)])
    b1 = b2 = 0.0
    for i in range(z.size - 1):
        L = z[i + 1:] - z[i]
        a = (cm[i + 2:] - cm[i]) / L; b = (cw[i + 2:] - cw[i]) / L
        ok = (a > 0) & (b > 0)
        if ok.any():
            b1 = max(b1, a[ok].max()); b2 = max(b2, b[ok].max())
    dist = np.abs(Y[:, None] - X[None, :])
    hs = np.sum(w[:, None] * m[None, :] / dist ** 2)
    print(f"  blocks={KK:2d}  total mass={m.sum()+w.sum():.4f}  sup<mu>={b1:.3f} sup<nu>={b2:.3f}  Hilbert-Schmidt sum={hs:.2f}")

# ---------------------------------------------------------------- Theorem 3 (iii), n=1
print("Test 4: Theorem 3 (iii), n=1: sup over intervals containing 0 of the product, and partial integrals")
u = np.linspace(-60, 60, 2_000_001)            # u = log r
dens = np.exp(2 * u) / (1 + np.abs(u))          # v(r) dr = r/(1+|log r|) dr = e^{2u}/(1+|u|) du
cum = np.concatenate([[0], np.cumsum(0.5 * (dens[1:] + dens[:-1]) * np.diff(u))])
g = np.exp(-2 * u) * (1 + np.abs(u)) * 2 * cum  # |Q|^{-2} psi_1(1/|Q|) nu([-r,r)) up to the factor 4 and log 2 terms
print(f"  sup of |Q|^-2 psi_1(1/|Q|) nu(Q) (up to constants) = {g[1000:].max():.3f}")
for U in (10, 100, 1000, 10000):
    print(f"  int over e^-{U}<|x|<e^{U} of |x|^-2 dnu = {4*np.log1p(U):.3f}")
