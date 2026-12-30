# Curated by Paata Ivanisvili
# Hostile audit, inequality (5.2) for WORST-CASE cubes of type G(s): phi = y_1 + H(y,y)/2 with operator norm |H| = s and
# H(e1,e1)+H(xi,xi) = s^{3/2} exactly (the smallest allowed value).  For random points x in the cube (ridges, cut-off zone, corners)
# the minimum of [D^2 phi'(x)(e',e') + D^2 phi'(x)(xi',xi')]/s^{3/2} is taken over e' = direction of grad phi' at x and over
# e' = e1 + 3 s sqrt(n) * random unit vector (the directions e_{Q'} that occur in Lemma R).  Claim of the lemma: >= 1/2 for s <= s_*(n).
import random, sys
from mpmath import mp, mpf, sqrt, nint
mp.dps = 260
random.seed(17)
H12 = mpf(1) / 2
c0 = mpf(35) / 32
def rnd(a, b): return mpf(a) + (mpf(b) - mpf(a)) * mpf(random.random())
def dot(u, v): return sum(p * q for p, q in zip(u, v))
def unit(u):
    r = sqrt(dot(u, u)); return [p / r for p in u]
def T1(u):
    return mpf(0) if u <= -1 else mpf(1) if u >= 1 else H12 + c0 * (u - u**3 + 3 * u**5 / 5 - u**7 / 7)
def T2(u):
    P = lambda v: v / 2 + c0 * (v**2 / 2 - v**4 / 4 + v**6 / 10 - v**8 / 56)
    return mpf(0) if u <= -1 else u if u >= 1 else P(u) - P(mpf(-1))
def g012(t, sig):
    r = t - nint(t); u = r / sig
    return (r + H12)**2 / 2 - sig * T2(u) - mpf(1) / 24, r + H12 - T1(u), 1 - (c0 * (1 - u * u)**3 / sig if abs(u) < 1 else 0)
def step(u):
    if u <= 0: return mpf(0), mpf(0), mpf(0)
    if u >= 1: return mpf(1), mpf(0), mpf(0)
    q = u * (1 - u); return 140 * (u**4 / 4 - 3 * u**5 / 5 + u**6 / 2 - u**7 / 7), 140 * q**3, 420 * q**2 * (1 - 2 * u)
def cut(x, sig):
    f, f1, f2 = step(((1 - sig / 2) / 2 - abs(x)) * 4 / sig); s = -1 if x > 0 else 1
    return f, f1 * s * 4 / sig, f2 * (4 / sig)**2

def run(n, s, N):
    sig, w = s**mpf('0.1'), s**mpf('0.75'); worst = None
    for it in range(N):
        # random orthonormal frame (e1, xi, e2, ...), so that the cut-off (a product in the cube coordinates) is seen from all directions
        fr = []
        while len(fr) < n:
            v = [rnd(-1, 1) for _ in range(n)]
            for _ in range(2):
                for u in fr: c = dot(v, u); v = [p - c * q for p, q in zip(v, u)]
            if dot(v, v) > mpf('1e-3'): fr.append(unit(v))
        e1, xi, e2 = fr[0], fr[1], fr[2]
        # Hessian in the frame: block on (e1,xi): [[-c, d],[d, c+s^{3/2}]], the rest random; scaled to norm <= s
        c = rnd(-1, 1) * s * mpf('0.6'); K = [[mpf(0)] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n): K[i][j] = K[j][i] = rnd(-1, 1) * s / (2 * n)
        K[0][0] = -c; K[1][1] = c + s**mpf('1.5'); K[0][1] = K[1][0] = rnd(-1, 1) * s * mpf('0.3')
        H = [[sum(K[a][b] * fr[a][i] * fr[b][j] for a in range(n) for b in range(n)) for j in range(n)] for i in range(n)]
        z = [rnd(-.49, .49) for _ in range(n)]; mode = it % 4
        if mode in (1, 3): k = random.randrange(n); z[k] = random.choice([-1, 1]) * (1 - sig * rnd(.5, 1)) / 2
        if mode == 2: z = [random.choice([-1, 1]) * (1 - sig * rnd(.5, 1)) / 2 for _ in range(n)]
        t = dot(z, e2) / w; sh = (nint(t) + sig * rnd(-1, 1) - t) * w if mode != 3 else mpf(0)
        z = [p + sh * q for p, q in zip(z, e2)]
        g0, g1, g2 = g012(dot(z, e2) / w, sig); g0 = random.choice([-1, 1]) * max(abs(g0), mpf(1) / 12)      # |g| at its largest value
        cs = [cut(p, sig) for p in z]
        def pr(o):
            v = mpf(1)
            for c_, k_ in zip(cs, o): v *= c_[k_]
            return v
        chi = pr([0] * n); d = [pr([int(i == j) for j in range(n)]) for i in range(n)]
        P0, P1, P2 = s**mpf('1.75') * g0, s * g1, s**mpf('0.25') * g2
        G = [e1[i] + sum(H[i][j] * z[j] for j in range(n)) + P0 * d[i] + chi * P1 * e2[i] for i in range(n)]
        M = [[H[i][j] + P0 * pr([int(k == i) + int(k == j) for k in range(n)]) + P1 * (d[i] * e2[j] + d[j] * e2[i]) + chi * P2 * e2[i] * e2[j] for j in range(n)] for i in range(n)]
        r = unit([rnd(-1, 1) for _ in range(n)])
        for ep in (unit(G), unit([p + 3 * s * sqrt(mpf(n)) * q for p, q in zip(e1, r)])):
            b = dot(xi, ep); v = unit([p - b * q for p, q in zip(xi, ep)])
            Jv = sum(M[i][j] * (ep[i] * ep[j] + v[i] * v[j]) for i in range(n) for j in range(n)) / s**mpf('1.5')
            if worst is None or Jv < worst[0]: worst = (Jv, mode)
    return worst

print('%3s %8s %12s   (mode of the worst point: 0 ridge, 1 ridge+cut-off, 2 ridge+corner, 3 cut-off)' % ('n', 's', 'min sum/s^1.5'))
for n in (3, 4, 5):
    for e in (40, 60, 80, 120):
        r = run(n, mpf(10)**-e, int(sys.argv[1]) if len(sys.argv) > 1 else 300); print('%3d %8s %12s   %d' % (n, '1e-%d' % e, mp.nstr(r[0], 6), r[1]), flush=True)
