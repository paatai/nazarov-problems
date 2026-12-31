# Curated by Paata Ivanisvili
# B15, 1.3 Case C: the comb lemma (B10, Lemma 2) with WEDGE teeth, for periodic visited sets.
# Period n, visited tips E (not empty, not all): |w| = prod_{l in E}|zeta-zeta_l|, zeta = exp(zz/n).  Unvisited tips sigma.
# K = {Re zz <= -a} u wedges {2 pi i l - s + i y, |y| <= th*s, 0<=s<=a}.
# gap(point) := max_{sigma} log|w| - log|w(point)|.  The lemma says gap > 0 at every point of K which is not an unvisited tip,
# with a linear lower bound c*s near an unvisited tip.  Printed: the smallest gap/s over the wedge sides and the smallest gap on the body.
import numpy as np, itertools
rng = np.random.default_rng(5)

def setup(n, a, th):
    s = np.concatenate([[1e-4, 1e-3, .01, .03], np.linspace(.08, a, 22)])
    l = np.arange(n)
    side = (2j * np.pi * l[:, None] - s[None, :]).ravel(); dep = np.tile(s, n)
    pts = [side + 1j * th * dep, side - 1j * th * dep] if th > 0 else [side]
    yy = 2 * np.pi * n * (np.arange(12 * n) + .5) / (12 * n); body = -a + 1j * yy
    tips = np.exp(2j * np.pi * l / n)
    W = np.concatenate(pts); S = np.concatenate([dep] * len(pts))
    LW = np.log(np.abs(np.exp(W / n)[:, None] - tips[None, :])); LB = np.log(np.abs(np.exp(body / n)[:, None] - tips[None, :]))
    LT = np.log(np.abs(tips[:, None] - tips[None, :]) + 1e-300)
    return LW, LB, LT, S

def gaps(E, st):
    LW, LB, LT, S = st
    top = LT[~E][:, E].sum(1).max()
    return ((top - LW[:, E].sum(1)) / S).min(), top - LB[:, E].sum(1).max()

print("all visited sets for n <= 11 (up to rotation: node 0 visited), then hill climbing for n = 24, 60")
print("  a   th0  | smallest gap/s on the wedges (n) | smallest gap on the body (n)")
for a in (1.0, 3.0, 6.0):
    for th in (0.0, 0.01, 0.1, 0.3):
        if th * a > 3: continue
        w = (9e9, 0); b = (9e9, 0)
        for n in (3, 5, 7, 9, 11):
            st = setup(n, a, th)
            for bits in itertools.product((False, True), repeat=n - 1):
                E = np.array((True,) + bits)
                if E.all(): continue
                g, h = gaps(E, st); w = min(w, (g, n)); b = min(b, (h, n))
        for n in (24, 60):
            st = setup(n, a, th)
            for start in range(6):
                for which in (0, 1):
                    E = rng.random(n) < rng.uniform(.1, .95); E[0] = True; E[1] = False; cur = gaps(E, st)[which]
                    for it in range(250):
                        F = E.copy(); k = rng.integers(n, size=rng.integers(1, 4)); F[k] = ~F[k]
                        if F.all() or not F.any(): continue
                        v = gaps(F, st)[which]
                        if v < cur: E, cur = F, v
                    if which == 0: w = min(w, (cur, n))
                    else: b = min(b, (cur, n))
        print("%4.0f %5.2f | %12.4f (n=%d) | %12.4f (n=%d)" % (a, th, w[0], w[1], b[0], b[1]), flush=True)
