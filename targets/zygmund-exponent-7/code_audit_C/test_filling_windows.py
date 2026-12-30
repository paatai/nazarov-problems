# Curated by Paata Ivanisvili
# Audit of constructor_C.md: combinatorics of Step 5 (alpha),(beta),(P1),(P3) and of the window selection in (d) of Section 4 (circle).
import numpy as np, math
rng = np.random.default_rng(2)

def merge(iv):
    iv = sorted([list(x) for x in iv if x[1] > x[0]]); out = []
    for a, b in iv:
        if out and a <= out[-1][1] + 1e-15: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
def cut(iv, lo, hi): return merge([(max(a, lo), min(b, hi)) for a, b in iv])
def meas(iv): return sum(b - a for a, b in iv)

def filling(trials=60):
    worstP3, worstTot, badP1 = 0, 0, 0
    for _ in range(trials):
        T0 = 2.0 ** -18; steps = 12; eta = 0.05 / (8 * steps); nb = 4.0       # b_k = nb*T_k  (n^4 in the text; a smaller factor is a harder test)
        # U_0: random union of grid cells of length T0, clustered at many scales
        cells = set()
        for s in range(18):
            for _ in range(int(rng.integers(1, 40))):
                L = 2 ** s; c = int(rng.integers(0, 2 ** 18)); w = max(1, int(L * rng.uniform(0, .05)))
                cells.update(range(c, min(c + w, 2 ** 18)))
        U = merge([(c * T0, (c + 1) * T0) for c in cells]); U0 = meas(U)
        lam = max(meas(cut(U, 0, d)) / d for d in np.geomspace(T0, 1, 400)) * 1.02; lo, hi = nb * T0, 1 - nb * T0; U = cut(U, lo, hi); T = T0
        for k in range(steps):
            lo1, hi1 = nb * 2 * T, 1 - nb * 2 * T; Uc = cut(U, lo1, hi1)
            known = []; p = lo1
            for a, b in Uc:
                if a > p: known.append((p, a))
                p = b
            if p < hi1: known.append((p, hi1))
            T1 = 2 * T; drop = [x for x in known if x[1] - x[0] < eta * T1]; Un = merge(Uc + drop)
            Un = [x for x in Un if (x[1] - x[0] > T1) or x[0] <= lo1 + 1e-15 or x[1] >= hi1 - 1e-15]
            U, T = Un, T1
            for a, b in U:
                if a > lo1 + 1e-15 and b < hi1 - 1e-15 and b - a < T1 * (1 - 1e-9): badP1 += 1
            for d in np.geomspace(nb * T, 1, 60):
                worstP3 = max(worstP3, meas(cut(U, 0, d)) / (math.exp(2 * eta * (k + 1)) * (lam * d + 8 * eta * T)))
            worstTot = max(worstTot, meas(U) / (math.exp(2 * eta * (k + 1)) * (U0 + 8 * eta * T)))
    return worstP3, worstTot, badP1

def windows(trials=400):
    # H is replaced by a density 0 <= h <= 1 on 2^15 cells of the circle (the selection uses only averages); omega = 2^-12/32.
    G = 2 ** 15; fails = 0; maxsteps = 0; maxdist = 0; tot = 0; kinds = {'I': 0, 'II': 0}; om = 2.0 ** -12 / 32; hist = {}
    for _ in range(trials):
        h = np.zeros(G); x = G // 2; mode = rng.random()
        if mode < .5:                                      # density growing like a power of the distance to x
            d = np.abs(np.arange(G) - x) / G; h = np.minimum(1, 10 ** rng.uniform(-6, 1) * (d / .5) ** rng.uniform(.3, 6)); h *= rng.random(G) < rng.uniform(.05, 1)
        else:
            for s in range(3, 14):
                c = int(rng.integers(0, G)); L = 2 ** s; h[(c + np.arange(L)) % G] = np.maximum(h[(c + np.arange(L)) % G], 10 ** rng.uniform(-7, 0))
            r0 = int(rng.integers(1, 40)); h[x - r0:x + r0 + 1] = 0
        cs = np.concatenate([[0], np.cumsum(np.tile(h, 3))]); dens = lambda a, L: (cs[a + G + L] - cs[a + G]) / L
        sigma = int(G * rng.choice([.01, .05, .2, .45])); lim = max(5, sigma // 50)
        r = np.arange(1, G // 2); dd = (cs[x + G + r + 1] - cs[x + G - r]) / (2 * r + 1); bad = np.where(dd > om)[0]
        if len(bad) == 0 or r[bad[0]] > sigma or bad[0] == 0: continue
        s = int(r[bad[0]])
        if 2 * s + 1 <= lim: a, L = x - s, 2 * s + 1
        else: L = lim; st = np.arange(x - s, x + s + 2 - L); a = int(st[np.argmax((cs[st + G + L] - cs[st + G]) / L)])
        if dens(a, L) >= 1e-3 or dens(a, L) < om / 2: continue   # artefact of the grid: density jumps by more than a factor within one cell
        steps = 0; tot += 1; ok = None
        while ok is None:
            q = dens(a, L); q5 = dens(a - 2 * L, 5 * L)
            if q5 <= 10 * q: ok = 'I'; break
            if 5 * L <= lim: a2, L2 = a - 2 * L, 5 * L
            else: a2, L2 = max((a + j * L for j in range(-2, 3)), key=lambda z: dens(z, L)), L
            if dens(a2, L2) <= 10 * q * (1 - 1e-9): ok = 'ERROR growth'; break
            if dens(a2, L2) >= 1e-3: ok = 'II' if q5 >= 2e-4 else 'ERROR II'; break
            a, L = a2, L2; steps += 1
        if ok.startswith('ERR'): fails += 1
        else: kinds[ok] += 1
        hist[steps] = hist.get(steps, 0) + 1; maxsteps = max(maxsteps, steps); maxdist = max(maxdist, max(0, a - x, x - a - L + 1) / L)
    return tot, fails, maxsteps, maxdist, kinds, dict(sorted(hist.items()))
print('Step 5: worst |U_k cap [p,p+d]| / bound(P3) = %.3f, worst |U_k| / bound = %.3f (claims <= 1), violations of (P1): %d' % filling())
print('(d): points tested %d, errors %d, largest number of steps %d, largest dist(x,Q)/|Q| %.1f, types %s, steps histogram %s' % windows())
