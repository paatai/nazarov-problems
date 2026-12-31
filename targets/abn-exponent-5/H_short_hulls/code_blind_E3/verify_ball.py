# Curated by Paata Ivanisvili
# Rigorous verification (ball arithmetic) of conditions (C0), (C1) for the table in certificate.npz and the b-cells in bcells.npz (see bcells.py for the two rules used in b). Every level is bounded from above by ball.upper and compared with l_j = (89/108)(Phi(m_{j-1})+m_{j-1}).
import numpy as np, sys, time
from flint import arb
from exact import level
from ball import upper
d = np.load('certificate.npz'); m, Ph, k0, C = d['m'], d['Ph'], int(d['k0']), d['cells']; LAM = arb(89)/108; D = np.load('bcells.npz'); REC, C2 = D['rec'], D['C']; assert (C2 == C[C[:, 3] >= 0]).all(); t0 = time.time(); a = arb(1)/6
def run(name, rows, chunk=3000):   # rows: (L arbs, g arbs, kappa or None, bound arb); level of the block with index 1
    bad = 0; worst = arb(0); order = sorted(range(len(rows)), key=lambda q: float(rows[q][1][0]))
    for s in range(0, len(order), chunk):
        part = [rows[q] for q in order[s:s+chunk]]; F = lambda x: float(x.mid()) if isinstance(x, arb) else float(x); n = len(part[0][0]); L = [np.array([F(r[0][i]) for r in part]) for i in range(n)]; g = [np.array([F(r[1][i]) for r in part]) for i in range(n-1)]
        lev, al, z, il = level(L, g, 1, full=True)
        for q, r in enumerate(part):
            v = upper(r[0], r[1], 1, (al[q], z[q], il[q]), r[2])/r[3]
            if not v < 1: bad += 1; print('FAILS', name, [F(x) for x in r[0]], [F(x) for x in r[1]], v)
            if v > worst: worst = v
        print('   ', name, min(s+chunk, len(order)), 'of', len(order), 'largest quotient %.7f' % float(worst), 'time %.0f' % (time.time()-t0), flush=True)
    print(name, ': levels', len(rows), 'failures', bad, 'largest quotient (upper bound) %.8f' % float(worst), flush=True); return bad
def main():
    # (C0): for mu in (m_i,m_{i+1}] (i >= 1) and mu in (0,m_1]
    rows = [((arb(1), arb(m[i+1])), (a*arb(Ph[i]),), None, LAM*(1-2*a)*arb(Ph[i])) for i in range(1, k0-1)]+[((arb(1), arb(m[1])), (a*arb(Ph[1]),), None, LAM*(1-2*a)*arb(Ph[1]))]; assert (np.diff(Ph) > 0).all() and (np.diff(m) > 0).all(); bad = run('(C0)', rows)
    # chains: every mu-cell j = k0..len(m)-1 is covered by consecutive r-cells from Phi(m_{j-1}) down to 1e-60
    js = C[:, 0].astype(int); assert sorted(set(js)) == list(range(k0, len(m))); one, two, first = [], [], []
    o = np.lexsort((-REC[:, 1], REC[:, 0])); R = REC[o]; start = np.searchsorted(R[:, 0], np.arange(len(C2)+1)); ii = 0          # b-cells of the r-cell number ii, b2 decreasing
    for j in range(k0, len(m)):
        c = C[js == j]; P = Ph[j-1]; l = LAM*(arb(P)+arb(m[j-1]))
        rb = None
        for _, ra, r2, i in c:
            i = int(i); assert (rb is None and i == -1 and r2 == P) or r2 == rb, (j, ra, r2, rb); rb = ra; mj = arb(m[j])
            if i == -1: one.append(((arb(1), mj), (arb(ra),), None, l))
            elif i == -2:
                i0 = int(np.searchsorted(Ph, (P-r2)*(1-1e-12)))-1; assert i0 >= 1 and Ph[i0] < P-r2; kap = min(m[j]-m[i0], r2/min(np.diff(Ph[i0:j+1])/np.diff(m[i0:j+1])))*(1+1e-6); first.append(((arb(1), mj), (arb(ra),), kap, l))
            else:
                h = arb(P)-arb(r2)-arb(Ph[i]); assert h > 0 and i < j; cells = R[start[ii]:start[ii+1]]; assert (C2[ii] == (j, ra, r2, i)).all() and abs(cells[0, 1]/(m[j]-m[i])-1) < 1e-14 and cells[-1, 2] == 0 and (cells[:-1, 2] > 1).all() and (abs(cells[1:, 1]*cells[:-1, 2]/cells[:-1, 1]-1) < 1e-14).all(); ii += 1
                for _, b2, q in cells:          # all cells are enlarged by the factor 1+1e-12, so they overlap
                    b2 = arb(b2)*(1+arb(1e-12)); q = arb(q)*(1+arb(3e-12)); two.append(((arb(1), b2, mj), (arb(ra), h-b2), None, l) if q == 0 else ((q, b2, q*mj-b2), (arb(ra), h), None, l))
        assert rb <= 1e-60
    assert ii == len(C2)
    bad += run('(C1)(i)', one); bad += run('(C1)(ii)', two); bad += run('(C1)(iii)', first); print('TOTAL failures', bad, 'time %.0f s' % (time.time()-t0))
main()
