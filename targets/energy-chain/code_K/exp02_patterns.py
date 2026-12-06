"""Exp 02: (a) front into constant state b; (b) all 0/1 periodic patterns up to period P with f==1 and f==0;
(c) truncation check for the best pattern."""
import numpy as np, itertools, time
from core import rk4_run, rk4_batch_full

N, JM, T, dt = 700, 450, 80.0, 0.01
print("(a) f==1, u_j(0)=b for all j")
for b in [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 1.0]:
    u0 = np.full(N, b)
    u, s, js, ts, mw = rk4_run(u0, np.array([1.0]), 1.0, T, dt, 1, -1, JM)
    print(f"  b={b:4.2f}: sup={s:.6f} (j={js}, t={ts:.2f})")

print("(b) periodic 0/1 patterns")
res = []
for P in range(1, 13):
    pats = []
    for bits in itertools.product([0, 1], repeat=P):
        # canonical up to rotation is NOT taken since phase relative to boundary matters
        pats.append(bits)
    U0 = np.array([[float(bits[j % P]) for j in range(N)] for bits in pats])
    for fval in [1.0, 0.0]:
        FV = np.full((len(pats), 1), fval)
        out = rk4_batch_full(U0, FV, 1.0, T, dt, 1, JM)
        k = np.argmax(out[:, 0])
        res.append((out[k, 0], P, pats[k], fval, out[k, 1], out[k, 2]))
        print(f"  P={P:2d} f={fval}: best sup={out[k,0]:.6f} pattern={''.join(map(str,pats[k]))} j={int(out[k,1])} t={out[k,2]:.2f}", flush=True)
res.sort(key=lambda r: -r[0])
print("top 5:", [(round(r[0], 5), r[1], ''.join(map(str, r[2])), r[3]) for r in res[:5]])
best = res[0]
P, bits, fval = best[1], best[2], best[3]
print("(c) truncation check for best pattern")
for NN, bc in [(700, 1), (700, 0), (1200, 1), (1200, 0)]:
    u0 = np.array([float(bits[j % P]) for j in range(NN)])
    u, s, js, ts, mw = rk4_run(u0, np.array([fval]), 1.0, T, dt, bc, -1, JM)
    print(f"  N={NN} bc={bc}: sup over j<{JM} = {s:.8f} (j={js}, t={ts:.2f})")
