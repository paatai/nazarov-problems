# Curated by Paata Ivanisvili
# Audit of zygmund-exponent-7/C/constructor_C.md: numerical tests of Lemma 3, Lemma 4(ii), Lemma 5, the volume sampling step (c) and the final arithmetic.
import numpy as np, math, itertools
rng = np.random.default_rng(1)

def lemma3(trials=60):
    worst_mu, worst_frac, worst_c = 1, 1, 0
    for _ in range(trials):
        D = int(rng.integers(1, 9)); m = int(rng.integers(0, 6)); L = max(1, math.ceil(8 * D / (m + 1)) - 1)
        lam = rng.normal(size=D) * rng.choice([0.01, 1, 30]); s = rng.uniform(0, 1, size=L + 1); tau = rng.uniform(0.001, 0.2)
        # translations act diagonally: rows = lambda, columns = (l, j)
        A = np.array([[np.exp(1j * x * (sl + j * tau)) for sl in s for j in range(m + 1)] for x in lam])
        U, S, Vh = np.linalg.svd(A); r = int((S > 1e-12 * S[0]).sum()); N = Vh[r:].conj().T; Pi = N @ N.conj().T
        good = 0
        for l in range(L + 1):
            B = Pi[l * (m + 1):(l + 1) * (m + 1), l * (m + 1):(l + 1) * (m + 1)]
            if np.trace(B).real >= (m + 1) / 2:
                good += 1; w, v = np.linalg.eigh(B); mu = w[-1]; worst_mu = min(worst_mu, mu)
                e = np.zeros(Pi.shape[0], complex); e[l * (m + 1):(l + 1) * (m + 1)] = v[:, -1]; xi = Pi @ e
                rest = np.delete(xi, range(l * (m + 1), (l + 1) * (m + 1))) / mu; worst_c = max(worst_c, float((abs(rest) ** 2).sum()))
                assert abs(A @ xi).max() < 1e-8
        worst_frac = min(worst_frac, good / (L + 1))
    return worst_mu, worst_frac, worst_c

def lemma5(trials=4000):
    # maximise |u_j| / M over u with the constraints: linear problem; we test random recurrences with exact extremal growth by least constraint propagation
    worst = -1e9
    for _ in range(trials):
        m = int(rng.integers(1, 6)); N = int(rng.integers(8 * m, 8 * m + 80))
        mode = rng.random()
        if mode < .4: a = rng.normal(size=m + 1) + 1j * rng.normal(size=m + 1)
        elif mode < .8:
            z = np.exp(2j * np.pi * rng.random()) * (1 + rng.normal(size=m) * 0.05); a = np.poly(z)[::-1]
        else: a = np.poly(np.ones(m))[::-1].astype(complex)
        a = a / np.linalg.norm(a)
        # unknown middle block u_{4m..N-4m}; |Q(S)u| <= 1, ends |u| <= 1: bound by the norm of the least squares inverse (upper bound of the true maximum)
        mid = np.arange(4 * m, N - 4 * m + 1)
        if len(mid) == 0: continue
        R = np.zeros((N - m + 1, N + 1), complex)
        for j in range(N - m + 1): R[j, j:j + m + 1] = a
        Am = R[:, mid]; keep = np.abs(Am).sum(1) > 0; pinv = np.linalg.pinv(Am[keep], rcond=1e-14)
        rhs_max = 1 + np.abs(np.delete(R[keep], mid, axis=1)).sum(1)          # |rhs| <= M(1 + sum of the known coefficients)
        val = (np.abs(pinv) @ rhs_max).max()                                   # >= max |u_j|/M over admissible u
        worst = max(worst, math.log(val) / (2 * m * math.log(8 * N + 8)))
    return worst

def volume(trials=300):
    worst = 0
    for _ in range(trials):
        d, q = int(rng.integers(3, 7)), int(rng.integers(4, 9)); A = rng.normal(size=(d, q)) * np.exp(rng.normal(size=q) * 2); k = int(rng.integers(1, min(d, q)))
        sv = np.linalg.svd(A)[1]; tail = (sv[k:] ** 2).sum(); best = 1e300
        for S in itertools.combinations(range(q), k):
            Q = np.linalg.qr(A[:, S])[0]; best = min(best, np.linalg.norm(A - Q @ (Q.T @ A)) ** 2)
        worst = max(worst, best / ((k + 1) * tail + 1e-300))
    return worst

def arithmetic():
    bad = 0; mx = -9
    for th in np.linspace(0.01, 1, 60):
        for t0 in np.geomspace(1e-8, 0.2499, 80):
            eps = th * t0 / 50; x = th * t0
            lhs = x / 4 + (1 - t0) ** th * (1 + 6 * eps); mx = max(mx, (lhs - (1 - x / 2)) / x)
            for r in (0.0, 0.5, 1.0):    # r = rho/rho_hat in [0,1]
                if (2 * r + 3 * eps) / (2 - 6 * eps) > r + 6 * eps + 1e-15: bad += 1
    return bad, mx

def lemma4ii(trials=200):
    # |g| <= M on J minus H', 64 D v <= 1  =>  |g(centre)| <= 3 sqrt(D) M : adversarial H' = where |g| is largest near the centre
    worst = 0; x = np.linspace(-1, 1, 4001)
    for _ in range(trials):
        D = int(rng.integers(1, 7)); lam = rng.normal(size=D) * rng.choice([1, 10, 200]); c = rng.normal(size=D) + 1j * rng.normal(size=D)
        # choose coefficients maximising |g(0)| against the L2 norm on J
        G = np.array([[np.sinc((a - b) / np.pi) for b in lam] for a in lam]); c = np.linalg.pinv(G + 1e-9 * np.eye(D)) @ np.ones(D)
        g = np.abs(np.exp(1j * np.outer(x, lam)) @ c); v = 1 / (64 * D); k = int(v * len(x)); M = np.sort(g)[-k - 1] if k else g.max()
        worst = max(worst, g[2000] / (3 * math.sqrt(D) * M))
    return worst
print('Lemma 3: smallest mu %.3f (claim >= 1/2), smallest fraction of good l %.3f (claim >= 3/4), largest sum |c|^2 %.3f (claim <= 1)' % lemma3())
print('Lemma 5: largest log(bound of |u|/M) / (2m log(8N+8)) = %.3f (claim <= 1)' % lemma5())
print('(c) volume sampling: largest best_error / ((k+1) tail) = %.3f (claim <= 1)' % volume())
print('Prop. A => Theorem 1: violations of the density bound %d (claim 0); max of [theta t0/4+(1-t0)^theta(1+6 eps)-(1-theta t0/2)]/(theta t0) = %.4f (claim <= 0)' % arithmetic())
print('Lemma 4(ii): largest |g(t)|/(3 sqrt(D) M) = %.3f (claim <= 1)' % lemma4ii())
