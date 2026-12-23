# Curated by Paata Ivanisvili
# Hostile audit A of constructor_A.md (N032). Theorem 6 (one lattice, arbitrary measure) as an algorithm, for martingale transforms
# with random signs on a dyadic tree with a strongly non-doubling measure (splitting ratios down to 1e-5).
# Tested: Lemma M (stopping rule, parent device), exact gauge of the convex bodies by linear programming, Lemma J, Lemma K (shell estimate).
# Run: nice -n 10 python3 check_martingale.py
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(11)
L = 7
n = 2 ** L


def measure():
    mu = np.ones(1)
    for _ in range(L):
        p = np.where(rng.random(len(mu)) < 0.5, 10.0 ** (-5 * rng.random(len(mu))), 0.5)
        flip = rng.random(len(mu)) < 0.5
        p = np.where(flip, p, 1 - p)
        mu = np.stack([mu * p, mu * (1 - p)], axis=1).ravel()
    return mu


def avg(u, mu, a, w):
    m = mu[a:a + w]
    return (m[:, None] * u[a:a + w]).sum(axis=0) / m.sum()


def transform(u, mu, eps, a0, w0):
    """T u on the cube [a0, a0+w0): sum over Q in D(root) of eps_Q (E_children - E_Q) u, plus eps_root <u>_root."""
    out = np.tile(eps[(0, n)] * avg(u, mu, 0, n), (w0, 1))
    a, w = 0, n
    while w > w0:                                    # cubes above [a0, a0+w0)
        h = w // 2
        b = a if a0 < a + h else a + h
        out += eps[(a, w)] * (avg(u, mu, b, h) - avg(u, mu, a, w))
        a, w = b, h
    st = [(a0, w0)]
    while st:
        a, w = st.pop()
        if w == 1:
            continue
        h = w // 2
        m = avg(u, mu, a, w)
        for b in (a, a + h):
            out[b - a0:b - a0 + h] += eps[(a, w)] * (avg(u, mu, b, h) - m)
            st.append((b, h))
    return out


def lewis(u0, wt, iters=600):
    k = u0.shape[1]
    A = np.eye(k)
    for _ in range(iters):
        u = u0 @ A.T
        r = np.linalg.norm(u, axis=1)
        w = np.where(r > 0, wt / np.where(r > 0, r, 1), 0)
        ev, U = np.linalg.eigh((u.T * w) @ u)
        A = (U * ev ** -0.5) @ U.T @ A
    return A


def gauge(F, wt, v):
    N, d = F.shape
    if np.abs(v).max() < 1e-11:
        return 0.0
    c = np.zeros(N + 1); c[-1] = 1
    # variables psi_i = wt_i phi_i, |psi_i| <= t wt_i
    A = np.hstack([np.vstack([np.eye(N), -np.eye(N)]), -np.concatenate([wt, wt])[:, None]])
    sc = np.abs(F).max()
    res = linprog(c, A_ub=A, b_ub=np.zeros(2 * N), A_eq=np.hstack([F.T / sc, np.zeros((d, 1))]), b_eq=v / sc,
                  bounds=[(None, None)] * N + [(0, None)], method="highs")
    return res.fun if res.status == 0 else np.nan


stats = {}
for d in (1, 2, 4):
    worst = [0.0, 0.0, 0.0, 0]
    for trial in range(6):
        mu = measure()
        eps = {}
        for k in range(L + 1):
            w = 2 ** k
            for a in range(0, n, w):
                eps[(a, w)] = rng.choice([-1.0, 1.0])
        f = rng.normal(size=(n, d)) * np.exp(3 * rng.normal(size=(n, 1)))
        if trial % 2:
            f *= (rng.random((n, 1)) < 0.3)
        st = [(0, n)]
        while st:
            s, l = st.pop()
            F, wt = f[s:s + l], mu[s:s + l] / mu[s:s + l].sum()
            rank = np.linalg.matrix_rank(F * np.sqrt(wt)[:, None], tol=1e-12)
            if rank == 0:
                continue
            worst[3] += 1
            Us = np.linalg.svd(F * np.sqrt(wt)[:, None], full_matrices=False)[2][:rank]
            u0 = F @ Us.T
            A = lewis(u0, wt)
            uP = np.zeros((n, rank)); uP[s:s + l] = u0 @ A.T
            uP[np.linalg.norm(uP, axis=1) < 1e-13] = 0
            fP = np.zeros((n, d)); fP[s:s + l] = F
            val = np.linalg.norm(transform(uP, mu, eps, s, l), axis=1)
            M, Mx = np.zeros(l), np.zeros(l)
            w = l
            while w >= 1:
                for a in range(s, s + l, w):
                    uu = uP.copy(); uu[a:a + w] = 0
                    M[a - s:a - s + w] = np.maximum(M[a - s:a - s + w], np.linalg.norm(transform(uu, mu, eps, a, w), axis=1).max())
                    Mx[a - s:a - s + w] = np.maximum(Mx[a - s:a - s + w], avg(np.linalg.norm(uP, axis=1)[:, None], mu, a, w)[0])
                w //= 2
            big = Mx > 12 * rank
            assert wt[big].sum() <= 1 / 12 + 1e-9
            both = np.maximum(val, M)
            order = np.argsort(-both)
            cum = 0.0
            tau = both[order[0]]
            for i in order:                                 # smallest tau with mu{both > tau} <= mu(P)/6
                if cum + wt[i] > 1 / 6:
                    tau = both[i]
                    break
                cum += wt[i]
            else:
                tau = 0.0
            E = big | (both > tau * (1 + 1e-12))
            assert wt[E].sum() <= 0.25 + 1e-9
            ch, sk = [], [(0, l, None)]
            while sk:
                a, w, par = sk.pop()
                if wt[a:a + w][E[a:a + w]].sum() > 0.5 * wt[a:a + w].sum():
                    ch.append((a, w, par))
                elif w > 1:
                    sk += [(a, w // 2, (a, w)), (a + w // 2, w // 2, (a, w))]
            assert all(p is not None for _, _, p in ch)
            assert sum(wt[a:a + w].sum() for a, w, _ in ch) <= 0.5 + 1e-9
            R = transform(fP, mu, eps, s, l)
            shell = 0.0
            cov = np.zeros(l, bool)
            for a, w, (pa, pw) in ch:
                cov[a:a + w] = True
                assert not E[pa:pa + pw].all()              # the parent contains a good point
                ff = fP.copy(); ff[s + a:s + a + w] = 0
                R[a:a + w] = transform(ff, mu, eps, s + a, w)
                uu = np.zeros_like(uP); uu[s + pa:s + pa + pw] = uP[s + pa:s + pa + pw]; uu[s + a:s + a + w] = 0
                z = np.linalg.norm(transform(uu, mu, eps, s + a, w), axis=1).max()
                pav = avg(np.linalg.norm(uP, axis=1)[:, None], mu, s + pa, pw)[0]
                assert pav <= 12 * rank * (1 + 1e-9)
                assert z <= 2 * pav * (1 + 1e-9) + 1e-12     # shell estimate for martingale transforms
                shell = max(shell, z)
            assert not np.any(E & ~cov)
            for x in (range(l) if l <= 12 else rng.choice(l, 12, replace=False)):
                t = gauge(F, wt, R[x])
                if np.isnan(t):
                    continue
                assert t <= (tau + shell) * (1 + 1e-5) + 1e-8, (t, tau, shell)
                if tau + shell > 0:
                    worst[1] = max(worst[1], t / (tau + shell))
            worst[0] = max(worst[0], tau / rank)
            worst[2] = max(worst[2], shell / rank)
            st += [(s + a, w) for a, w, _ in ch]
    stats[d] = worst
for d, w in stats.items():
    print(f"d={d}: max tau/n={w[0]:.3f}, max gauge/(tau+shell)={w[1]:.4f} (<=1), max shell/n={w[2]:.3f} (<=24), cubes={w[3]}")

# Lemma J: sum mu(Q0)/mu(R_i) <= 2 Lambda for Lambda-Carleson chains; extremal chain by greedy (smallest admissible measures)
r = 0.0
for lam in (1.0, 1.01, 1.5, 2.0, 2.5, 3.0, 7.3, 40.0):
    tot, m, s = 1.0, 1.0, 1.0
    if lam > 1:
        for _ in range(4000):
            m = max(m, tot / (lam - 1))
            tot += m
            assert tot <= lam * m * (1 + 1e-9)
            s += 1 / m
    r = max(r, s / (2 * lam))
print("Lemma J, greedy extremal chains: max ratio to 2*Lambda =", round(r, 4))
