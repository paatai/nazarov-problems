# Curated by Paata Ivanisvili
# Blind reconstruction A (N131): numerical evidence only, no proof depends on it.
#  1  delta(E,I) for E an interval: top eigenvalue of time-frequency limiting (Nystrom, high precision) vs. the bounds
#  2  delta(E,I) for E a union of intervals (fragmented) vs. an interval of the same measure, and vs. exp(-pi b |E|)
#  3  the test function of Section 3 of the report (the mean exit times are tested in exit_time.py): closed form via Lommel's theorem, and the ratio tail/total vs. beta^(1/2) e^(-2 beta)
import mpmath as mp, random, math
mp.mp.dps = 25
print('Curated by Paata Ivanisvili\n')

def gl(n):
    x, w = [], []
    for k in range(1, n + 1):
        r = mp.cos(mp.pi * (k - mp.mpf(1) / 4) / (n + mp.mpf(1) / 2))
        for _ in range(60):
            p0, p1 = mp.mpf(1), r
            for j in range(2, n + 1):
                p0, p1 = p1, ((2 * j - 1) * r * p1 - (j - 1) * p0) / j
            dp = n * (r * p1 - p0) / (r * r - 1)
            dr = p1 / dp; r -= dr
            if abs(dr) < mp.mpf(10) ** (-mp.mp.dps + 5): break
        x.append(r); w.append(2 / ((1 - r * r) * dp * dp))
    return x, w

def delta_union(intervals, b, n=40):
    # delta(E,[-b/2,b/2]) = 1 - top eigenvalue of the operator with kernel sin(pi b (x-y))/(pi (x-y)) on L^2(E)
    xs, ws = gl(n); X, W = [], []
    for (l, r) in intervals:
        for xi, wi in zip(xs, ws):
            X.append((l + r) / 2 + (r - l) / 2 * xi); W.append((r - l) / 2 * wi)
    N = len(X); A = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            d = X[i] - X[j]
            k = b if d == 0 else mp.sin(mp.pi * b * d) / (mp.pi * d)
            A[i, j] = mp.sqrt(W[i] * W[j]) * k
    ev = mp.eigsy(A, eigvals_only=True)
    return 1 - max(ev)

print('1. E = interval of length a, I = interval of length 1 (b = 1); delta vs. upper bound shape (ab)^(1/2) e^(-pi ab) and Fuchs: 4 sqrt(pi) c^(1/2) e^(-2c), c = pi ab/2')
for a in (1, 2, 3, 4, 5, 6):
    d = delta_union([(mp.mpf(-a) / 2, mp.mpf(a) / 2)], 1, 26)
    c = mp.pi * a / 2
    print('   a=%d  delta=%s  delta/((1+a)^(1/2)e^(-pi a))=%.4f  delta/(4 sqrt(pi) c^(1/2) e^(-2c))=%.4f' % (a, mp.nstr(d, 6), float(d / (mp.sqrt(1 + a) * mp.e ** (-mp.pi * a))), float(d / (4 * mp.sqrt(mp.pi) * mp.sqrt(c) * mp.e ** (-2 * c)))))

print('2. E = union of intervals of total length a (b = 1): delta(E) / delta(interval of length a)  (>= 1 means the interval concentrates best)')
random.seed(7)
for a in (2, 3, 4):
    dint = delta_union([(mp.mpf(-a) / 2, mp.mpf(a) / 2)], 1, 26)
    worst = None
    for trial in range(6):
        k = random.choice([2, 3])
        lens = [random.random() + 0.2 for _ in range(k)]; s = sum(lens); lens = [mp.mpf(a) * l / s for l in lens]
        gaps = [random.choice([0.05, 0.3, 1.0, 3.0]) * random.random() for _ in range(k - 1)]
        ivs, pos = [], mp.mpf(0)
        for i, l in enumerate(lens):
            ivs.append((pos, pos + l)); pos += l + (gaps[i] if i < k - 1 else 0)
        d = delta_union(ivs, 1, 16)
        r = d / dint
        lb = mp.e ** (-mp.pi * a)
        worst = r if worst is None or r < worst else worst
        print('   a=%d pieces=%d gaps=%s  delta=%s  ratio to interval=%.4f  delta/exp(-pi a)=%.2f' % (a, k, [round(g, 3) for g in gaps], mp.nstr(d, 5), float(r), float(d / lb)))
    print('   a=%d smallest ratio %.4f' % (a, float(worst)))

print('3. test function: f(x) = int_{-1}^1 (1-t^2)^(nu/2) I_nu(beta sqrt(1-t^2)) e^{ixt} dt vs sqrt(2 pi) beta^nu Lambda_{nu+1/2}(x^2-beta^2)')
nu = mp.mpf(-1) / 4; mu = nu + mp.mpf(1) / 2
def Lam(w):
    if w > 0: return mp.besselj(mu, mp.sqrt(w)) / w ** (mu / 2)
    if w < 0: return mp.besseli(mu, mp.sqrt(-w)) / (-w) ** (mu / 2)
    return 1 / (2 ** mu * mp.gamma(mu + 1))
for beta in (mp.mpf(3), mp.mpf(8)):
    for x in (mp.mpf(0.5), beta - 1, beta + mp.mpf(0.3), 2 * beta):
        direct = mp.quad(lambda t: (1 - t * t) ** (nu / 2) * mp.besseli(nu, beta * mp.sqrt(1 - t * t)) * mp.cos(x * t), [-1, 0, 1])
        closed = mp.sqrt(2 * mp.pi) * beta ** nu * Lam(x * x - beta * beta)
        print('   beta=%s x=%s  direct=%s closed=%s' % (mp.nstr(beta, 3), mp.nstr(x, 4), mp.nstr(direct, 12), mp.nstr(closed, 12)))
    tot = 2 * mp.pi * mp.quad(lambda t: ((1 - t * t) ** (nu / 2) * mp.besseli(nu, beta * mp.sqrt(1 - t * t))) ** 2, [-1, 0, 1])
    tail = 2 * mp.quad(lambda y: (mp.sqrt(2 * mp.pi) * beta ** nu * Lam(y * y - beta * beta)) ** 2, [beta, beta + 1, beta + 10, 4 * beta + 50, mp.inf])
    print('   beta=%s  tail/total=%s  divided by beta^(1/2) e^(-2 beta): %.4f' % (mp.nstr(beta, 3), mp.nstr(tail / tot, 6), float(tail / tot / (mp.sqrt(beta) * mp.e ** (-2 * beta)))))
