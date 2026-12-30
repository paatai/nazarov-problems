# Curated by Paata Ivanisvili
# Three intervals: adversarial search over S (|S| = 1, up to 5 components) for the largest slope of log|F_i|/(pi t), i >= 2, between t = 7 and t = 13, against min of Theorem 1 (a), (b).
import sys
from check_exact import *
rng = np.random.default_rng(3); lim = float(sys.argv[1]); T1, T2 = 7., 13.
for name, C in (('K1 in the middle', [[(.27, .87)], [(0., .22)], [(.95, 1.13)]]), ('K2, K3 close together, far from K1', [[(0., .6)], [(.8, 1.)], [(1.04, 1.24)]]), ('equal lengths 1/3, gaps .08', [[(0., 1/3)], [(1/3+.08, 2/3+.08)], [(2/3+.16, 1.16)]])):
    A = partA(C); Bb = bestB(C); ub = [min(a, Bb[0]) for a in A]; best = (-9,); cur = -9; l, ga = np.ones(3), np.full(2, .3); cnt = 0; tl = time.time(); ex = -9
    while time.time()-tl < lim:
        if cnt < 6: l2 = None; S = [(0., 1.)] if cnt == 0 else mk(np.ones(cnt), np.full(max(cnt-1, 1), .6/cnt))
        else:
            l2, g2 = l*np.exp(rng.normal(0, .3, len(l))), ga*np.exp(rng.normal(0, .4, len(ga)))
            if rng.random() < .15 and len(l2) < 5: l2 = np.append(l2, l2.mean()); g2 = np.append(g2, .2)
            S = mk(l2, g2)
        cnt += 1
        if S[-1][1] > 3: continue
        v1, v2 = parts(S, C, T1), parts(S, C, T2); q = [(b-a)/(math.pi*(T2-T1))/u for a, b, u in zip(v1, v2, ub)]; ex = max(ex, max(b-math.pi*T2*u for b, u in zip(v2, ub))); m = max(q)
        if m > best[0]: best = (m, q.index(m)+2, [(round(a, 3), round(b, 3)) for a, b in S])
        if l2 is not None and m > cur: cur, l, ga = m, l2, g2
    print(f'{name}: bounds (a) {[round(a, 4) for a in A]}, (b) {Bb[0]:.4f} at tau_* = {Bb[1]:.3f}, Cor. 2 {cor2(C)[0]:.4f}; {cnt} sets S: largest slope/bound = {best[0]:.3f} (component {best[1]}), largest excess log|F_i|-pi t*bound at t = 13: {ex:.1f}; S = {best[2]}', flush=True)
