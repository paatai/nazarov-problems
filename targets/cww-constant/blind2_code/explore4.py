"""Float exploration (NOT rigorous): margins in (a,b) coordinates, bridge region a<1, near sqrt3, tail."""
import numpy as np, sys
from explore_float import Phi, W, tH, vH, tB, vB

lam = 1 - 2.0 ** -21
def Mlam(a, b, lam):
    return (a + b) / np.sqrt(4 + (b - a) ** 2 / lam ** 2)
def M(a, b):
    return (a + b) / np.sqrt(4 + (b - a) ** 2)

# slopes near x=1
s_pl = (vH[-1] - vH[-2]) / (tH[-1] - tH[-2])
s_br = (vB[-1] - vB[-2]) / (tB[-1] - tB[-2])  # bridge last cell (decreasing t order)
print('slope PL first cell %.6f, bridge last cell %.6f' % (s_pl, s_br))

# region a<1
A = np.linspace(0.1, 1.0, 1801)
Bv = np.concatenate([np.linspace(1.0, 3.0, 4001), np.linspace(3.0, 10.0, 1401)])
AA, BB = np.meshgrid(A, Bv, indexing='ij')
y = M(AA, BB)
ok = (y > 1) & (y < np.sqrt(3)) & (BB > AA)
D = np.where(ok, W(Mlam(AA, BB, lam)) - 0.5 * (W(AA) + W(BB)), np.inf)
i, j = np.unravel_index(np.argmin(D), D.shape)
print('a<1 region: min D %.3e at a=%.6f b=%.6f y=%.6f' % (D[i, j], A[i], Bv[j], y[i, j]))
for thr in [1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3]:
    print('  count <', thr, np.sum(D < thr), 'a range', (A[np.where(D < thr)[0]].min() if np.any(D < thr) else None))
# list some local minima along a
for q in range(0, len(A), 100):
    jj = np.argmin(D[q]);
    print('  a=%.3f  min_b D=%.3e at b=%.4f y=%.4f' % (A[q], D[q, jj], Bv[jj], y[q, jj]))
# region a in [1, sqrt3], b in [a, 3]
A2 = np.linspace(1.0, np.sqrt(3), 1501)
B2 = np.linspace(1.0, 3.0, 4001)
AA, BB = np.meshgrid(A2, B2, indexing='ij')
y = M(AA, BB); d = BB - AA
ok = (y > 1) & (y < np.sqrt(3)) & (d > 0.05)
D = np.where(ok, W(Mlam(AA, BB, lam)) - 0.5 * (W(AA) + W(BB)), np.inf)
i, j = np.unravel_index(np.argmin(D), D.shape)
print('a>=1, d>0.05: min D %.3e at a=%.6f b=%.6f y=%.6f' % (D[i, j], A2[i], B2[j], y[i, j]))
# near sqrt 3 in (y,tau)
ys = np.linspace(1.70, np.sqrt(3), 2001)[:-1]
taus = np.geomspace(5e-3, 0.3, 1500)
Y, TT = np.meshgrid(ys, taus, indexing='ij')
a = (Y - TT) / np.sqrt(1 - TT ** 2); b = (Y + TT) / np.sqrt(1 - TT ** 2)
eps = lam ** -2 - 1
m = Y / np.sqrt(1 + eps * TT ** 2)
F = Phi(m) - 0.5 * (Phi(a) + Phi(b))
D = np.where(F < 0, W(m) - 0.5 * (W(a) + W(b)), np.inf)
i, j = np.unravel_index(np.argmin(D), D.shape)
print('near sqrt3 (F<0): min D %.3e at y=%.6f tau=%.5f' % (D[i, j], ys[i], taus[j]))
for q in range(0, len(ys), 200):
    jj = np.argmin(D[q]); print('  y=%.5f min D=%.3e at tau=%.5f' % (ys[q], D[q, jj], taus[jj]))
