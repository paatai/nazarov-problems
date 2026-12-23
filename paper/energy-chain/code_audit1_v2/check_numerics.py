# Curated by Paata Ivanisvili
"""Own integration of u_j' = u_{j-1}^2 - u_j u_{j+1}, u_{-1}^2 = f = 1, zero data (classical RK4), for the values in Section 11."""
import numpy as np

def rhs(u, f=1.0):
    d = np.empty_like(u); d[1:] = u[:-1]**2; d[0] = f
    d[:-1] -= u[:-1]*u[1:]; d[-1] -= u[-1]*u[-1]*0           # last site: no loss (never reached by the front)
    return d

for dt in (0.02, 0.01):
    n, T = 520, 200.0
    u = np.zeros(n); peak = np.zeros(n); win = {k: 0.0 for k in (4, 8, 16, 32)}; pos = {}; hist = [u, u, u]
    for i in range(int(round(T/dt))):
        k1 = rhs(u); k2 = rhs(u + dt/2*k1); k3 = rhs(u + dt/2*k2); k4 = rhs(u + dt*k3)
        u = u + dt/6*(k1 + 2*k2 + 2*k3 + k4)
        hist = [hist[1], hist[2], u.copy()]
        mid = (hist[1] >= hist[0]) & (hist[1] >= hist[2]) & (hist[1] > 1)                     # parabola through three times
        cur = 2*hist[1] - hist[0] - hist[2]
        val = np.where(mid & (cur > 0), hist[1] + (hist[2] - hist[0])**2/(8*np.where(cur > 0, cur, 1)), 0)
        peak = np.maximum(peak, val)
        t = (i + 1)*dt
        if i % max(1, int(0.02/dt)) == 0 and t > 100:
            c = np.concatenate([[0], np.cumsum(u*u)])
            for k in win: win[k] = max(win[k], ((c[k:] - c[:-k])/k)[20:].max())
        for tt in (100.0, 200.0):
            if abs(t - tt) < dt/2:
                j = np.nonzero(u > .5)[0].max(); pos[tt] = j + (u[j] - .5)/(u[j] - u[j + 1])
    print(f"dt={dt}: peak at sites 100, 200, 300: {peak[100]:.7f} {peak[200]:.7f} {peak[300]:.7f}; front speed {(pos[200.0] - pos[100.0])/100:.6f}; "
          + "largest window averages for n=4,8,16,32: " + ", ".join(f"{win[k]:.4f}" for k in win))

# the largest value of Section 11: initial values of version 1 (code/chain_numerics.py), f = 1, own integrator
rec = np.array([1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.4119, 0.0001, 0.9784, 0, 0.9999, 0.0659, 0.9965, 0.0785, 0.9607, 0.189])
dt, u, best = 0.0005, np.zeros(140), (0, 0, 0)
u[:rec.size] = rec
for i in range(int(12/dt)):
    k1 = rhs(u); k2 = rhs(u + dt/2*k1); k3 = rhs(u + dt/2*k2); k4 = rhs(u + dt*k3)
    u = u + dt/6*(k1 + 2*k2 + 2*k3 + k4)
    j = int(np.argmax(u[:100]))
    if u[j] > best[0]: best = (u[j], j, (i + 1)*dt)
print(f"largest value: {best[0]:.7f} at site {best[1]}, t = {best[2]:.4f}")
