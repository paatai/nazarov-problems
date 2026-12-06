"""Exp 01: basic front f == 1, zero data. Measure peak overshoot, speed; check dt and integrator."""
import numpy as np, time
from core import rk4_run, rk4_snap, scipy_check

N = 600
T = 200.0
u0 = np.zeros(N)
fv = np.array([1.0])
for dt in [0.02, 0.01, 0.005]:
    t0 = time.time()
    u, s, js, ts, mw = rk4_run(u0, fv, 1.0, T, dt, 1, N - 1)
    print(f"dt={dt}: sup={s:.10f} at j={js} t={ts:.2f}; max at last site {mw:.3e}; time {time.time()-t0:.2f}s")

snaps, times, maxt, argmaxt = rk4_snap(u0, fv, 1.0, T, 0.01, 1, 20)
for i in range(0, len(times), 2):
    p = snaps[i]
    jm = np.argmax(p)
    front = np.argmax(p < 0.5) if np.any(p < 0.5) else -1
    print(f"t={times[i]:6.1f} max={p.max():.6f} at j={jm}, front(u<0.5) j={front}, u0={p[0]:.4f} u1={p[1]:.4f}")
# asymptotic overshoot: running max of max over j in late times
steps = len(maxt)
print("late max over j (t in [150,200]):", maxt[int(150/0.01):].max(), maxt[int(150/0.01):].min())
# front speed
i1, i2 = 10, 20
f1 = np.argmax(snaps[i1] < 0.5); f2 = np.argmax(snaps[i2] < 0.5)
print("front speed approx", (f2 - f1) / (times[i2] - times[i1]))
# profile around the front at final time
p = snaps[-1]; jm = np.argmax(p)
print("profile near peak:", np.round(p[jm-8:jm+6], 4))
t0 = time.time()
uS, sS = scipy_check(np.zeros(300), fv, 1.0, 100.0, bc=1)
u, s, js, ts, mw = rk4_run(np.zeros(300), fv, 1.0, 100.0, 0.01, 1, 299)
print(f"scipy DOP853 sup={sS:.10f}  rk4 sup={s:.10f}  max|diff final|={np.abs(uS-u).max():.2e}  ({time.time()-t0:.1f}s)")
