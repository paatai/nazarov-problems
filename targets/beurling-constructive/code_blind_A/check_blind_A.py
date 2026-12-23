# Curated by Paata Ivanisvili
"""Sanity checks for blind reconstruction A (evidence only, never proof).

1. Lemma 1: crude Remez inequality, random polynomials and random unions of intervals.
2. Lemma 4: spreading of sublevel sets {|Q| <= e^-B} -> {|Q| <= e^{-B/4}}, deg Q <= B/10,
   sublevel sets computed from the real roots of |Q|^2 - e^{-2s} in high precision.
3. P2(a): the infinite-convolution construction for one concrete sequence lambda.
4. P2(b): S(infinity) against loglog(1/delta).
"""
import numpy as np
import mpmath as mp

rng = np.random.default_rng(20261221)
mp.mp.dps = 160


def polymul(a, b):
    out = [mp.mpc(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def from_roots(zs):
    c = [mp.mpc(1)]
    for z in zs:
        c = polymul(c, [mp.mpc(1), -mp.mpc(z)])
    return c


def ev(c, x):
    s = mp.mpc(0)
    for a in c:
        s = s * x + a
    return s


def sublevel(c, s, lo=0, hi=1):
    """Intervals of {x in [lo,hi]: |Q(x)| <= e^-s}."""
    cc = [mp.conj(a) for a in c]
    sq = [mp.re(a) for a in polymul(c, cc)]
    sq[-1] -= mp.e ** (-2 * mp.mpf(s))
    roots = mp.polyroots(sq, maxsteps=500, extraprec=400)
    pts = sorted([mp.re(r) for r in roots if abs(mp.im(r)) < mp.mpf(10) ** (-60) and lo < mp.re(r) < hi])
    pts = [mp.mpf(lo)] + pts + [mp.mpf(hi)]
    lev = mp.e ** (-mp.mpf(s))
    return [(a, b) for a, b in zip(pts, pts[1:]) if b > a and abs(ev(c, (a + b) / 2)) <= lev]


def meas(iv):
    return sum((b - a for a, b in iv), mp.mpf(0))


def supnorm(c, lo=0.0, hi=1.0, n=4001):
    x = np.linspace(lo, hi, n)
    cn = np.array([complex(a) for a in c])
    return np.abs(np.polyval(cn, x)).max()


def check_lemma1(trials=300):
    worst = 0.0
    for _ in range(trials):
        m = int(rng.integers(1, 9))
        z = rng.uniform(-0.2, 1.2, m) + 1j * rng.normal(0, 0.2, m)
        c = np.poly(z)
        k = int(rng.integers(1, 5))
        ends = np.sort(rng.uniform(0, 1, 2 * k))
        x = np.linspace(0, 1, 20001)
        inG = np.zeros_like(x, dtype=bool)
        for i in range(k):
            inG |= (x >= ends[2 * i]) & (x <= ends[2 * i + 1])
        G = float(np.sum(ends[1::2] - ends[::2]))
        if G < 5e-3 or inG.sum() < 20:
            continue
        v = np.abs(np.polyval(c, x))
        worst = max(worst, np.log(v.max() / v[inG].max()) / (m * np.log(2 * np.e / G)))
    print(f"[1] Lemma 1: max of log(sup_J/sup_G)/(m log(2e|J|/|G|)) = {worst:.3f} (must be <= 1)")


def check_lemma4(trials=250):
    w2, w3, n2, n3, bad = mp.inf, mp.inf, 0, 0, 0
    for _ in range(trials):
        m = int(rng.integers(1, 6))
        B = float(max(15.0, 10 * m) * rng.uniform(1.0, 1.8))
        # clustered zeros: groups of zeros near a few centres, at random small distances
        g = int(rng.integers(1, m + 1))
        cen = rng.uniform(0, 1, g)
        z = []
        for _i in range(m):
            off = 10 ** (-rng.uniform(1, 9))
            if rng.uniform() < 0.6:   # real zero, so that the small sublevel set is not empty
                z.append(cen[int(rng.integers(0, g))] + off * rng.choice([-1.0, 1.0]))
            else:
                z.append(cen[int(rng.integers(0, g))] + off * np.exp(2j * np.pi * rng.uniform()))
        c = from_roots(z)
        nrm = mp.mpf(3) / mp.mpf(supnorm(c) * 1.0001)
        c = [a * nrm for a in c]
        G = meas(sublevel(c, B))
        F = meas(sublevel(c, B / 4))
        if G <= 0:
            continue
        n2 += 1
        w2 = min(w2, F / min(1, 2 * G))
        if G <= mp.mpf(16) ** (-4):
            n3 += 1
            w3 = min(w3, F / (G ** (mp.mpf(7) / 8) / 6))
        if G >= 0.5 and supnorm(c, -1.0, 2.0) > np.exp(-B / 4):
            bad += 1
    print(f"[2] Lemma 4(2): {n2} cases, min |F|/min(|J|,2|G|) = {mp.nstr(w2, 5)} (must be >= 1)")
    print(f"    Lemma 4(3): {n3} cases, min |F|/(delta^(7/8)/6) = {mp.nstr(w3, 5)} (must be >= 1); failures of (1): {bad}")


def check_P2a():
    n0, Lam = 512, 25.0
    lam = lambda n: 5.0 * np.sqrt(n / n0)
    n1 = next(n for n in range(n0, 10 ** 6) if lam(n) >= Lam)
    mu = lambda n: min(lam(n), Lam, n)
    N = np.arange(n0, 4 * 10 ** 6)
    S = float(np.sum(np.minimum(np.minimum(lam(N), Lam), N) / N.astype(float) ** 2))
    k0 = int(np.floor(np.log2(n0)))
    K = 60
    pk = {k: int(np.ceil(2 * mu(2 ** (k + 1)))) + 2 * k + 10 for k in range(k0, K)}
    ak = {k: np.e * 2.0 ** (-k) for k in range(k0, K)}
    sigma = sum(pk[k] * ak[k] for k in pk)
    j = np.arange(0, n1 + 1, dtype=float)
    G = np.ones_like(j)
    for k in pk:
        G *= np.sinc(ak[k] * j / np.pi) ** pk[k]
    M = 2 ** 17
    a = np.zeros(M)
    a[0] = G[0]
    a[1:n1 + 1] = G[1:]
    a[M - n1:] = G[1:][::-1]
    h = np.real(np.fft.fft(a)) / (2 * np.pi)
    x = 2 * np.pi * np.arange(M) / M
    far = (x >= np.pi / 2) & (x <= 3 * np.pi / 2)
    f = h / np.abs(h).max()
    tail = np.concatenate([np.cumsum(G[::-1])[::-1][1:], [0.0]]) * 2 / (2 * np.pi) / np.abs(h).max()
    ns = np.arange(n0, n1)
    margin = float(np.min(-np.log(np.maximum(tail[ns], 1e-300)) - lam(ns)))
    print(f"[3] P2(a): S(Lambda) = {S:.4f}, support radius sigma = {sigma:.4f} (<= pi/2 = {np.pi / 2:.4f}), deg f = {n1}")
    print(f"    max |f| on pi/2<=|x|<=pi: {np.abs(f[far]).max():.2e}, e^-Lambda = {np.exp(-Lam):.2e};"
          f" min over n of log(1/tail_n) - lambda_n = {margin:.2f} (must be >= 0)")


def check_P2b():
    print("[4] P2(b): delta, S(inf), loglog(1/delta)")
    for e in (3, 10, 30, 100, 300):
        L = 2.0 * e * np.log(10)
        N = np.arange(1, 10 ** 6)
        S = float(np.sum(np.minimum(L, N) / N.astype(float) ** 2) + L / 10 ** 6)
        print(f"    1e-{e:<4d} {S:8.4f} {np.log(e * np.log(10)):8.4f}")


if __name__ == "__main__":
    check_lemma1()
    check_lemma4()
    check_P2a()
    check_P2b()
