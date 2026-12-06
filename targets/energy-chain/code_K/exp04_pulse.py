"""Exp 04: does a localized pulse grow by sweeping a background (snowplow)?  Data: u_j = b (all j, f = b^2 so the
boundary is in equilibrium) plus a block of width w of value A at sites [J, J+w). By scaling only A/b matters
(for fixed shape). Track max_j u_j(t) over long times."""
import numpy as np
from core import rk4_snap

T, dt = 300.0, 0.02
for (A, b, w) in [(1.0, 0.0, 1), (1.0, 0.0, 5), (1.0, 0.0, 20), (1.0, 0.1, 1), (1.0, 0.3, 1), (1.0, 0.5, 1),
                  (1.0, 0.3, 5), (1.0, 0.5, 5), (1.0, 0.7, 5), (1.0, 0.3, 20)]:
    N = int(3.5 * T + 100)
    u0 = np.full(N, b)
    J = 20
    u0[J:J + w] = A
    snaps, times, maxt, argmaxt = rk4_snap(u0, np.array([b * b]), 1.0, T, dt, 1, 30)
    # report running max at selected times
    idx = [int(t / dt) for t in [0, 1, 2, 5, 10, 20, 50, 100, 200, 300]]
    s = " ".join(f"{maxt[i]:.4f}" for i in idx)
    # windowed max (max over [t, t+1]) to remove phase oscillation
    def wmax(t):
        i0 = int(t / dt); i1 = min(len(maxt), int((t + 1) / dt))
        return maxt[i0:i1].max()
    s2 = " ".join(f"{wmax(t):.4f}" for t in [1, 5, 10, 20, 50, 100, 200, 299])
    print(f"A={A} b={b} w={w}: sup={maxt.max():.5f}; windowed max at t=1,5,10,20,50,100,200,299: {s2}", flush=True)
