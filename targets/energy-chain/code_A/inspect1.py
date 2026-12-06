import numpy as np
from chain import run_snap

dt = 0.002
T = 40.0
N = 260
nsteps = int(T / dt)
L, K = 30, 20
blk = nsteps // K
xs = "101000000000101010101010101010"; fs = "11111111101100000101"
x = np.array([float(c) for c in xs]); fb = np.array([float(c) for c in fs])
u0 = np.zeros(N); u0[:L] = x
f = np.repeat(fb, blk); f = np.concatenate([f, np.full(nsteps - f.size, fb[-1])])
snaps = run_snap(u0, f, dt, 5)
m = snaps[:, : N - 60].max(axis=1)
k = np.argmax(m)
s = snaps[k]
j = np.argmax(s[: N - 60])
print("max", m[k], "time", k * 5 * dt, "site", j)
print("profile around:", np.round(s[max(j - 10, 0): j + 8], 4))
# time history at site j and neighbours
for jj in range(j - 3, j + 3):
    print(jj, np.round(snaps[max(k - 400, 0): k + 200: 40, jj], 3))
