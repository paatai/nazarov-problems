# Curated by Paata Ivanisvili
# Audit A (d=3): Lemma 1.2/2.1(ii).  Projection areas from the support function of the planar shadow (no use of surface area measures):
#   P_K(u) = 1/2 int_0^{2 pi} (H(y)^2 - (d/dalpha H(y))^2) dalpha,  y = sqrt(x) cos alpha,  x=1-<u,e>^2.
# K2 is built from a large flat zeta (it need not satisfy M_{K2}=M_{K1}); P must agree for every zeta.  Also the central section for u orthogonal to e.
import pickle
from rev3 import *
from design import prof
r = pickle.load(open('/tmp/work/n109_design_0.7_lp_5_0.5_3_0.02.pkl', 'rb')); de, be0 = prof('lp:5:0.5:3', 0.7**-2); wt = Weight(ld(mpf('0.7')), de, be0); gr = Grid(wt, 0.15); K1 = Body(r['H1'], gr)
rng = np.random.default_rng(7); n = 8; co = (rng.normal(size=n)*0.5**np.arange(n)).astype(LD); Z = np.tensordot(co, gr.zeta_nodes(n), axes=(0, 0)); co *= LD(2e-2)/abs(Z).max(); K2 = Body(r['H1'], gr, co)
def HdH(K, y):
    p, q, X = K.pqX(y); H = y*X + (1 - y*y)*p; return H, (H - p)/y          # X=(H-(1-y^2)p)/y, p=H-yH'
def P(K, x):
    s = np.sqrt(x); b = [LD(0)] + [np.arccos(min(t/s, LD(1))) for t in gr.br[::-1] if t < s] + [ld(mp.pi)/2]; b = np.array(sorted(set(b)), LD); q = [b[0]]
    for u, v in zip(b[:-1], b[1:]): k = max(1, int(np.ceil(float((v - u)/0.3)))); q += [u + (v - u)*LD(i)/k for i in range(1, k + 1)]
    q = np.array(q, LD); h = (q[1:] - q[:-1])/2; m0 = (q[1:] + q[:-1])/2; a = (m0[:, None] + h[:, None]*GX[None, :]).ravel(); w = (h[:, None]*GW[None, :]).ravel(); tot = []
    for sg in (1, -1):
        y = sg*s*np.cos(a); H, dH = HdH(K, y); tot.append(np.sum(w*(H*H - (dH*sg*s*np.sin(a))**2)))
    return tot                                                            # contributions of the halves y>0 and y<0 (alpha in (0,pi/2), twice, times 1/2)
print('max|zeta| = 2e-2;  x = 1-<u,e>^2,  P_{K1},  P_{K2}-P_{K1},  change of the half y>0 alone')
for x in (0.1, 0.45, 0.55, 0.7, 0.85, 0.97, 1.0):
    a, b = P(K1, LD(x)), P(K2, LD(x)); print('  %.2f  %.15f  %+.1e  %+.3e' % (x, sum(a), sum(b) - sum(a), b[0] - a[0]))
A1, A2 = K1.AD(LD(1), LD(0))[0], K2.AD(LD(1), LD(0))[0]; print('u orthogonal to e: M=A(1,.): K1 %.15f  K2-K1 %+.1e ; M-P for K1 %+.1e' % (A1, A2 - A1, A1 - sum(P(K1, LD(1)))))
