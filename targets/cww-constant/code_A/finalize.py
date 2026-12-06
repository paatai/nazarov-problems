"""Re-certify a lower solution with moves re-selected from it, and store grid + moves so that the certificate can be
replayed from scratch by check_lower.py.   usage: python3 finalize.py in.npz nbridge K out.npz"""
import numpy as np, sys, time
import lower_rigorous as LR
import refine as RF

fin, nb, K, fout = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
d = np.load(fin)
xi, w = d['xi'], d['w']
u = np.linspace(0, 1, 302)[1:-1]
coarse = np.unique(np.concatenate([u, u ** 2, 1 - (1 - u) ** 2]))
grid = xi[xi > 1.0]
t0 = time.time()
mv = RF.moves_for(RF.Interp(xi, w), grid, xi[xi > 0], coarse, K)
C = LR.Certificate(grid, nb, mv)
for it in range(5000):
    if C.sweep() == 0.0:
        break
cb, xb = C.cbound()
print('sweeps %d  c >= %.15f at x = %r  (%.1fs)' % (it + 1, cb, xb, time.time() - t0))
mx = np.array(sorted(mv.keys()))
mt = np.array([np.asarray(mv[x], float) for x in mx])
np.savez(fout, xi=C.xi, w=C.w, Tlo=C.Tlo, Thi=C.Thi, grid=grid, move_x=mx, move_tau=mt, nbridge=nb)
