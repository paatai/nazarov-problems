import time, numpy as np
from strong2d import strong_bracket, e_bracket, touches, square_exact_e
for n, margin in ((16, 40), (64, 150)):
    N = n + 2 * margin
    f = np.zeros((N, N)); f[margin:margin + n, margin:margin + n] = 1.0
    t0 = time.time(); lo, hi = strong_bracket(f); dt = time.time() - t0
    ts = np.array([0.95, 0.9, 0.8, 0.6, 0.4, 0.3])
    elo, ehi = e_bracket(lo, hi, n * n, ts)
    print(f"square n={n} N={N} [{dt:.1f}s]")
    for t, a, b in zip(ts, elo, ehi):
        print(f"   t={t}: e_low={a:.4f}  exact={square_exact_e(n, t):.4f}  e_up={b:.4f}  touch={touches(hi, t)}")
