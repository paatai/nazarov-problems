# Curated by Paata Ivanisvili
# Hostile search near the sharp case of Lemma 24 (small s2, many teeth): is |U|/|S| <= R(s1-s2,s2,g) always?  Then a random local search over S for |U|/|S| and for max b2/B_2.
import numpy as np, time
from limitproblem import report, solve
from rfun import Rfun, B, R0
rng = np.random.default_rng(4)
for s2, g in ((.005, .05), (.005, .2), (.02, .1)):
    R = Rfun(1-2*s2, s2, g); out = []
    for n in (6, 14, 28):
        for fr in (.8, .9, .97, 1.03):
            rho = fr*R; S = [(i*rho/n, i*rho/n+1/n) for i in range(n)]; u, b2, b1 = report(S, 1-s2, s2, g, h=.12/n if n > 10 else .008, W=.5); out.append((round(u, 3), n, fr))
    print(f's2={s2} g={g}: R = {R:.3f} (R(h) = {R0(2*g/(1-2*s2)):.3f}); |U|/|S| (n, rho/R):', sorted(out, reverse=True)[:5], 'residual', solve.res, flush=True)
t0 = time.time(); top = []
for s2, g in ((.05, .1), (.2, .1), (.02, .05)):
    R = Rfun(1-2*s2, s2, g); B2 = B([(0., 1-s2), (1-s2+g, 1+g)])[1][2][0]; bu = bb = (0,)
    for start in range(3):
        k = int(rng.integers(2, 6)); l = np.exp(rng.uniform(-1.5, 0, k)); ga = np.exp(rng.uniform(-2, .3, k-1)); cur = -1
        for it in range(45):
            l2 = l*np.exp(rng.normal(0, .25, len(l))); g2 = ga*np.exp(rng.normal(0, .25, len(ga)))
            if it == 0: l2, g2 = l, ga
            l2 = l2/l2.sum(); y = 0; S = []
            for i in range(len(l2)): y += g2[i-1] if i else 0; S.append((y, y+l2[i])); y += l2[i]
            if y > 6: continue
            u, b2, b1 = report(S, 1-s2, s2, g, h=.012, W=.8); val = max(u/R, b2/B2); bu = max(bu, (u/R, k)); bb = max(bb, (b2/B2, k))
            if val > cur: cur, l, ga = val, l2, g2
    print(f'local search s2={s2} g={g}: max |U|/(R|S|) = {bu[0]:.3f}, max b2/B_2 = {bb[0]:.3f}   ({time.time()-t0:.0f} s)', flush=True)
