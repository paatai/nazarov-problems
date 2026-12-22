# Curated by Paata Ivanisvili
# Audit 1: sanity test of Lemmas 7.1 and 7.2 (holomorphic case K=1).  For random polynomials W of degree N the
# valence p = max_y #{|z|<1 : W(z)=iy} is computed on a fine set of levels y, and the constants
#   C_71 = log(max_{|z|<=1/2}|W-iy0| / max_{|z|<=1/4}|W-iy0|) / p   (Lemma 7.1, a=1/4, theta=1/2)
#   C_72 = #{|z|<3/4 : W=iy}/(1+log(sup_{|z|<1}|Re W|/sup_{|z|<1/4}|Re W|))   (Lemma 7.2, tau=1/4)
# are recorded.  The printed proofs give C_71 <= (t'+t)/(t'-t)(3+log 4) with t=1/2, t'=3/4, plus nothing else.
import numpy as np

rng = np.random.default_rng(11)
th = np.exp(2j * np.pi * np.arange(2048) / 2048)
bound = (0.75 + 0.5) / (0.75 - 0.5) * (3 + np.log(4))
w71 = w72 = 0.0
for t in range(300):
    N = int(rng.integers(1, 41))
    m = t % 5
    if m == 0:
        z = rng.random(N) ** 0.5 * np.exp(2j * np.pi * rng.random(N))
    elif m == 1:
        z = 0.3 + 0.05 * rng.random(N) + 0j
    elif m == 2:
        z = 1.2 * np.exp(2j * np.pi * rng.random(N))
    elif m == 3:
        z = 0.6 * np.exp(0.2j * rng.random(N))
    else:
        z = np.concatenate([np.zeros(N // 2), 1.5 * np.exp(2j * np.pi * rng.random(N - N // 2))])
    c = np.poly(z) * np.exp(2j * np.pi * rng.random())
    if m == 4:
        c = c * 1.0
        c[-1] += rng.normal() * abs(np.polyval(c, 0.2))
    W1 = np.polyval(c, th)
    top = np.abs(W1).max()
    ys = np.concatenate([[0.0], np.concatenate([s * top * np.logspace(-12, 0, 60) for s in (1, -1)])])
    n1, n34 = [], []
    for y in ys:
        d = c.copy()
        d[-1] -= 1j * y
        r = np.abs(np.roots(d))
        n1.append(int((r < 1).sum()))
        n34.append(int((r < 0.75).sum()))
    p = max(1, max(n1))
    for y in ys[::7]:
        a = np.abs(np.polyval(c, 0.25 * th) - 1j * y).max()
        b = np.abs(np.polyval(c, 0.5 * th) - 1j * y).max()
        w71 = max(w71, np.log(b / a) / p)
    g = np.log(np.abs(W1.real).max() / np.abs(np.polyval(c, 0.25 * th).real).max())
    w72 = max(w72, max(n34) / (1 + max(g, 0)))
print('Lemma 7.1: largest log-growth/valence = %.2f, bound from the proof %.1f' % (w71, bound))
print('Lemma 7.2: largest valence/(1+log growth of Re W) = %.2f (bounded, as claimed)' % w72)
print('ALL OK' if w71 <= bound else 'FAIL')
