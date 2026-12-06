"""non-rigorous survey of extremal moves on (1, sqrt3) for the certified lower bound W_*.
For every node of W: best move (kink-landing + coarse candidates); classify as LOCAL (tau < tau_loc) or JUMP; group
consecutive JUMP nodes into intervals and report the landing ranges.  usage: python3 structure_survey.py cert.npz"""
import numpy as np, sys
from scipy.special import erfc
import upper_verify as UV
import lower_rigorous as LR

cert = sys.argv[1]
tau_loc = float(sys.argv[2]) if len(sys.argv) > 2 else 0.01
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
rows = []
for k in range(1, len(X) - 1):
    x = X[k]
    taus = np.concatenate([LR.landing_taus(x, xi[xi > 0]), coarse])
    sq = np.sqrt(1 - taus ** 2)
    a = (x - taus) / sq; b = (x + taus) / sq
    r = 0.5 * (L(a) + L(b))
    j = int(np.argmax(r))
    rows.append((x, taus[j], a[j], b[j], s[k] - s[k - 1], L([x])[0] - r[j]))
rows = np.array(rows)
jump = rows[:, 1] >= tau_loc
print('nodes %d, JUMP nodes %d (tau >= %.3f), LOCAL nodes %d' % (len(rows), jump.sum(), tau_loc, (~jump).sum()))
# group consecutive jump nodes
i = 0
while i < len(rows):
    if not jump[i]:
        i += 1; continue
    j = i
    while j + 1 < len(rows) and jump[j + 1]:
        j += 1
    seg = rows[i:j + 1]
    print('JUMP interval x in [%.7f, %.7f] (%d nodes): tau in [%.5f, %.5f], x- in [%.6f, %.6f], x+ in [%.6f, %.6f],'
          ' total kink %.3e' % (seg[0, 0], seg[-1, 0], len(seg), seg[:, 1].min(), seg[:, 1].max(), seg[:, 2].min(),
                                 seg[:, 2].max(), seg[:, 3].min(), seg[:, 3].max(), seg[:, 4].sum()))
    i = j + 1
big = np.argsort(-rows[:, 4])[:15]
print('largest single kinks:', ', '.join('%.6f (%.2e, tau %.4f)' % (rows[k, 0], rows[k, 4], rows[k, 1])
                                         for k in sorted(big, key=lambda k: rows[k, 0])))
np.save('survey_rows.npy', rows)
