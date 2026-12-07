"""Hostile audit, W001-Q6: numerical tests of C1, T2, P9 (and of the tools behind P9, P10, E) on extremal-looking examples.
Evidence only.  Ratio R(P,x) = sup_I|P| / |P|^*(x) (decreasing rearrangement): this is sup_I|P|/sup_{I\\E}|P| for the worst E
of measure x (E = top superlevel set), computed on a grid.  Worst P for a frequency set: alternating search
(E := worst set for current P; then SOCP max Re P(t*) s.t. |P|<=1 on grid minus E), each step not decreasing R.
"""
import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np
import cvxpy as cp

rng = np.random.default_rng(20261207)
L = lambda e: np.log((1 + np.sqrt(e)) / (1 - np.sqrt(e)))
out = []


def pr(*a):
    s = " ".join(str(v) for v in a)
    print(s); out.append(s); sys.stdout.flush()


def best_ratio(absP, x):
    k = max(1, int(round(x * len(absP))))
    srt = np.sort(absP)[::-1]
    return srt[0] / srt[k]


def c1_bound(n, Lam, x):
    u = max(np.sqrt(x), (Lam * x / (n - 1)) ** (1 / 3))
    return u, (7.2 * u * (n - 1) if u <= 0.5 else np.nan)


def cheb_complex(m, z):
    a, b = np.ones_like(z), z.copy()
    if m == 0:
        return a
    for _ in range(m - 1):
        a, b = b, 2 * z * b - a
    return b


# ---------------- Part A: Chebyshev approximants (T2 lower bound is attained; C1/T2 upper bounds) -------------
pr("== Part A: P = T_{n-1}(2u_eps(t)/(1-x0)-1), u_eps=(e^{i eps t}-1)/(i eps); frequencies k*eps, spread (n-1)eps")
pr("n  x  eps | log R/(n-1)  log T_{n-1}((1+x)/(1-x))/(n-1)  L(x) | T2 upper(kappa=eps)  C1: 7.2u")
t = np.linspace(0, 1, 200001)
for n in (4, 8, 16, 32):
    for x in (0.001, 0.01, 0.04):
        for eps in (0.01, 0.25):
            u_eps = (np.exp(1j * eps * t) - 1) / (1j * eps)
            P = cheb_complex(n - 1, 2 * u_eps / (1 - x) - 1)
            R = best_ratio(np.abs(P), x)
            y = (1 + x) / (1 - x)
            Tn = np.cosh((n - 1) * np.arccosh(y))
            t2 = (1 + np.sqrt(eps) / (2 * np.pi)) * L(x) + 6.32 * np.sqrt(eps) + 1.17 * eps
            u, c1 = c1_bound(n, (n - 1) * eps, x)
            pr(f"{n:2d} {x:.3f} {eps:.2f} | {np.log(R)/(n-1):.4f}  {np.log(Tn)/(n-1):.4f}  {L(x):.4f} | {t2:.4f}  {c1/(n-1):.4f}")


# ---------------- alternating SOCP worst-case search ----------------
def worst_case(freqs, x, N, starts=4, iters=12, seed=0):
    tt = (np.arange(N) + 0.5) / N
    Phi = np.exp(1j * np.outer(tt, freqs))
    Q, _ = np.linalg.qr(Phi)                     # same span, orthonormal on the grid
    k = max(1, int(round(x * N)))
    best = (1.0, None)
    r = np.random.default_rng(seed)
    for s in range(starts):
        if s == 0:
            E = np.zeros(N, bool); E[-k:] = True; istar = N - 1
        elif s == 1:
            E = np.zeros(N, bool); E[:k] = True; istar = 0
        else:
            c0 = r.normal(size=Q.shape[1]) + 1j * r.normal(size=Q.shape[1])
            a = np.abs(Q @ c0); order = np.argsort(-a); E = np.zeros(N, bool); E[order[:k]] = True; istar = order[0]
        last = 0
        for it in range(iters):
            c = cp.Variable(Q.shape[1], complex=True)
            prob = cp.Problem(cp.Maximize(cp.real(Q[istar] @ c)), [cp.abs(Q[~E] @ c) <= 1])
            try:
                prob.solve(solver=cp.CLARABEL)
            except Exception:
                break
            if c.value is None:
                break
            a = np.abs(Q @ c.value)
            R = best_ratio(a, x)
            if R > best[0]:
                best = (R, a)
            order = np.argsort(-a); E = np.zeros(N, bool); E[order[:k]] = True; istar = order[0]
            if R < last * (1 + 1e-6):
                break
            last = R
    return best[0]


# ---------------- Part B: C1 on worst-case sums with spread K(n-1) ----------------
pr("\n== Part B: worst P (alternating SOCP) for given frequencies; C1 bound 7.2u(n-1)")
pr("family n K x | log R/(n-1)   L(x)   7.2u   (log R)/(7.2u(n-1))")
for fam in ("equi", "rand"):
    for n in (6, 10):
        for K in (1.0, 4.0, 16.0):
            for x in (0.005, 0.02):
                Lam = K * (n - 1)
                if fam == "equi":
                    fr = np.linspace(0, Lam, n)
                else:
                    fr = np.sort(np.concatenate([[0, Lam], rng.uniform(0, Lam, n - 2)]))
                N = int(max(4000, 40 * Lam))
                R = worst_case(fr, x, N, seed=n * 100 + int(K))
                u, c1 = c1_bound(n, Lam, x)
                pr(f"{fam} {n:2d} {K:5.1f} {x:.3f} | {np.log(R)/(n-1):.4f}  {L(x):.4f}  {7.2*u:.4f}  "
                   f"{(np.log(R)/c1 if np.isfinite(c1) else float('nan')):.3f}")

# ---------------- Part C: P9-type lattice clusters ----------------
pr("\n== Part C: P9 lattice clusters, s0=2: frequencies jD and jD+lam_j (lam_j in [0.3,1] random), j<m")
pr("m D x | n  log R/(n-1)   L(x)   B9 main term 7.2(2pi(kappa+1)sqrt x)^(1/3) [kappa=(m-1)/(n-1)]")
for m in (3, 5):
    for D in (40.0, 200.0):
        for x in (0.005, 0.02):
            lam = rng.uniform(0.3, 1.0, m)
            fr = np.sort(np.concatenate([np.arange(m) * D, np.arange(m) * D + lam]))
            n = len(fr)
            N = int(max(6000, 25 * fr[-1]))
            R = worst_case(fr, x, N, starts=3, iters=10, seed=m * 7 + int(D))
            kap = (m - 1) / (n - 1)
            b9 = 7.2 * (2 * np.pi * (kap + 1) * np.sqrt(x)) ** (1 / 3)
            pr(f"{m} {D:6.1f} {x:.3f} | {n:2d} {np.log(R)/(n-1):.4f}  {L(x):.4f}  {b9:.4f}")

# ---------------- Part D: tools of P10 (Montgomery-Vaughan) and E (Erdelyi's (N)) ----------------
pr("\n== Part D1: MV mean value with T=15pi/gamma (gamma=1): eigenvalues of (1/T)int_0^T e^{i(w_g-w_h)t} dt in [0.8,1.2]?")
pr("== and generalized Hilbert: ||[1/(w_g-w_h)]_{g!=h}||_op <= 3pi/2 = 4.712 (gamma=1)")
for k in (5, 20, 60):
    worst_lo, worst_hi, worst_h = 9, 0, 0
    for trial in range(30):
        if trial == 0:
            w = np.arange(k, dtype=float)
        else:
            w = np.cumsum(np.concatenate([[0], 1 + rng.exponential(0.3 if trial % 2 else 3.0, k - 1)]))
        d = w[:, None] - w[None, :]
        T = 15 * np.pi
        with np.errstate(divide="ignore", invalid="ignore"):
            G = np.where(d == 0, 1.0, (np.exp(1j * d * T) - 1) / (1j * d * T))
            Kh = np.where(d == 0, 0.0, 1.0 / d)
        ev = np.linalg.eigvalsh((G + G.conj().T) / 2)
        worst_lo, worst_hi = min(worst_lo, ev.min()), max(worst_hi, ev.max())
        worst_h = max(worst_h, np.linalg.norm(Kh, 2))
    pr(f"k={k:3d}: min eig {worst_lo:.4f}, max eig {worst_hi:.4f}, max ||K|| {worst_h:.4f}")

pr("\n== Part D2: Erdelyi (N): max_t sup_f |f(t)|/||f||_{L2[0,1]} vs pi k/2 (and vs k)")
for k in (2, 3, 5, 7):
    worst = 0
    for trial in range(40):
        if trial == 0:
            fr = 0.3 * np.arange(k)
        else:
            fr = np.sort(rng.uniform(0, rng.choice([2.0, 10.0, 60.0]), k))
            if np.min(np.diff(fr)) < 0.3:
                continue
        d = fr[None, :] - fr[:, None]
        with np.errstate(divide="ignore", invalid="ignore"):
            G = np.where(d == 0, 1.0, (np.exp(1j * d) - 1) / (1j * d))
        Gi = np.linalg.inv(G)
        ts = np.linspace(0, 1, 401)
        W = np.exp(1j * np.outer(ts, fr))
        vals = np.real(np.einsum("ta,ab,tb->t", W, Gi, W.conj()))
        worst = max(worst, np.sqrt(vals.max()))
    pr(f"k={k}: max ratio {worst:.4f}   k={k}   pi k/2={np.pi*k/2:.4f}")

# ---------------- Part E: P9 period-Parseval algebra on random lattice clusters ----------------
pr("\n== Part E: P9 period Parseval: ||Delta||^2_{L2(W)} <= (4/3)T^3||beta||^2 and |int_W|P|^2 - T||h(a)||^2| <= 2.31T^2||h(a)|| ||beta|| + 1.34T^3||beta||^2")
worst1 = worst2 = 0
for trial in range(200):
    m = rng.integers(2, 12); D = rng.choice([7.0, 30.0, 150.0]); lam = rng.uniform(0, 1, (m, 2)); lam[:, 0] = 0
    coef = rng.normal(size=(m, 2)) + 1j * rng.normal(size=(m, 2))
    if trial % 3 == 0:
        coef[:, 1] = -coef[:, 0] * rng.uniform(0.9, 1.1, m)       # near-cancelling slow parts (large beta/h)
    T = 2 * np.pi / D; a = rng.uniform(0, 1 - T)
    s = np.linspace(a, a + T, 4001)
    h = coef[:, :1] * np.exp(1j * lam[:, :1] * s) + coef[:, 1:] * np.exp(1j * lam[:, 1:] * s)
    ha = h[:, 0]
    sI = np.linspace(0, 1, 4001)
    dh = 1j * lam[:, 1:] * coef[:, 1:] * np.exp(1j * lam[:, 1:] * sI)
    beta = np.abs(dh).max(axis=1)
    ph = np.exp(1j * np.outer(np.arange(m) * D, s))
    P = (ph * h).sum(0); F = (ph * ha[:, None]).sum(0); Dl = P - F
    intg = lambda f: np.trapezoid(f, s)
    nb2 = (beta ** 2).sum(); nha = np.sqrt((np.abs(ha) ** 2).sum())
    r1 = intg(np.abs(Dl) ** 2) / ((4 / 3) * T ** 3 * nb2)
    r2 = abs(intg(np.abs(P) ** 2) - T * nha ** 2) / (2.31 * T ** 2 * nha * np.sqrt(nb2) + 1.34 * T ** 3 * nb2)
    worst1, worst2 = max(worst1, r1), max(worst2, r2)
pr(f"max ||Delta||^2 / ((4/3)T^3||beta||^2) = {worst1:.4f};  max deviation / bound = {worst2:.4f}  (both must be <= 1)")

open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "extremal_out.txt"), "w").write("\n".join(out) + "\n")
