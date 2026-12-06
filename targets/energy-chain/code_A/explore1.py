import numpy as np, sys
from chain import run, run_snap

dt = 0.01
T = 200.0
N = 600
nsteps = int(T / dt)

# 1. f = 1, zero data
f = np.ones(nsteps)
u, sm, gm = run(np.zeros(N), f, dt, 100)
print("f=1,u0=0: global max", sm[: int(1.5 * 2 * T * 0.8)].max(), "max over sites<300", sm[:300].max())
print("site max profile (every 10):", np.round(sm[:320:10], 4))
snaps = run_snap(np.zeros(N), f, dt, 1000)
for k in [5, 10, 20]:
    s = snaps[k]
    t = k * 1000 * dt
    jm = np.argmax(s)
    print(f"t={t}: argmax={jm}, max={s[jm]:.5f}, profile near front:", np.round(s[max(jm-12,0):jm+8], 4))

# 2. f=1, data = 1
u, sm, gm = run(np.ones(N), f, dt, 100)
print("f=1,u0=1: max", sm[:300].max())
# 3. f=0, data = 1 on [0,50), then 0
u0 = np.zeros(N); u0[:50] = 1
u, sm, gm = run(u0, np.zeros(nsteps), dt, 100)
print("f=0, step data: max", sm[:400].max())
# 4. f = 1, data = 1 on even, 0 on odd
u0 = np.zeros(N); u0[0:300:2] = 1
u, sm, gm = run(u0, f, dt, 100)
print("f=1, alternating data: max", sm[:350].max())
u0 = np.zeros(N); u0[1:300:2] = 1
u, sm, gm = run(u0, f, dt, 100)
print("f=1, alternating data (odd): max", sm[:350].max())
