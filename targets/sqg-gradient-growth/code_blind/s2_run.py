"""S2 evidence: critical SQG runs from random smooth data at prescribed half-oscillation m; record sup|grad theta| (sup over a
4x spectrally refined grid) and report the largest relative increase between consecutive records."""
import numpy as np
from spec import Grid, rk4, gradmax

rng = np.random.default_rng(7)
N = 64
g = Grid(N)


def random_datum(K0=6, decay=1.0):
    F = np.zeros((N, N), dtype=complex)
    sel = (np.abs(g.k1) <= K0) & (np.abs(g.k2) <= K0) & (g.kk > 0)
    F[sel] = (rng.standard_normal(sel.sum()) + 1j * rng.standard_normal(sel.sum())) * g.kk[sel] ** (-decay)
    th = g.ifft(F)
    return th - th.mean()


def run(th0, T=2.0, dt=2e-3, every=10):
    F = g.fft(th0)
    rec = [gradmax(g, F, refine=4 * N)]
    nblocks = int(round(T / (dt * every)))
    for b in range(nblocks):
        F = rk4(g, F, dt, every)
        rec.append(gradmax(g, F, refine=4 * N))
    rec = np.array(rec)
    incr = np.max(np.diff(rec) / rec[:-1])
    return rec, incr


for m in [0.11, 1.0, 4.0]:
    worst = -np.inf
    ratios = []
    for trial in range(4):
        th = random_datum()
        th *= m / (0.5 * (th.max() - th.min()))
        rec, incr = run(th)
        worst = max(worst, incr)
        ratios.append(rec.max() / rec[0])
    print(f"m={m:5.2f}: largest relative increase of sup|grad| between records = {worst:+.3e};"
          f"  max_t sup|grad|/sup|grad0| per trial = {np.round(ratios, 4)}")
