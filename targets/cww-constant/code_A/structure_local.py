"""non-rigorous local structure: nodes of the certified W in [x0,x1] with kink size and best move
(candidates: kink-landing taus at all nodes + coarse grid).  usage: python3 structure_local.py cert.npz x0 x1 [every]"""
import numpy as np, sys
from scipy.special import erfc
import upper_verify as UV
import lower_rigorous as LR

cert, x0, x1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
every = int(sys.argv[4]) if len(sys.argv) > 4 else 1
X, V = UV.prepare_W(cert)
d = np.load(cert)
xi, w = d['xi'], d['w']

def Phi(x):
    return np.sqrt(np.pi / 2) * erfc(np.asarray(x, float) / np.sqrt(2.0))
tt = np.concatenate([[0.0], Phi(xi)[::-1]]); vv = np.concatenate([[0.0], w[::-1]])
def L(x):
    x = np.asarray(x, float); out = np.ones_like(x); p = x > 0
    out[p] = np.interp(Phi(x[p]), tt, vv); return out
t = Phi(X); s = np.diff(V) / np.diff(t)
u = np.linspace(0, 1, 2002)[1:-1]
coarse = np.unique(np.concatenate([u, u ** 2, 1 - (1 - u) ** 2]))
idx = [k for k in range(1, len(X) - 1) if x0 <= X[k] <= x1][::every]
for k in idx:
    x = X[k]
    taus = np.concatenate([LR.landing_taus(x, xi[xi > 0]), coarse])
    sq = np.sqrt(1 - taus ** 2)
    a = (x - taus) / sq; b = (x + taus) / sq
    r = 0.5 * (L(a) + L(b))
    j = int(np.argmax(r))
    print('x=%.7f  kink=%.3e  slope_right=%.6f  best tau=%.6f  x-=%.7f x+=%.7f  W-RHS=%.2e' % (
        x, s[k] - s[k - 1], s[k], taus[j], a[j], b[j], L([x])[0] - r[j]))
