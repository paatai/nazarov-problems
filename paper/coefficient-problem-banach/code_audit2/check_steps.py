# Curated by Paata Ivanisvili
# Numerical checks for the second paper audit of "The coefficient problem in general Banach spaces".
# Evidence only; the paper uses no computation. One process, about one minute.
import numpy as np
from math import log, exp, e, sqrt
rng = np.random.default_rng(20261222)

# 1. Lemma 2.1, both inequalities, real and complex.
phi = lambda t, y: np.maximum(t - abs(y), 0.0) ** 2
worst = [np.inf, np.inf]
for cplx in (0, 1):
    N = 10 ** 6
    x = rng.normal(size=N) + 1j * cplx * rng.normal(size=N)
    h = (rng.normal(size=N) + 1j * cplx * rng.normal(size=N)) * np.exp(rng.normal(size=N))
    t = np.abs(rng.normal(size=N)) * 2
    left = 0.5 * (phi(t, x + h) + phi(t, x - h))
    worst[0] = min(worst[0], (phi(t, x) + abs(h) ** 2 - left).min())
    m = abs(x) <= t
    worst[1] = min(worst[1], (phi(t, x) + abs(h) ** 2 - 2 * t * np.maximum(abs(h) - abs(x), 0) - left)[m].min())
print("1  Lemma 2.1: smallest slack", worst)

# 2. Section 2.4: constants, the least n with (2.8) (also n = 0), the estimate of R^n.
def constants(c, gamma):
    lam = 0.5
    while True:                       # c0 -> c, R -> 2/c0^2, theta -> 2
        c0 = c * (1 - lam * 0.2); R = 2 / c0 ** 2 * (1 + lam * 0.2); th = 2 - lam * 0.5
        if 2 * log(R) / log(th) <= gamma: break
        lam /= 2
    mu = R * (R * c0 ** 2 - 2)
    C1 = R ** 2 * c0 / mu; C2 = C1 * R / (R - 1)
    C3 = 2 / (2 - th) * (1 + log(1 + 2 * C2))
    return c0, R, th, mu, C1, C2, C3
bad = zero = tot = 0
for _ in range(3000):
    c = rng.uniform(0.05, 1); gamma = 2 + 4 * np.log2(1 / c) + 10 ** rng.uniform(-2, 1)
    c0, R, th, mu, C1, C2, C3 = constants(c, gamma)
    for a in np.exp(-0.5 - 10 ** rng.uniform(-6, 2.5, size=20)):
        n = 0
        while not (-th ** n < 2 * log(a) and log(C2) - th ** n * (1 - th / 2) <= log(a / 2)): n += 1
        L = 1 + log(1 / a); tot += 1; zero += n == 0
        ok = th ** n <= 2 * C3 * L * (1 + 1e-12) and n * log(R) <= gamma / 2 * log(2 * C3 * L) + 1e-9 and C3 >= 2
        bad += not ok
print("2  Section 2.4: cases", tot, " n = 0 in", zero, " violations", bad)
# In Step 1 a_j^2 <= 1/e = rho_0, so (2.8) fails for n = 0 and always n >= 1 (finding 2 of the report).

# 3. Section 3.1(a): A_j (ln e/A_j)^{-gamma/2} >= tau a_j.
s = np.inf
for _ in range(20000):
    gamma = rng.uniform(2, 30); a = np.exp(-10 ** rng.uniform(-4, 2, size=12)); Q = max(1.0, float(np.sum(a ** 2 * (1 - np.log(a)) ** gamma)))
    A = Q ** -0.5 * a * (1 - np.log(a)) ** (gamma / 2)
    tau = Q ** -0.5 * (1 + 0.5 * log(Q)) ** (-gamma / 2)
    s = min(s, (np.log(A) - gamma / 2 * np.log(1 - np.log(A)) - np.log(tau * a)).min())
print("3  Section 3.1(a): smallest logarithmic slack", s)

# 4. The whole proof of Theorem 1, Step 1, run in X = l^2_d with functionals of norm >= beta
#    (dual condition with c = beta: the mean of |sum eps_j b_j x_j|^2 is sum b_j^2 |x_j|^2).
def run(m, d, gamma_extra, real, q):    # q <= 1: a constant c smaller than the true one gives the adversary more freedom
    G = rng.normal(size=(m, d)) + (0 if real else 1j * rng.normal(size=(m, d)))
    G /= np.linalg.norm(G, axis=1)[:, None] * np.exp(rng.uniform(0, .3, size=m))[:, None]
    G /= np.linalg.norm(G, 2)
    c = np.linalg.norm(G, axis=1).min() * q; gamma = 2 + 4 * np.log2(1 / c) + gamma_extra
    c0, R, th, mu, C1, C2, C3 = constants(c, gamma)
    a = np.exp(-rng.uniform(0, rng.choice([.1, 3, 12]), size=m)); a *= exp(-.5) / np.linalg.norm(a)
    z = a * rng.normal(size=m) * np.exp(rng.normal(size=m)) * (rng.random(m) < .7)
    F = np.zeros(d, dtype=complex); kappa = 0.5 * (2 * C3) ** (-gamma / 2)
    u = lambda F: z + G @ F
    errs = 0; steps = 0; n = 0; tail = 0.0
    while exp(-th ** n) >= a.min() ** 2 / 4 and n < 40:
        al = R ** (-n - 1) * a; rho = R ** (-2 * n - 2) * exp(-th ** (n + 1)); F0 = F.copy()
        D = lambda F: np.sum(np.maximum(R * al - abs(u(F)), 0) ** 2)
        while True:
            B = abs(u(F)) < al; w = np.sum(al[B] ** 2)
            if w <= rho: break
            b = np.where(B, al, 0) / sqrt(w)
            # adversary: among the f with sum b_j |x_j(f)| >= c0 that come from small sets of indices and
            # random signs, take one for which the bad set stays as large as possible
            cand = []; idx = np.flatnonzero(b > 0); p = 1
            for _ in range(4000):
                S = rng.choice(idx, size=min(p, idx.size), replace=False); bb = np.zeros(m); bb[S] = b[S]
                v = (rng.choice([-1., 1.], size=m) * bb) @ G.conj(); nv = np.linalg.norm(v)
                if nv > 0 and np.sum(b * abs(G @ v)) >= c0 * nv: cand.append(v / nv)
                if len(cand) >= 12: break
                p = p % idx.size + 1
            assert cand
            def badness(f):
                h = R * c0 * sqrt(w) * f; G1 = F + h if D(F + h) <= D(F - h) else F - h
                return np.sum(al[abs(u(G1)) < al] ** 2)
            f = max(cand, key=badness)
            h = R * c0 * sqrt(w) * f; D0 = D(F)
            Fp, Fm = F + h, F - h
            F = Fp if D(Fp) <= D(Fm) else Fm
            errs += D(F) > D0 - mu * w + 1e-12 * D0; steps += 1
        errs += np.linalg.norm(F - F0) > C1 * R ** (-n) * exp(-th ** n * (1 - th / 2)) * (1 + 1e-9)
        n += 1
        errs += np.sum(a[abs(u(F)) < R ** (-n) * a] ** 2) > exp(-th ** n)
    errs += np.linalg.norm(F) > C2
    errs += np.any(abs(u(F)) < kappa * a * (1 - np.log(a)) ** (-gamma / 2))
    return errs, steps, n
tot = [0, 0, 0]
for k in range(60):
    r = run(rng.integers(3, 80), rng.integers(1, 80), 10 ** rng.uniform(-1, .7), bool(k % 2), rng.uniform(.3, 1))
    tot = [tot[0] + r[0], tot[1] + r[1], max(tot[2], r[2])]
print("4  proof of Theorem 1 as a program: violations", tot[0], " steps", tot[1], " largest n", tot[2])

# 5. Theorem 6 with shifts (optional part of the report): Y = l^1_n over C, k = 1/2. The proof uses only
#    that Psi does not increase if one zeta_j is changed, so coordinate ascent is enough.
s = np.inf; nb = 0
for _ in range(200):
    n, m = rng.integers(2, 12), rng.integers(1, 15)
    U = rng.normal(size=(m, n)) + 1j * rng.normal(size=(m, n)); U /= m * sqrt(n)
    al = np.abs(rng.normal(size=m)); al /= np.linalg.norm(al)
    sh = (rng.normal(size=m) + 1j * rng.normal(size=m)) * rng.choice([0, .01, .1, 1]) * np.abs(U).sum(1)
    ze = np.exp(2j * np.pi * rng.random(m))
    for sweep in range(400):
        mv = 0
        for j in range(m):
            y0 = (ze * al) @ U - ze[j] * al[j] * U[j]
            g = np.exp(2j * np.pi * np.arange(256) / 256); g = np.append(g, ze[j])
            val = 0.5 * np.abs(y0[None, :] + g[:, None] * al[j] * U[j][None, :]).sum(1) ** 2 + (g * al[j] * sh[j]).real
            i = val.argmax()
            if val[i] > val[-1] + 1e-15: ze[j] = g[i]; mv = 1
        if not mv: break
    y = (ze * al) @ U; ny = np.abs(y).sum(); ph = ny * np.conj(y) / np.abs(y)
    left = np.abs(U @ ph + sh); right = 0.25 * al * np.abs(U).sum(1) ** 2
    s = min(s, (left / right).min()); nb += np.sum(left < right * (1 - 1e-3))
print("5  Theorem 6 with shifts, l^1_n: smallest ratio", s, " violations", nb)

# 6. Proposition 7(ii): if |u_n| < |t| and 1/2 <= |t| <= n, some |x_{n,l}| is below n/r_n.
bad = 0
for n in range(1, 9):
    r = 2 ** (n + 4) * n * n
    for _ in range(2000):
        t = rng.uniform(.5, max(n, .5)) * rng.choice([-1, 1]); u = rng.uniform(-1, 1) * abs(t) * .999999
        if abs(t) > n: continue
        l = round(-u * r / t); bad += not (abs(l) <= r and abs(l * t / r + u) < n / r)
print("6  Proposition 7: violations", bad)

# 7. Example in Section 6 of the report (loss in one stage; X = l^2 of a finite tree): Bessel's inequality,
#    norms >= beta, and the forcing step: for 1/(2 beta) <= |t| < K some child has |z_j + xi_j t| <= 1/2.
for R in (1.0, 1.5, 3.0):
    beta = (2 + 8 * R ** 3) ** -0.5; K = 40.0; q = (R + .5) / (R - .5)
    I = 0
    while q ** (I + 1) < 2 * beta * K: I += 1
    xi = 2 * beta * (R - .5) * q ** -np.arange(I + 1.)
    nodes = [(-1, 0.0, 0.0)]; level = [0]
    for depth in range(2):
        new = []
        for p in level:
            for i in range(I + 1):
                for sg in (1, -1): nodes.append((p, xi[i], -sg * R)); new.append(len(nodes) - 1)
        level = new
        if len(nodes) > 3000: break
    m = len(nodes); A = np.zeros((m, m))
    for j, (p, x, z) in enumerate(nodes):
        A[j, j] = beta
        if p >= 0: A[j, p] = x
    t = np.concatenate([np.exp(np.linspace(log(1 / (2 * beta)), log(K * .999999), 20001)) * s for s in (1, -1)])
    d = np.min([np.minimum(abs(-R + x * t), abs(R + x * t)) for x in xi], axis=0).max()
    print("7  R =", R, " nodes", m, " |A| =", round(np.linalg.norm(A, 2), 4), " min row norm / beta", round(np.linalg.norm(A, axis=1).min() / beta, 4), " largest min_j |z_j+xi_j t|", round(d, 6))
