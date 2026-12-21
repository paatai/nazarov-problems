# Curated by Paata Ivanisvili
# Independent checks (evidence only) for Theorem 2 of constructor_A.md: Lemma 1, Lemma 2, the variance identity for V_J with the
# average over J, inequality (3.2) and the final bound, on families chosen as potential counterexamples.
import itertools, math
import numpy as np

rng = np.random.default_rng(127)


def beta(n):
    return 1 / (2 * (n - 1))


def lemma1():
    print("Lemma 1: E|P|^{-b}*||P||_2^b (bound 3; the proof gives 2^{1.5} = 2.828)")
    for n in (2, 3, 5, 9, 17, 33):
        b, best = beta(n), (0, None)
        M = 2 ** 15
        z = np.exp(1j * (np.arange(M) + 0.5) * 2 * math.pi / M)
        for t in range(400):
            d = int(rng.integers(1, n)) if n > 2 else 1
            kind = t % 5
            if kind == 0:
                roots = np.ones(d)                                            # zero of maximal order
            elif kind == 1:
                roots = np.exp(1j * rng.normal(0, 0.05, d))                   # cluster on the circle
            elif kind == 2:
                roots = np.exp(2j * math.pi * np.arange(d) / d)               # equidistributed
            elif kind == 3:
                roots = (1 + rng.normal(0, 0.05, d)) * np.exp(1j * rng.uniform(0, 2 * math.pi, d))
            else:
                roots = 10 ** rng.uniform(-3, 3, d) * np.exp(1j * rng.uniform(0, 2 * math.pi, d))  # very small and very large roots
            c = np.poly(roots)
            v = np.prod(np.abs(z[:, None] - roots[None, :]), axis=1)
            val = (v ** (-b)).mean() * np.linalg.norm(c) ** b
            if val > best[0]:
                best = (val, "kind %d, degree %d" % (kind, d))
        print("  n=%2d  max %.4f  (%s)" % (n, *best))


def codes():
    """Finite sets F with (n, r, exact relative distance)."""
    out = []
    # r = 1 (kappa = 1), full one-variable spectrum
    for n in (2, 3, 5):
        out.append(("r=1, all of {0..%d}" % (n - 1), n, [(a,) for a in range(n)]))
    # repetition code: kappa = 1, f(z) = p(z_1...z_r)
    out.append(("repetition code n=3 r=6", 3, [(a,) * 6 for a in range(3)]))
    # full cube (kappa = 1/r), each coordinate repeated (kappa = 1/3)
    out.append(("{0,1}^3, each coordinate twice", 2, [sum(((a, a) for a in v), ()) for v in itertools.product(range(2), repeat=3)]))
    out.append(("{0,1,2}^2, each coordinate 3 times", 3, [sum(((a,) * 3 for a in v), ()) for v in itertools.product(range(3), repeat=2)]))
    # set inside a subcube: last three coordinates are 0 on F
    out.append(("simplex code [7,3,4] in 10 coordinates", 2, [tuple(sum(a * b for a, b in zip(u, c)) % 2 for c in
                itertools.product(range(2), repeat=3) if any(c)) + (0, 0, 0) for u in itertools.product(range(2), repeat=3)]))
    # Hamming code [7,4,3]
    G = np.array([[1, 0, 0, 0, 1, 1, 0], [0, 1, 0, 0, 1, 0, 1], [0, 0, 1, 0, 0, 1, 1], [0, 0, 0, 1, 1, 1, 1]])
    out.append(("Hamming code [7,4,3]", 2, [tuple(np.array(u) @ G % 2) for u in itertools.product(range(2), repeat=4)]))
    # Reed-Solomon type code over Z/5: degree <= 1, 5 points
    out.append(("affine functions on Z/5", 5, [tuple((a + b * x) % 5 for x in range(5)) for a in range(5) for b in range(5)]))
    return out


def lam4_upper(F):
    """Upper bound for lambda_4(F)^4: max over k of the number of representations k = m+m' (Cauchy-Schwarz)."""
    cnt = {}
    for a in F:
        for b in F:
            s = tuple(x + y for x, y in zip(a, b))
            cnt[s] = cnt.get(s, 0) + 1
    return max(cnt.values())


def autocorr(F, c):
    g = {}
    for a, x in zip(F, c):
        for b, y in zip(F, c):
            h = tuple(u - v for u, v in zip(a, b))
            g[h] = g.get(h, 0) + x * np.conj(y)
    return g


def worst_coeffs(F, th, tries=12, steps=60):
    """Heuristic search for normalized f with many small values: gradient descent on E log(|f|^2 + eta)."""
    M = np.array(F)
    X = np.exp(1j * th @ M.T)
    best = None
    for t in range(tries):
        c = rng.normal(size=len(F)) + 1j * rng.normal(size=len(F))
        if t == 0:
            c = np.array([(-1.0) ** sum(m) for m in F], complex)
        if t == 1:
            c = np.ones(len(F), complex)
        if t == 2:
            c = np.array([(-1.0) ** sum(m) * np.prod([math.comb(max(max(p) for p in F), a) for a in m[:1]]) for m in F], complex)
        c /= np.linalg.norm(c)
        lr = 0.3
        val = np.log(np.abs(X @ c) ** 2 + 1e-6).mean()
        for _ in range(steps):
            f = X @ c
            grad = (X.conj().T @ (f / (np.abs(f) ** 2 + 1e-6))) / len(th)
            d = c - lr * grad
            d /= np.linalg.norm(d)
            v2 = np.log(np.abs(X @ d) ** 2 + 1e-6).mean()
            if v2 < val:
                c, val = d, v2
            else:
                lr /= 2
        if best is None or val < best[0]:
            best = (val, c)
    return best[1]


def theorem2():
    print("Theorem 2: P(|f|<=e^-u) for near-worst f, the infimum over k of the right side of (3.2), and the final bound")
    for name, n, F in codes():
        r = len(F[0])
        dist = min(sum(a != b for a, b in zip(x, y)) for x, y in itertools.combinations(F, 2))
        kap, b, l4 = dist / r, beta(n), lam4_upper(F)
        gam = kap / (4 * (n - 1) * math.log(3))
        th = rng.uniform(0, 2 * math.pi, (4000, r))
        c = worst_coeffs(F, th)
        g = autocorr(F, c)
        f4 = sum(abs(v) ** 2 for v in g.values())
        assert f4 <= l4 + 1e-9
        zero = tuple([0] * r)
        assert abs(g[zero] - 1) < 1e-9 and all(sum(x != 0 for x in h) >= dist for h in g if h != zero)
        # average of Var V_J over all J of size k, and the minimal one, against e^{-kappa k}(||f||_4^4 - 1)
        for k in range(r + 1):
            vs = []
            for J in itertools.combinations(range(r), k):
                vs.append(sum(abs(v) ** 2 for h, v in g.items() if h != zero and all(h[j] == 0 for j in J)))
            assert np.mean(vs) <= math.exp(-kap * k) * (f4 - 1) + 1e-9
        N = 400000
        th = rng.uniform(0, 2 * math.pi, (N, r))
        fv = np.abs(np.exp(1j * th @ np.array(F).T) @ c)
        # Lemma 2 for the full set of variables
        neg = (np.maximum(fv, 1e-300) ** (-b)).mean()
        row, ok = [], neg <= 3 ** r
        for u in (1, 2, 4, 6, 8):
            p, eps = (fv <= math.exp(-u)).mean(), math.exp(-u)
            r32 = min(16 / 9 * f4 * math.exp(-kap * k) + 2 * 3 ** k * eps ** b for k in range(r + 1))
            fin = 8 * l4 * eps ** gam
            ok &= p <= r32 and p <= fin
            row.append("%.5f<%.2f<%.2f" % (p, r32, fin) if r32 <= fin else "%.5f<min(%.2f,%.2f)" % (p, r32, fin))
        print("  %-40s n=%d r=%d |F|=%d kappa=%.2f lam4^4<=%d ||f||_4^4=%.2f E|f|^-b=%.3f<=3^r  ok=%s" % (name, n, r, len(F), kap, l4, f4, neg, ok))
        print("      " + "  ".join(row))


def deep_tail():
    """Products of (w-1)^{n-1}, w = product of a block of b variables: exact tail by convolution, down to e^{-600}."""
    print("Products of m factors (w_i-1)^{n-1} (kappa = 1/m), exact tails by convolution: max over u of P(|f|<=e^-u)/(8 ||f||_4^4 e^{-gamma u})")
    for n, m in ((2, 1), (2, 2), (2, 5), (2, 10), (3, 1), (3, 4), (5, 1), (5, 6), (9, 3), (17, 2)):
        h, U = 0.01, 700.0
        c = np.array([math.comb(n - 1, k) for k in range(n)], float)
        nn = np.linalg.norm(c)
        l4 = (np.sum(np.convolve(c, c) ** 2) / nn ** 4) ** m
        # X = -log(|w-1|^{n-1}/nn) >= x0 := log(nn/2^{n-1}); P(X > x) = P(|w-1| < (nn e^{-x})^{1/(n-1)}) = (2/pi) asin(min(1, (nn e^{-x})^{1/(n-1)}/2))
        x0 = math.log(nn) - (n - 1) * math.log(2)
        L = int(U / h)
        grid = x0 + h * np.arange(L + 1)
        tail = 2 / math.pi * np.arcsin(np.minimum(1, (nn * np.exp(-grid)) ** (1 / (n - 1)) / 2))
        tail[0] = 1.0                                                         # exact value; asin near 1 loses 1e-8 in floating point
        pm = np.append(-np.diff(tail), tail[-1])                              # mass of cells rounded down: X is underestimated
        size = 2 ** int(math.ceil(math.log2(2 * (L + 1))))
        up = np.concatenate([[0.0], pm])[: L + 1]                             # mass rounded up: X overestimated, the tail is an upper bound
        dist = up.copy()
        for _ in range(m - 1):
            dist = np.fft.irfft(np.fft.rfft(dist, size) * np.fft.rfft(up, size), size)[: L + 1]
        cum = 1 - np.cumsum(dist)
        us = m * x0 + h * np.arange(L + 1)
        g = 1 / m / (4 * (n - 1) * math.log(3))
        sel = (us >= 0) & (cum > 1e-10) & (us < 600)
        ratio = cum[sel] / (8 * l4 * np.exp(-g * us[sel]))
        k = int(np.argmax(ratio))
        print("  n=%2d m=%2d gamma=%.4f ||f||_4^4=%.3g  max ratio %.4f at u=%.1f (tail there %.3g)" % (n, m, g, l4, ratio[k], us[sel][k], cum[sel][k]))


if __name__ == "__main__":
    lemma1()
    theorem2()
    deep_tail()
