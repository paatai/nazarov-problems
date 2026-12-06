"""Float-only exploration (NOT rigorous): build W, map the margin D(a,b) of the dilated inequality."""
import numpy as np
from scipy.special import erfc
import sys

SQ = np.sqrt(np.pi / 2)
def Phi(x):
    return SQ * erfc(x / np.sqrt(2))

d = np.load('../code_A/rf2f.npz')
xi, w = d['xi'], d['w']
NB = 2049
XV = 1.7310625
iv = int(np.where(xi == XV)[0][0])
# PL nodes: xi_0 = 1 (last bridge node) and grid nodes up to x_v
X = xi[NB - 1:iv + 1].copy()
V = w[NB - 1:iv + 1].copy()
T = Phi(X)
# upper concave hull in (t, h) with t decreasing in index -> work with increasing t
order = np.argsort(T)
t_inc, v_inc = T[order], V[order]
hull = []
for i in range(len(t_inc)):
    while len(hull) >= 2:
        i1, i2 = hull[-2], hull[-1]
        # keep concave: slope(i1,i2) > slope(i2,i)
        s12 = (v_inc[i2] - v_inc[i1]) / (t_inc[i2] - t_inc[i1])
        s2i = (v_inc[i] - v_inc[i2]) / (t_inc[i] - t_inc[i2])
        if s12 > s2i:
            break
        hull.pop()
    hull.append(i)
hull = np.array(hull)
print('PL nodes', len(t_inc), 'kept', len(hull))
tH, vH = t_inc[hull], v_inc[hull]
cW = vH[0] / tH[0]
print('c_W', repr(cW), 'last slope', (vH[1] - vH[0]) / (tH[1] - tH[0]))

# bridge at level n
def bridge(n):
    N = 2 ** (n - 1)
    A = np.zeros(N + 1)
    A[N] = 1.0
    step = N
    while step > 1:
        h = step // 2
        a = A[0:N + 1 - step:step] if False else A[0:N - h + 1:step][:-1] if False else None
        idx = np.arange(h, N, step)
        l, r = A[idx - h], A[idx + h]
        A[idx] = (l + r) / np.sqrt(4 + (l - r) ** 2)
        step = h
    return A
nbr = int(sys.argv[1]) if len(sys.argv) > 1 else 16
A = bridge(nbr)
NBr = len(A) - 1
tB = Phi(A)  # decreasing
vB = 1 - np.arange(NBr + 1) / (2.0 * NBr)
print('bridge level', nbr, 'nodes', len(A), 'max spacing', np.diff(A).max())

def h_of_t(t):
    t = np.asarray(t, float)
    out = np.empty_like(t)
    m1 = t <= tH[0]
    out[m1] = cW * t[m1]
    m2 = (t > tH[0]) & (t <= tH[-1])
    out[m2] = np.interp(t[m2], tH, vH)
    m3 = t > tH[-1]
    out[m3] = np.interp(t[m3], tB[::-1], vB[::-1])
    return out

def W(x):
    x = np.asarray(x, float)
    r = h_of_t(Phi(np.maximum(x, 0)))
    return np.where(x <= 0, 1.0, r)

def D_ab(a, b, lam):
    m = (a + b) / np.sqrt(4 + (b - a) ** 2 / lam ** 2)
    return W(m) - 0.5 * (W(a) + W(b))

if __name__ == '__main__':
    p = int(sys.argv[2]) if len(sys.argv) > 2 else 21
    lam = 1 - 2.0 ** -p
    # scan in (y, tau)
    ys = np.linspace(1.0, np.sqrt(3), 2001)[1:-1]
    taus = np.concatenate([np.linspace(1e-4, 0.02, 400), np.linspace(0.02, 0.999, 2000)])
    Y, TT = np.meshgrid(ys, taus, indexing='ij')
    a = (Y - TT) / np.sqrt(1 - TT ** 2)
    b = (Y + TT) / np.sqrt(1 - TT ** 2)
    ok = a > 0
    Dv = np.where(ok, D_ab(np.where(ok, a, 1), np.where(ok, b, 2), lam), np.inf)
    print('global min D', Dv.min())
    i, j = np.unravel_index(np.argmin(Dv), Dv.shape)
    print('at y,tau', ys[i], taus[j], 'a,b', a[i, j], b[i, j])
    # per-y minimum over tau
    mn = Dv.min(axis=1)
    am = taus[np.argmin(Dv, axis=1)]
    for q in range(0, len(ys), 100):
        print('y=%.4f minD=%.3e at tau=%.4f' % (ys[q], mn[q], am[q]))
    # same for lam=1 (W itself)
    Dv1 = np.where(ok, D_ab(np.where(ok, a, 1), np.where(ok, b, 2), 1.0), np.inf)
    print('lam=1: global min D', Dv1.min(), 'count negative', np.sum(Dv1 < 0))
