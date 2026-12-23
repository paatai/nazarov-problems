# Curated by Paata Ivanisvili
# Blind reconstruction A, target sparse-information-loss: floating point norms for n = 1 (evidence only).
# Pair (sigma_+, w_2) of Example 1 and pair of Example 2 on [0,1), truncated number K of generations.
# Operators on the grid of step h = 2^(-(N+2)K): discrete Hilbert transform (T1 = T*1 = 0), Haar multipliers with
# signs chosen by alternating maximization, the sparse operator A_S, and the operator of Theorem 3(c).
import sys
import numpy as np

rng = np.random.default_rng(28)


def structure(N, K):
    res = 2 ** ((N + 2) * K)
    gens = [np.array([0])]
    side = [res]
    for j in range(K):
        s = side[-1]
        lam = s >> N
        off = np.arange(2 ** N) * lam
        iF = s // 2 - lam
        off = off[off != iF] + lam // 4
        gens.append((gens[-1][:, None] + off[None, :]).ravel())
        side.append(lam // 4)
    return res, gens, side


def fill(a, starts, length, val):
    idx = (starts[:, None] + np.arange(length)[None, :]).ravel()
    a[idx] = val


def weights(N, K, kind):
    res, gens, side = structure(N, K)
    eps = 2.0 ** (-N)
    sig, w = np.zeros(res), np.zeros(res)
    for j in range(K):
        x = 4.0 ** j
        s = side[j]
        lam = s >> N
        F0 = gens[j] + s // 2 - lam
        if kind == 1:
            fill(sig, gens[j], s, 1.0)
            fill(w, gens[j], s, eps / x)
            fill(sig, F0, lam, x)
            fill(w, F0, lam, 1 / x)
        else:
            fill(sig, gens[j], s, eps * x)
            fill(w, gens[j], s, eps / x)
            fill(sig, F0, lam // 2, 2 * x)
            fill(w, F0, lam // 2, eps ** 2 / (2 * x))
            fill(sig, F0 + lam // 2, lam // 2, eps ** 2 * x / 2)
            fill(w, F0 + lam // 2, lam // 2, 2 / x)
    x = 4.0 ** K
    fill(sig, gens[K], side[K], x)
    fill(w, gens[K], side[K], eps / x if kind == 1 else eps ** 2 / x)
    return res, gens, side, sig, w


def sparse_op(N, K, res, gens, side):
    fam = []
    for j in range(K):
        s = side[j]
        fam.append((gens[j], s))
        for i in range(1, N + 1):
            fam.append((gens[j] + s // 2 - (s >> i), s >> i))

    def A(h):
        c = np.concatenate([[0.0], np.cumsum(h)])
        d = np.zeros(res + 1)
        for st, L in fam:
            av = (c[st + L] - c[st]) / L
            np.add.at(d, st, av)
            np.add.at(d, st + L, -av)
        return np.cumsum(d)[:res]
    return A


def hilbert(res):
    m = 2 * res
    k = np.zeros(m)
    i = np.arange(1, res)
    k[i] = 1 / (np.pi * i)
    k[m - i] = -1 / (np.pi * i)
    kh = np.fft.rfft(k)

    def H(h):
        return np.fft.irfft(np.fft.rfft(h, m) * kh, m)[:res]

    def Ht(h):
        return -H(h)
    return H, Ht


def norm(T, Tt, sig, w, it=60, f=None):
    """norm of f -> T(f sigma) from L^2(sigma) to L^2(w) by power iteration"""
    s, v = np.sqrt(sig), np.sqrt(w)
    a = (np.ones(len(sig)) * s if f is None else f * s)
    a = a / np.linalg.norm(a)
    lam = 0
    for _ in range(it):
        b = v * T(s * a)
        lam = np.linalg.norm(b)
        a = s * Tt(v * b)
        n = np.linalg.norm(a)
        if n == 0:
            return 0.0
        a /= n
    return lam


def haar_coef(h):
    out = []
    a = h.copy()
    while len(a) > 1:
        out.append((a[0::2] - a[1::2]) / np.sqrt(2))
        a = (a[0::2] + a[1::2]) / np.sqrt(2)
    return out


def haar_synth(coef):
    a = np.zeros(1)
    for d in reversed(coef):
        b = np.empty(2 * len(d))
        b[0::2] = (a + d) / np.sqrt(2)
        b[1::2] = (a - d) / np.sqrt(2)
        a = b
    return a


def haar_sup(sig, w, starts=6, it=60):
    """alternating maximization of sum_I |(f sig,h_I)||(g w,h_I)| over the unit balls: lower bound for the sup over signs"""
    s, v = np.sqrt(sig), np.sqrt(w)
    best = 0
    for r in range(starts):
        a = s.copy() if r == 0 else rng.standard_normal(len(s)) * (s if r % 2 else 1)
        a /= np.linalg.norm(a)
        b = v.copy() if r == 0 else rng.standard_normal(len(s)) * (v if r % 2 else 1)
        b /= np.linalg.norm(b)
        val = 0
        for _ in range(it):
            ca, cb = haar_coef(s * a), haar_coef(v * b)
            sg = [np.where(p * q >= 0, 1.0, -1.0) for p, q in zip(ca, cb)]
            b = v * haar_synth([e * p for e, p in zip(sg, ca)])
            b /= np.linalg.norm(b)
            cb = haar_coef(v * b)
            a = s * haar_synth([e * q for e, q in zip(sg, cb)])
            val = np.linalg.norm(a)
            a /= val
        best = max(best, val)
    return best


def paraproduct(N, K, res, gens, side, m=1):
    """operator of Theorem 3(c) with piecewise linear bumps"""
    psi = lambda t: np.where(np.abs(t) <= 1, 1.0, np.where(np.abs(t) < 1.5, 3 - 2 * np.abs(t), 0.0)) \
        - np.where((np.abs(t) > 1.5) & (np.abs(t) < 3), 1.0, 0) * (np.minimum(np.abs(t) - 1.5, 3 - np.abs(t))) * (2.5 / 1.125)
    phi = lambda t: np.clip(np.where(t < 0, 3 + 2 * t, 1 - 2 * t), 0, 1)
    items = []
    for j in range(0, K, m):
        s = side[j]
        for i in range(1, N + 1):
            L = s >> i
            d = np.arange(-3 * L, 3 * L)
            items.append((gens[j] + s // 2, d, psi((d + 0.5) / L), phi((d + 0.5) / L) / L))

    def T(h):
        hh = np.concatenate([np.zeros(res), h, np.zeros(res)])
        out = np.zeros(3 * res)
        for q, d, ps, ph in items:
            idx = q[:, None] + d[None, :] + res
            c = (hh[idx] * ph).sum(1)
            np.add.at(out, idx.ravel(), (c[:, None] * ps).ravel())
        return out[res:2 * res]

    def Tt(h):
        hh = np.concatenate([np.zeros(res), h, np.zeros(res)])
        out = np.zeros(3 * res)
        for q, d, ps, ph in items:
            idx = q[:, None] + d[None, :] + res
            c = (hh[idx] * ps).sum(1)
            np.add.at(out, idx.ravel(), (c[:, None] * ph).ravel())
        return out[res:2 * res]
    return T, Tt


print("kind N K | A_S: test (N+1)^2(1-(1-eps)^K), norm^2 | Hilbert norm s->w, w->s | Haar sup (lower bound) | T of Thm 3(c): s->w, w->s")
for kind in (1, 2):
    for N, K in ((3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (4, 3), (5, 1), (5, 2), (6, 1), (6, 2), (7, 1), (8, 1)):
        if (N + 2) * K > 18:
            continue
        res, gens, side, sig, w = weights(N, K, kind)
        A = sparse_op(N, K, res, gens, side)
        H, Ht = hilbert(res)
        nA = norm(A, A, sig, w)
        nH, nH2 = norm(H, Ht, sig, w), norm(H, Ht, w, sig)
        nM = haar_sup(sig, w, starts=4 if (N + 2) * K > 14 else 8, it=50)
        T, Tt = paraproduct(N, K, res, gens, side)
        nT, nT2 = norm(T, Tt, sig, w, it=40), norm(T, Tt, w, sig, it=40)
        print("  %d   %d %d | %.2f %.2f | %.3f %.3f | %.3f | %.3f %.3f" % (kind, N, K, (N + 1) ** 2 * (1 - (1 - 2.0 ** -N) ** K), nA ** 2, nH, nH2, nM, nT, nT2))
        sys.stdout.flush()
