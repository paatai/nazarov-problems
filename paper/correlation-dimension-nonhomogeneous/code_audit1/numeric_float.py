"""Paper audit 1: floating point falsification tests (evidence only, one process).

I_q(nu, r) is computed from all cylinders of diameter <= r/40; the lower bounds proved in the
paper must lie below the computed values, and the slopes must respect the bounds for D_q^+."""
import numpy as np
from math import log, sqrt, pi, cos, sin

rng = np.random.default_rng(3)


def cyl(maps, p, d):
    """positions f_u(0) and masses of the cylinders with ratio <= d (first time), maps = [(ratio, trans)]."""
    X, R, W = np.zeros(1), np.ones(1), np.ones(1)
    ox, ow = [], []
    while len(X):
        nx, nr, nw = [], [], []
        for (r, t), pi_ in zip(maps, p):
            nx.append(X + R * t); nr.append(R * r); nw.append(W * pi_)
        X, R, W = map(np.concatenate, (nx, nr, nw))
        s = R <= d
        ox.append(X[s]); ow.append(W[s]); X, R, W = X[~s], R[~s], W[~s]
    return np.concatenate(ox), np.concatenate(ow)


def Iq(x, w, r, qs):
    o = np.argsort(x); x, w = x[o], w[o]
    c = np.concatenate([[0.0], np.cumsum(w)])
    m = c[np.searchsorted(x, x + r, 'right')] - c[np.searchsorted(x, x - r, 'left')]
    return [float(np.sum(w * m ** (q - 1))) for q in qs]


def solve(f, lo=0.0, hi=50.0):
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) < 0: lo = m
        else: hi = m
    return lo


tau = lambda maps, p, q: solve(lambda t: sum(a ** q * r ** -t for (r, _), a in zip(maps, p)) - 1)
dim = lambda maps: solve(lambda s: 1 - sum(r ** s for r, _ in maps))


def conv(A, pa, B, pb, t, r, fine=40):
    x, a = cyl(A, pa, r / fine); y, b = cyl(B, pb, r / fine / max(1, abs(t)))
    return (x[:, None] + t * y[None, :]).ravel(), (a[:, None] * b[None, :]).ravel()


print('--- Theorem 1, Remark 4.2: I_q(nu, 2*rho^n) against the lower bound; slopes over the last levels')
B3 = [(1 / 3, 0), (1 / 3, 2 / 3)]
s = dim([(1 / 3, 0), (1 / 3, 0), (.01, 0)])
for name, A, p, qs in (('(a) eps=1/20', [(1 / 3, 0), (1 / 3, 2 / 3), (.25, .375)], [.475, .475, .05], (2,)),
                       ('(b) eps=1/1000', [(1 / 3, 0), (1 / 3, 2 / 3), (.25, .375)], [.4995, .4995, .001], (1.5, 3)),
                       ('(c) c=1/100', [(1 / 3, 0), (1 / 3, 2 / 3), (.01, .5)], [3 ** -s, 3 ** -s, .01 ** s], (2,))):
    for q in qs:
        V = []
        for n in range(2, 8):
            r = 2 * 3.0 ** -n
            v = Iq(*conv(A, p, B3, [.5, .5], 1.0, r, 12), r, [q])[0]
            assert v >= ((p[0] / 2) ** q * (2 + 2 ** q)) ** n; V.append(v)
        bd = (q * log(2 / p[0]) - log(2 + 2 ** q)) / ((q - 1) * log(3))
        S = (tau(A, p, q) + tau(B3, [.5, .5], q)) / (q - 1)
        print(f'{name}, q={q}: sum {S:.4f}, bound {bd:.4f}, slopes', [round(log(V[i + 1] / V[i]) / ((q - 1) * -log(3)), 3) for i in range(2, 5)])
A = [(1 / 20, i / 5) for i in range(3)] + [(1 / 21, .55 + j / 5) for j in range(3)]
B = [(1 / 420, 11 / 400 + j / 100 + i / 5) for i in range(3) for j in range(3)]
s = dim(A); V = []
for n in (1, 2):
    r = 2 * 420.0 ** -n
    v = Iq(*conv(A, [a ** s for a, _ in A], B, [1 / 9] * 9, 1.0, r, 6), r, [2])[0]
    assert v >= (420 ** (-2 * s) * 361 / 81) ** n; V.append(v)
print(f'Remark 4.2: sum {s + log(9) / log(420):.4f}, bound {2 * s - log(361 / 81) / log(420):.4f}, slope between n=1 and 2: {log(V[0] / V[1]) / log(420):.4f}')

print('--- Theorem 2(c): I_q(nu, 2*24^-2k) against the lower bound in the proof of Proposition 9')
B = [(1 / 24, 0), (1 / 24, .5)]
A = [(1 / 16, 0), (1 / 16, .5), (1 / 36, .25), (1 / 36, .75)]
for q in (1.5, 2, 3, 6):
    t = solve(lambda t: 1 - 2 * 4 ** (-1 / q) * (16 ** (-t / q) + 36 ** (-t / q)))
    p = [4 ** (-1 / q) * 16 ** (-t / q)] * 2 + [4 ** (-1 / q) * 36 ** (-t / q)] * 2
    th = (2 + 2 ** q) / 4; tp = (q - 1) * log(2) / log(24)
    bd = (t + tp) / (q - 1) - log(th ** 2 / (2 * th - 1)) / (2 * (q - 1) * log(24))
    row = []
    for k in (1, 2):
        r = 2 * 24.0 ** (-2 * k)
        v = Iq(*conv(A, p, B, [.5, .5], 1.0, r), r, [q])[0]
        lb = 2 * (th - 1) / (2 * th - 1) * (th ** 2 / (2 * th - 1)) ** k * 24 ** (-2 * k * (t + tp))
        assert v >= lb; row.append((v, lb))
    sl = log(row[1][0] / row[0][0]) / ((q - 1) * log(24.0 ** -2))
    print(f'q={q}: sum {(t+tp)/(q-1):.4f}, bound {bd:.4f}, slope between k=1 and 2: {sl:.4f}; I_q/lower bound =',
          [round(a / b, 2) for a, b in row])

print('--- Theorems 4, 5, Corollary 6: ratios 2^-4, 2^-7 | 2^-3, 2^-8, t_* = -521/840 (rho = 2^-11)')
A = [(2.0 ** -4, 1 / 9), (2.0 ** -7, .6)]; B = [(2.0 ** -3, 0), (2.0 ** -8, 5 / 6)]
s, s1 = dim(A), dim(B)
for name, pa, pb, qs in (('natural weights', [r ** s for r, _ in A], [r ** s1 for r, _ in B], (2, 5, 8)),
                         ('weights .3,.7|.6,.4', [.3, .7], [.6, .4], (1.5, 2, 4))):
    for t in (-521 / 840, -0.7071067, 0.8313):
        rs = [2.0 ** -n for n in range(6, 41, 2)]
        V = np.array([Iq(*conv(A, pa, B, pb, t, r), r, qs) for r in rs])
        out = []
        for i, q in enumerate(qs):
            S = (tau(A, pa, q) + tau(B, pb, q)) / (q - 1)
            slope = np.polyfit(np.log(rs[5:]), np.log(V[5:, i]), 1)[0] / (q - 1)
            extra = ''
            if name[0] == 'n':
                L = 11 * log(2); extra = f', Thm 4(a) {s+s1-(log(2+2.0**q)-(s+s1)*L)/((q-1)*L):.4f}'
            out.append(f'q={q}: slope {slope:.4f} (sum {S:.4f}{extra})')
        print(f'{name}, t={t:+.4f}: ' + '; '.join(out))

print('--- Theorem 8, lambda = 1/4 and 3/10, b = 1: slopes over the last 4 levels; bound of draft 1 and log(2^q-1)/(2(q-1)log(1/lam))')
for lam, gam in ((.25, 1.0), (.3, sqrt(2))):
    n = 20
    X, S = np.zeros(1, complex), np.zeros(1, int)
    # f_w(0): append letters on the left: f_1(z) = lam e^{ig} z, f_2(z) = lam e^{-ig} z + 1
    for _ in range(n): X = np.concatenate([lam * np.exp(1j * gam) * X, lam * np.exp(-1j * gam) * X + 1])
    w = np.full(len(X), 1.0 / len(X))
    v = lam * np.exp(1j * gam) - 1; e0 = 1j * v / abs(v)
    s = log(2) / log(1 / lam); qs = (1.5, 2, 3, 6)
    z = [solve(lambda z: (2 ** q - 2) / 4 * z * z - sqrt(max(0, 1 - z * z)), 0, 1) for q in qs]
    d1 = [s - log(1 / a) / ((q - 1) * log(1 / lam)) for a, q in zip(z, qs)]
    d2 = [log(2 ** q - 1) / (2 * (q - 1) * log(1 / lam)) for q in qs]
    R = 1 / (1 - lam)
    lev = [k for k in range(2, 17, 2) if lam ** k * 2 * R > 40 * R * lam ** n]
    for nm, e in (('e_0', e0), ('R_g e_0', e0 * np.exp(1j * gam)), ('generic', np.exp(0.3j))):
        x = (np.conj(e) * X).real
        V = np.array([Iq(x, w, 2 * R * lam ** k, qs) for k in lev])
        if nm == 'e_0':
            for i, q in enumerate(qs):
                th = 2 ** (q - 1)
                for j, k in enumerate(lev): assert V[j, i] >= 2 * (th - 1) / (2 * th - 1) * (2 ** q - 1) ** (-k / 2)
        sl = [log(V[-1, i] / V[-3, i]) / ((q - 1) * log(lam ** 4)) for i, q in enumerate(qs)]
        print(f'lam={lam}, {nm:8s}', ' '.join(f'q={q}: {a:.3f}' for q, a in zip(qs, sl)))
    print(f'   s={s:.4f}; bounds draft 1:', [round(a, 4) for a in d1], ' log(2^q-1) form:', [round(a, 4) for a in d2])

print('--- additions.tex, Theorem 8(c): lambda = 1/40 and 1/10, e = e_0, random gamma, 60-digit integers;')
print('    I_2(Pi_e0 mu, lambda^k) * 3^(k/2) for k = 4, 8, 12, 16, 20 (bounded above and below if D = log 3/(2 log(1/lambda)))')
import mpmath as mp
mp.mp.dps = 60
SC = 2 ** 190
for lam in (mp.mpf(1) / 40, mp.mpf(1) / 10):
    for gam in rng.uniform(0, 2 * pi, 2):
        n, g = 21, mp.mpf(float(gam))
        v = lam * mp.expj(g) - 1; e0 = 1j * v / abs(v)
        # the projection depends only on |S|: enumerate the paths with S >= 0, weight 2^(zeros)/2^n
        term = [[int(mp.re(mp.conj(e0) * lam ** j * mp.expj(g * S)) * SC) for S in range(n + 1)] for j in range(n)]
        pts = {0: [(0, 1)]}
        for j in range(n):
            new = {}
            for S, L in pts.items():
                if S == 0: new.setdefault(1, []).extend((y, 2 * w) for y, w in L)      # letter 1
                else:
                    new.setdefault(S + 1, []).extend(L)                                 # letter 1
                    d = term[j][S]; new.setdefault(S - 1, []).extend((y + d, w) for y, w in L)   # letter 2
            pts = new
        P = sorted(x for L in pts.values() for x in L)
        ys, ws = [y for y, _ in P], [w for _, w in P]
        cum = [0]
        for w in ws: cum.append(cum[-1] + w)
        assert cum[-1] == 2 ** n
        out = []
        for k in (4, 8, 12, 16, 20):
            r, lo, hi, tot, N = int(lam ** k * SC), 0, 0, 0, len(ys)
            for i in range(N):
                while ys[lo] < ys[i] - r: lo += 1
                while hi < N and ys[hi] <= ys[i] + r: hi += 1
                tot += ws[i] * (cum[hi] - cum[lo])
            out.append(round(tot / 4 ** n * 3 ** (k / 2), 3))
        print(f'    lambda=1/{round(1 / float(lam))}, gamma={float(gam):.4f}, {len(ys)} classes:', out)
