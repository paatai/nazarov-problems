"""Adaptive refinement of the certified lower solution.

Each round: (1) scan the cells of the current grid for off-grid Bellman violations of the PL interpolant W
(float, non-rigorous: only used to choose where to add nodes); (2) insert nodes at the worst points;
(3) select moves for every grid node with the current interpolant; (4) rerun the rigorous certificate
(lower_rigorous.Certificate) from scratch.  Output: a new certified npz (same format as lower_rigorous.py).

usage: python3 refine.py in_cert.npz out_cert.npz nbridge K nrounds ninsert_per_round
"""
import numpy as np, sys, time
from scipy.special import erfc
import lower_rigorous as LR

def Phi(x):
    return np.sqrt(np.pi / 2) * erfc(np.asarray(x, float) / np.sqrt(2.0))

class Interp:
    def __init__(self, xi, w):
        self.xi = xi; self.w = w
        self.tt = np.concatenate([[0.0], Phi(xi)[::-1]]); self.vv = np.concatenate([[0.0], w[::-1]])
    def __call__(self, x):
        x = np.asarray(x, float); out = np.ones_like(x); p = x > 0
        out[p] = np.interp(Phi(x[p]), self.tt, self.vv); return out

def candidates(x, nodes, coarse):
    return np.concatenate([LR.landing_taus(x, nodes), coarse])

def best_rhs(L, x, taus):
    s = np.sqrt(1 - taus ** 2)
    r = 0.5 * (L((x + taus) / s) + L((x - taus) / s))
    return r

def scan(L, xg, nodes, coarse, nsub=3):
    """for each cell of consecutive grid nodes, max over interior samples of max_tau RHS - W"""
    pts, viol = [], []
    for k in range(len(xg) - 1):
        a, b = xg[k], xg[k + 1]
        best = (-np.inf, None)
        for j in range(1, nsub + 1):
            x = a + (b - a) * j / (nsub + 1)
            r = best_rhs(L, x, candidates(x, nodes, coarse)).max() - L(np.array([x]))[0]
            if r > best[0]:
                best = (r, x)
        pts.append(best[1]); viol.append(best[0])
    return np.array(pts), np.array(viol)

def moves_for(L, xs, nodes, coarse, K):
    mv = {}
    for x in xs:
        taus = candidates(x, nodes, coarse)
        r = best_rhs(L, x, taus)
        o = np.argsort(-r)[:K]
        mv[float(x)] = taus[o]
    return mv

if __name__ == '__main__':
    fin, fout, nb, K, nr, nins = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), \
        int(sys.argv[6])
    d = np.load(fin)
    xi, w = d['xi'], d['w']
    u = np.linspace(0, 1, 302)[1:-1]
    coarse = np.unique(np.concatenate([u, u ** 2, 1 - (1 - u) ** 2]))
    for rnd in range(nr):
        t0 = time.time()
        L = Interp(xi, w)
        xg = xi[xi > 1.0]
        xend = xg[np.argmax(w[xi > 1.0] / Phi(xg))]
        cells = xg[xg <= xend + 0.05]
        pts, viol = scan(L, np.concatenate([[1.0], cells]), xi[xi > 0], coarse)
        o = np.argsort(-viol)
        sel = [pts[i] for i in o[:nins] if viol[i] > 0]
        print('round', rnd, 'max viol %.3e' % viol.max(), 'inserting', len(sel), 'scan %.1fs' % (time.time() - t0),
              flush=True)
        newg = np.unique(np.concatenate([xg, np.array(sel)]))
        mv = moves_for(L, newg, xi[xi > 0], coarse, K)
        C = LR.Certificate(newg, nb, mv)
        for it in range(2000):
            dd = C.sweep()
            if dd == 0.0:
                break
        cb, xb = C.cbound()
        print('   certified: nodes %d, sweeps %d, c >= %.15f  (%.1fs)' % (len(newg), it + 1, cb, time.time() - t0),
              flush=True)
        # second pass: reselect moves with the new solution, recertify
        L = Interp(C.xi, C.w)
        mv = moves_for(L, newg, C.xi[C.xi > 0], coarse, K)
        C = LR.Certificate(newg, nb, mv)
        for it in range(2000):
            dd = C.sweep()
            if dd == 0.0:
                break
        cb, xb = C.cbound()
        print('   recertified with new moves: c >= %.15f  (%.1fs)' % (cb, time.time() - t0), flush=True)
        xi, w = C.xi, C.w
        np.savez(fout, xi=C.xi, w=C.w, Tlo=C.Tlo, Thi=C.Thi)
