# Curated by Paata Ivanisvili
# Sanity check (evidence only) of the scheme in constructor_A.md, Sections 3 and 4, on a finite probability space.
# For fixed signs eps the functional sum_j eps_j a_j (F,psi_j) - sum_l kappa_l |F-G_{l-1}|^2 is separable in x, and its
# maximum over the box |F-G_{i-1}| <= w_i is obtained by truncation.  The maximum over eps gives the maximum of L - penalty.
# The constants eta_i, rho_1 are taken milder than in the proof, so that more stages are visible in floating point.
import itertools, sys
import numpy as np
LD = np.longdouble

def random_system(rng, n, N, kind):
    """real functions on N points (uniform probability), Bessel constant <= 1, not orthogonal, some of them spiky"""
    X = rng.standard_normal((n, N))
    if kind == 1:                       # flat part + tall spikes on small sets
        X = np.sign(X)
        for j in range(n):
            I = rng.choice(N, max(1, N // 200), replace=False)
            X[j, I] += rng.choice([-1, 1]) * np.sqrt(N / len(I)) * 0.7
    if kind == 2:                       # nearly parallel functions
        X = 0.8 * rng.standard_normal((1, N)) * rng.choice([-1, 1], (n, 1)) + 0.6 * X
    if kind == 3:                       # neighbours overlap
        X = X + 0.7 * np.roll(X, 1, axis=0)
    if kind == 4:                       # orthogonal (then small targets have small coefficients)
        Q, _ = np.linalg.qr(np.sign(X).T); X = Q.T * np.sqrt(N)
    G = X @ X.T / N
    X = X / np.sqrt(np.linalg.eigvalsh(G)[-1])
    return X.astype(LD)

def run(rng, n, N, kind, stages, verbose=False):
    psi = random_system(rng, n, N, kind)
    beta = float(np.min(np.mean(np.abs(psi), axis=1)))
    a = np.exp(-rng.uniform(0, 26, n)); a = (a / np.sqrt(np.sum(a ** 2))).astype(LD)
    norm = lambda f: np.sqrt(np.mean(f ** 2))
    kap = lambda i: LD(beta) ** 2 / (32 * i * i)
    eta = lambda i: LD(beta) / (20 * i)
    rho1 = 1 / (kap(1) * eta(1))
    rho = lambda i: rho1 * LD(2) ** (1 - i)
    M = 1 + beta ** 2 * rho1 / 8
    signs = np.array(list(itertools.product([1, -1], repeat=n - 1)), dtype=float)
    signs = np.hstack([np.ones((len(signs), 1)), signs]); signs = np.vstack([signs, -signs]).astype(LD)
    fe = signs @ (a[:, None] * psi)     # all sums f_eps
    G = [np.zeros(N, LD)]; w = np.full(N, rho1); worst = {"norm": 0.0, "bad": 0.0, "coef": np.inf, "spoiled": 0}
    F_last = None
    for i in range(1, stages + 1):
        K = sum(kap(l) for l in range(1, i + 1)); c = sum(kap(l) * G[l - 1] for l in range(1, i + 1))
        cand = np.clip((fe / 2 + c) / K, G[-1] - w, G[-1] + w)
        coef = np.abs(cand @ psi.T) / N
        val = coef @ a - sum(kap(l) * np.mean((cand - G[l - 1]) ** 2, axis=1) for l in range(1, i + 1))
        F = cand[int(np.argmax(val))]; f = F - G[-1]
        co = np.abs(psi @ F) / N
        idx = a <= beta * rho(i) / 8
        worst["norm"] = max(worst["norm"], float(norm(f) / (eta(i) * rho(i))))
        A = (w >= rho(i) * (1 - 1e-15)) & (np.abs(f) <= rho(i) / 2)
        worst["bad"] = max(worst["bad"], float((1 - np.mean(A)) / (beta ** 2 / 4)))
        if idx.any(): worst["coef"] = min(worst["coef"], float(np.min(co[idx] / a[idx])))
        delta = kap(i + 1) * eta(i + 1) ** 2 * rho(i + 1) ** 2 / (2 * M)
        # error of L2 norm delta: random, or killing as many coefficients of F_i as possible, or one tall spike
        mode = 1 if kind == 4 else rng.integers(3)
        if mode == 0: h = rng.standard_normal(N).astype(LD)
        elif mode == 1:
            y = psi @ F / N; order = np.argsort(np.abs(y)); h = None
            for m in range(n, 0, -1):
                P = psi[order[:m]]; lam = np.linalg.solve((P @ P.T / N).astype(float), y[order[:m]].astype(float))
                hh = lam.astype(LD) @ P
                if norm(hh) <= delta: h = hh; break
            if h is None: h = psi[order[0]] * np.sign(y[order[0]]); h = h * delta / norm(h)
        else:
            h = np.zeros(N, LD); h[rng.integers(N)] = 1
        if mode != 1: h = h * delta / norm(h)
        fp = f - h
        co2 = np.abs(psi @ (G[-1] + fp)) / N
        worst["spoiled"] += int(np.sum(co2 < a))
        G.append(G[-1] + fp)
        w = np.minimum(rho(i + 1), np.maximum(w - np.abs(fp), 0))
        F_last = G[-1]
    # indices whose last stage lies inside the simulated range
    done = a > beta * rho(stages + 1) / 8
    fin = np.abs(psi @ F_last) / N
    r = float(np.min(fin[done] / a[done])) if done.any() else float("nan")
    return beta, worst, r, int(done.sum())

if __name__ == "__main__":
    rng = np.random.default_rng(20261222)
    print("Curated by Paata Ivanisvili")
    print("spoiled = number of pairs (stage i, index j) with |(G_i,psi_j)| < a_j, i.e. coefficients destroyed by the errors and repaired later")
    print("kind beta  max|f_i|/(eta rho)  max mu(bad)/(beta^2/4)  min |(F_i,psi_j)|/a_j (admissible j)  final ratio (finished j)  spoiled")
    ok = True
    for kind in range(5):
        for rep in range(6):
            n = int(rng.integers(6, 11)); N = 400
            b, wst, r, d = run(rng, n, N, kind, 17)
            good = wst["norm"] <= 1 + 1e-9 and wst["bad"] <= 1 and wst["coef"] >= 1 - 1e-9 and (d == 0 or r >= 0.5)
            ok &= good
            print(f"{kind}    {b:.3f}  {wst['norm']:.4f}              {wst['bad']:.4f}                 {wst['coef']:.4f}                              {r:.4f} ({d} of {n})  {wst['spoiled']}  {'ok' if good else 'VIOLATION'}")
    print("all inequalities hold:", ok)
