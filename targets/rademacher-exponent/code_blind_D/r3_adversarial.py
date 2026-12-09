"""R3 adversarial: E_omega = union of s arcs of equal length L at positions rotated uniformly with omega
(nw equiprobable atoms), so every shift of I is equally good: P{I+t in E_omega} ~ nu - s|I|.
Report the best P(X)/nu over shifts for |I| = ceil(M nu/(4s)) cells (blind bound) and |I| = ceil(M nu/(5s)) (stated)."""
import numpy as np, math
rows = []
for (M, s, nw, L) in [(400, 1, 400, 40), (400, 2, 400, 20), (600, 3, 600, 10), (1000, 4, 1000, 5), (1000, 1, 1000, 2),
                      (1200, 5, 1200, 60)]:
    sec = np.zeros((nw, M), bool)
    for w in range(nw):
        base = (w * M) // nw
        for r in range(s):
            start = base + r * (M // s)
            sec[w, (start + np.arange(L)) % M] = True
    nu = sec.mean()
    res = {}
    for name, den in (('blind nu/(4s)', 4), ('stated nu/(5s)', 5)):
        ell = max(1, math.ceil(M * nu / (den * s)))
        best = max(sec[:, (t + np.arange(ell)) % M].all(1).mean() for t in range(M))
        res[name] = (ell, round(best / nu, 4))
    rows.append(f'M={M} s={s} L={L} nu={nu:.4f} ' + str(res))
    print(rows[-1], flush=True)
open(__file__.replace('.py', '.txt'), 'w').write('\n'.join(rows) + '\n')
