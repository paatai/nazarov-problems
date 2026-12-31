# Curated by Paata Ivanisvili
"""Lemma 4.6 again, in 50 digits: random points, optimisation from many starts, every intermediate identity of the proof."""
import mpmath as mp, random
mp.mp.dps = 50
random.seed(3)

def a(D): return 2 * mp.sqrt(D * (1 + D)) / (1 + 2 * D)

def ratio(mu, pi0, g, f):
    v = f * pi0; A1 = v * (pi0 - v); tau = g + v; A2 = tau * (tau + mu)
    return (pi0 * mp.sqrt(A2 / A1) - mu * mp.sqrt(A1 / A2)) / (tau + mu / 2) / (2 * a(g / (mu + pi0)))

print("point of the float optimiser:", mp.nstr(ratio(mp.mpf(10) ** mp.mpf('14.69946895'), mp.mpf(1), mp.mpf(10) ** mp.mpf('0.03491379'), 1 / (1 + mp.e ** mp.mpf('0.32687945'))), 20))
mn = mp.mpf(9)
for _ in range(10000):
    f = 1 / (1 + mp.mpf(10) ** random.uniform(-6, 6)) if random.random() < .5 else mp.mpf(random.random())
    q = ratio(mp.mpf(10) ** random.uniform(-8, 8), mp.mpf(10) ** random.uniform(-3, 3), mp.mpf(10) ** random.uniform(-9, 6), f)
    mn = min(mn, q)
print("min ratio over 10000 random points (50 digits):", mp.nstr(mn, 20))
# the identities of the proof
worst = mp.mpf(0); lowest = mp.mpf(9)
for _ in range(3000):
    mu, pi0, g = [mp.mpf(10) ** random.uniform(-3, 3) for _ in range(3)]
    v = pi0 * mp.mpf(random.random()); tau = g + v; L = mu + pi0
    ga, be = mu / 2, pi0 / 2; T = tau + ga; m0 = g + L / 2
    al = mp.asin(ga / T); de = mp.asin((T - m0) / be); r = be / T
    A1 = v * (pi0 - v); A2 = tau * (tau + mu)
    Lam = mp.cos(al) / mp.cos(de) - r * mp.tan(al) * mp.cos(de)
    half = (pi0 * mp.sqrt(A2 / A1) - mu * mp.sqrt(A1 / A2)) / (tau + mu / 2) / 2
    w = (mp.sin(al) + r) / (1 - r * mp.sin(de))
    worst = max(worst, abs(half / Lam - 1), abs(a(g / L) ** 2 - (1 - w * w)) / (1 - w * w))
    if de >= 0:
        th = al
    else:
        dp = -de; s = mp.sin(dp)
        vp = mp.sin((al + dp) / 2) / mp.cos((al - dp) / 2)
        assert 0 < vp < 1
        th = 2 * mp.atan(vp)
        r1 = (1 - mp.sin(al)) / (1 - s)
        assert 0 <= r <= r1
        FF = lambda r: mp.cos(th) * (mp.cos(al) / mp.cos(dp) - r * mp.tan(al) * mp.cos(dp)) + mp.sin(th) * (mp.sin(al) + r) / (1 + r * s) - 1
        worst = max(worst, abs(FF(mp.mpf(0))))
        LL = (1 - mp.sin(al)) * (1 - s * mp.sin(al)) / mp.cos(al) / mp.cos(dp)
        worst = max(worst, abs(LL / (mp.cos(al) / mp.cos(dp) - r1 * mp.tan(al) * mp.cos(dp)) - 1))
        worst = max(worst, abs((1 - mp.sin(th)) / mp.cos(th) / ((1 - mp.sin(al)) / mp.cos(al) * (1 - s) / mp.cos(dp)) - 1))
        lowest = min(lowest, FF(r1))
    lowest = min(lowest, Lam - (1 - w * mp.sin(th)) / mp.cos(th))
print("identities of the proof, max error:", mp.nstr(worst, 5), "   min of Lambda-(1-w sin th)/cos th and F(r1):", mp.nstr(lowest, 5))
# coordinate search for the infimum
best = mp.mpf(9)
for _ in range(5):
    x = [mp.mpf(random.uniform(-4, 4)), mp.mpf(random.uniform(-4, 4)), mp.mpf(random.uniform(-4, 4))]
    F = lambda x: ratio(mp.mpf(10) ** x[0], mp.mpf(1), mp.mpf(10) ** x[1], 1 / (1 + mp.mpf(10) ** x[2]))
    st = mp.mpf(1); cur = F(x)
    while st > mp.mpf(10) ** -5:
        moved = False
        for i in range(3):
            for s in (st, -st):
                y = list(x); y[i] += s
                if abs(y[0]) > 9 or abs(y[1]) > 9 or abs(y[2]) > 9: continue
                c = F(y)
                if c < cur: x, cur, moved = y, c, True
        if not moved: st /= 2
    if cur < best: best, arg = cur, x
print("infimum found:", mp.nstr(best, 25), "at", [mp.nstr(t, 6) for t in arg])
