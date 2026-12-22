# Curated by Paata Ivanisvili
# Second check, part 1: Supplement A, n = 1, one level.  sigma = 1 on the core D_m, sigma = 4 on the middle quarters G° of the
# cells G (side 2^-r in D_1\D_2, 2^(-r-i) in D_i\D_(i+1)), target E = o+[0,2^(-m-1)).  Printed: the sparse sum on E (= m) and
# the maximum over E of |H sigma - H 1_P| (this difference is what the smoothness of the kernel has to control).
# Part 2: the inequality (*) int_I Mf <= C (int_I |Hf| + int_I f) for f >= 0 on I = [0,1): random f and a local search for a
# large quotient.  Floating point, evidence only.
import numpy as np

print("Part 1: r, m/2^r: sparse sum on E, max_E |H(sigma - 1_P)|")
for r in (4, 5, 6, 7):
    for q in (0.5, 1, 2, 4):
        m = int(q * 2 ** r)
        if m < 4 or m > 1000:
            continue
        o = 0.25
        # work with y = o + t and high dynamic range: store t of the endpoints
        L, R = [], []
        s = 2.0 ** -r
        for j in range(2 ** r):
            u = j * s - o
            if u >= 0.25 - 1e-12:
                L.append(u), R.append(u + s)
        for i in range(2, m):
            D, s = 2.0 ** -i, 2.0 ** (-r - i)
            for j in range(2 ** (r - 1)):
                L += [D / 2 + j * s, -D + j * s]
                R += [D / 2 + (j + 1) * s, -D + (j + 1) * s]
        L, R = np.array(L), np.array(R)
        g0, g1 = L + (R - L) / 4, L + (R - L) / 2
        x = 2.0 ** (-m - 1) * np.linspace(0.02, 0.98, 25)

        def H(a, b, d):
            return d * np.log(np.abs((x[:, None] - a) / (x[:, None] - b))).sum(1)
        diff = H(g0, g1, 4.0) - H(L, R, 1.0)
        print("   r=%d m=%4d (m/2^r=%.1f): sparse %4d, max|H(sigma-1_P)| = %.3f, divided by m/2^r: %.3f" % (r, m, q, m, np.abs(diff).max(), np.abs(diff).max() / q))

print("Part 2: quotient int_I Mf / (int_I |Hf| + int_I f), kernel 1/(x-y)")
rng = np.random.default_rng(11)
n = 256


def hil(f):
    # exact integrals of |Hf| are replaced by a fine midpoint rule; f piecewise constant on n cells
    e = np.arange(n + 1) / n
    return LOG @ f


sub = 6
xx = (np.arange(n * sub) + 0.5) / (n * sub)
e = np.arange(n + 1) / n
LOG = np.log(np.abs((xx[:, None] - e[None, :-1]) / (xx[:, None] - e[None, 1:])))


def quot(f):
    c = np.concatenate([[0], np.cumsum(f)]) / n
    M = np.zeros(n)
    for ln in range(1, n + 1):
        av = (c[ln:] - c[:-ln]) * n / ln
        # interval [i,i+ln): covers cells i..i+ln-1; sliding maximum
        w = np.full(n + ln - 1, -np.inf)
        if ln <= 64 or ln % 4 == 0:
            pad = np.concatenate([np.full(ln - 1, -np.inf), av, np.full(ln - 1, -np.inf)])
            v = np.lib.stride_tricks.sliding_window_view(pad, ln).max(1)
            M = np.maximum(M, v[:n])
    return M.mean() / (np.abs(LOG @ f).mean() + f.mean())


best = 0
for t in range(60):
    kind = t % 4
    if kind == 0:
        f = np.exp(rng.uniform(0.5, 4) * rng.standard_normal(n))
    elif kind == 1:
        f = np.zeros(n)
        f[rng.integers(0, n, rng.integers(1, 12))] = 1
        f += 1e-6
    elif kind == 2:
        x = (np.arange(n) + .5) / n
        f = np.abs(x - rng.random()) ** (-rng.uniform(.3, .99))
    else:
        f = np.ones(1)
        while len(f) < n:
            u = rng.uniform(-.95, .95, len(f))
            f = np.stack([f * (1 + u), f * (1 - u)], 1).ravel()
    v = quot(f)
    for _ in range(60):  # multiplicative local search
        g = f * np.exp(rng.uniform(.2, 2) * np.repeat(rng.standard_normal(2 ** rng.integers(1, 9)), n)[:n] if False else rng.uniform(.1, 1.5) * np.repeat(rng.standard_normal(n // (bl := 2 ** rng.integers(0, 6))), bl))
        q = quot(g)
        if q > v:
            f, v = g, q
    best = max(best, v)
print("   largest quotient found (60 starts with local search, 256 cells): %.3f" % best)
