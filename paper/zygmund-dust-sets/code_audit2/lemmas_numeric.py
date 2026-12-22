# Curated by Paata Ivanisvili
# Numerical tests: every step of the new proof of Lemma 2.3 (sections "roots", "recurrence", "integral"), Lemma 2.4, Lemma 3.1, and the size of
# log C(E,Lambda) for dust sets of cases (b), (c) and for dyadic-type sets.  Random data, fixed seed.
import numpy as np
from math import comb, pi, e
rng = np.random.default_rng(5); bad = []; W = {}
def ck(name, ok, v=None):
    if not ok: bad.append(name)
    if v is not None: W[name] = max(W.get(name, 0.0), float(v))
# Lemma 2.3: polynomial p with |a| = 1, roots moved into the closed disc, monic q, expansion b_s, u_l = sum_s b_s v_{l-m-s}
for trial in range(400):
    n = int(rng.integers(8, 15)); a = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1); kind = trial % 5
    if kind == 1: a[-rng.integers(1, n):] = 0                         # degree m < n
    if kind == 2: a *= 10.0 ** rng.uniform(-4, 4, n + 1)
    if kind == 3: a = np.poly(np.exp(2j * pi * rng.random(n)))[::-1]   # all roots on the unit circle
    if kind == 4: a[:] = 0; a[rng.integers(0, n + 1)] = 1              # one term (roots 0, or m = 0)
    a = a / np.linalg.norm(a); m = int(np.max(np.nonzero(a)[0])); ro = np.roots(a[:m + 1][::-1]) if m else np.array([])
    gt = a[m]; w = []; z = np.exp(2j * pi * rng.random(50))
    for r in ro:
        if abs(r) > 1: gt = gt * (-np.conj(r)); w.append(1 / np.conj(r))
        else: w.append(r)
    w = np.array(w, dtype=complex); q = np.poly(w)[::-1] if m else np.array([1.0 + 0j]); P = np.polyval(a[::-1], z)
    ck("|p~| = |p| on the circle", np.max(abs(abs(gt * np.polyval(q[::-1], z)) - abs(P))) < 1e-7 * (1 + np.max(abs(P))))
    ck("1 <= 2^m |lead|", 1 <= 2.0**m * abs(gt) * (1 + 1e-9), 1 / (2.0**m * abs(gt)))
    ck("|q_k| <= binom(m,k)", all(abs(q[k]) <= comb(m, k) * (1 + 1e-6) for k in range(m + 1)))
    K = 2 * n + 1; b = np.zeros(K, dtype=complex); b[0] = 1
    for x in w:
        for s in range(1, K): b[s] += x * b[s - 1]
    ck("|b_s| <= 2^(s+m)", all(abs(b[s]) <= 2.0**(s + m) for s in range(K)), max(abs(b[s]) / 2.0**(s + m) for s in range(K)))
    u = np.zeros(4 * n + 1, dtype=complex); off = n; u[off:] = rng.normal(size=3 * n + 1) + 1j * rng.normal(size=3 * n + 1)   # u_l = 0 for l < 0
    v = lambda l: sum(q[k] * (u[off + l + k] if l + k >= 0 else 0) for k in range(m + 1))
    ck("u_2n = sum b_s v_{2n-m-s}", abs(sum(b[s] * v(2 * n - m - s) for s in range(K)) - u[off + 2 * n]) < 1e-6 * (1 + max(abs(b)) * 2.0**m))
    # norms of g and h for a random f with a few frequencies
    lam = rng.integers(0, 500, 12); fh = rng.normal(size=12) + 1j * rng.normal(size=12); t = rng.random(); zz = np.exp(2j * pi * lam * t)
    g = np.linalg.norm(np.polyval(a[::-1], zz) * fh); h = np.linalg.norm(np.polyval(q[::-1], zz) * fh); ck("|h| <= 2^m |g|", h <= 2.0**m * g * (1 + 1e-6) + 1e-9)
# Lemma 2.4 for unions of intervals: exact integral by breakpoints
for _ in range(300):
    tau = 10 ** rng.uniform(-2, 1); S = np.sort(rng.uniform(-8, 8, 2 * rng.integers(1, 5))).reshape(-1, 2); tot = 0.0
    if rng.random() < .3: S = np.array([[tau * rng.integers(1, 4) * (1 - 1e-3), tau * rng.integers(4, 6)]])
    for p, q in S:
        for l in range(1, int(20 / tau) + 60):
            for s, r in ((p, q), (-q, -p)):
                lo, hi = max(s / l, tau / 2), min(r / l, tau); tot += max(0, hi - lo)
    ck("Lemma 2.4", tot <= 2 * np.sum(S[:, 1] - S[:, 0]) * (1 + 1e-12), tot / (2 * np.sum(S[:, 1] - S[:, 0])))
# Lemma 3.1
C0 = 64 * e / pi
for _ in range(1500):
    n = int(rng.integers(1, 9)); a = rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)
    if rng.random() < .3: a = np.poly(np.exp(2j * pi * rng.random(n) * 0.2)).astype(complex)
    a /= np.linalg.norm(a); N = int(rng.integers(1, 7)); G = sorted(set((60 + rng.integers(0, 3 * n + 2, N)).tolist())); N = len(G)
    A = np.zeros((130, 130), dtype=complex)
    for l in range(130 - n): A[l, l:l + n + 1] = a
    WW = [l for l in range(130 - n) if any(l + k in G for k in range(n + 1))]; dG = [l for l in range(130) if l not in G and any(abs(l - x) <= n for x in G)]
    # worst u: maximise sum_G |u|^2 against sum_W |g|^2 + (n+1) sum_dG |u|^2
    idx = G + dG; B = A[np.ix_(WW, idx)]; Mx = B.conj().T @ B + (n + 1) * np.diag([0.0] * N + [1.0] * len(dG)); Sg = Mx[:N, :N] - Mx[:N, N:] @ np.linalg.inv(Mx[N:, N:]) @ Mx[N:, :N]
    ev = np.linalg.eigvalsh((Sg + Sg.conj().T) / 2)[0]; best = 1 / max(ev, 1e-300); bound = (C0 * (n + 1)) ** (2 * N - 1); ck("Lemma 3.1 (worst u)", best <= bound, best / bound)
# log C(E, Lambda): smallest eigenvalue of the matrix of int_E e(lambda-lambda')
def erdos_turan(p): return np.array([2 * p * k + (k * k % p) for k in range(p)])
def dust(Q, rho, L, mode):
    iv = [(0.0, 1.0)]; d = 1.0 / Q if mode != "dyad" else 1.0
    for j in range(L):
        new = []; K = int(round(1 / d)); hol = []
        for k in range(K):
            x = {"r": rng.random(), "c": .5, "l": 0.0, "dyad": rng.integers(0, 2)}[mode]; hol.append((k * d + x * d * (1 - rho), k * d + x * d * (1 - rho) + rho * d))
        hol = np.array(hol)
        for p, q in iv:
            i = np.searchsorted(hol[:, 1], p, side="right"); cur = p
            while i < K and hol[i, 0] < q:
                if hol[i, 0] > cur: new.append((cur, hol[i, 0]))
                cur = max(cur, hol[i, 1]); i += 1
            if cur < q: new.append((cur, q))
        iv = new; d /= Q
    return np.array(iv)
def logC(iv, lam):
    D = lam[:, None] - lam[None, :]; M = np.zeros(D.shape, dtype=complex); m = np.sum(iv[:, 1] - iv[:, 0]); u, inv = np.unique(D, return_inverse=True); val = np.zeros(len(u), dtype=complex)
    for i, r in enumerate(u): val[i] = m if r == 0 else np.sum(np.exp(2j * pi * r * iv[:, 1]) - np.exp(2j * pi * r * iv[:, 0])) / (2j * pi * r)
    M = val[inv].reshape(D.shape); return -np.log(max(np.linalg.eigvalsh((M + M.conj().T) / 2)[0], 1e-300)), m
print("log C(E, S_p) for dust in T (B_2 spectra, R = 1), with |E| log C / log(2/|E|):")
for Q, rho, Ls, mode in ((8, 1 / 64, (1, 3, 5), "r"), (8, 1 / 64, (1, 3, 5), "l"), (256, .5, (1, 2), "r"), (256, .5, (1, 2), "l"), (2, .5, (1, 2, 3), "dyad")):
    for L in Ls:
        E = dust(Q, rho, L, mode); r = [logC(E, erdos_turan(p)) for p in (11, 31)]
        print("  Q=%3d rho=%.4f L=%d places %-4s |E|=%.4f  arcs %6d  log C = %6.3f, %6.3f   quotient %.3f" % (Q, rho, L, mode, r[0][1], len(E), r[0][0], r[1][0], r[1][0] * r[1][1] / np.log(2 / r[1][1])))
print("one arc J (Lemma 2.3), |J| log C(J, S_p):")
for p in (11, 31, 61): print("  p=%2d " % p, "  ".join("|J|=%.3f: %.3f" % (q, q * logC(np.array([[0.0, q]]), erdos_turan(p))[0]) for q in (.5, .25, .125, .0625)))
for k, v in W.items(): print("%-32s largest quotient %.4g" % (k, v))
print("failures:", bad)
