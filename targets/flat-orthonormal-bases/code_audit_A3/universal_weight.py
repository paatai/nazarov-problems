# Curated by Paata Ivanisvili
# Hostile audit A3 of N187, remark R2: the weight w_*(x) = exp(-exp(q(s))), q(s) = 1/(9/4-s^2), s = x-1/2, on 3I = {|s| < 3/2}.
# (1) the inequalities for q on the shifted contour s - i t, 0 <= t <= y(s) = (9/4-s^2)^2/36; (2) s(D) = sup |int v conj(u) w_*| over unit vectors
# of L2(I) for two clusters, compared with exp(-omega(D)), omega(D) = D/(144 log^2(2+D)).
import sys, time
import numpy as np
from flint import acb_mat, acb, arb, ctx
sys.path.insert(0, '../code_audit_A2')
from split_check import topeig
from weight_check import nodes, gram, adj
def gram_star(Xi, Xj, bits, n):
    ctx.prec = bits; nd = nodes(n); X = [arb(1.5)*z for z, _ in nd]
    W = [q*arb(1.5)*(-((1/(arb(2.25)-x*x)).exp())).exp() for (_, q), x in zip(nd, X)]
    def cols(S):
        out = []
        for x, m in S:
            f = [(acb(0, 1)*acb(arb(x))*acb(s)).exp() for s in X]
            for r in range(m): out.append(f); f = [u*acb(s)*(2.0/(r+1)) for u, s in zip(f, X)]
        return out
    a, b = cols(Xi), cols(Xj)
    return acb_mat([[a[i][k].conjugate()*acb(W[k]) for k in range(n)] for i in range(len(a))])*acb_mat([[b[j][k] for j in range(len(b))] for k in range(n)])
def cross_star(Xi, Xj, n):
    k = sum(m for _, m in Xi)+sum(m for _, m in Xj); bits = 400+30*k
    C = gram_star(Xi, Xj, bits, n); G1, G2 = gram(Xi, Xi, 0.0, 1.0, bits), gram(Xj, Xj, 0.0, 1.0, bits); return topeig(G1.solve(C)*G2.solve(adj(C)))[0]**0.5
if __name__ == '__main__':
    t0 = time.time(); s = np.linspace(-1.4999, 1.4999, 6001); q = 1/(2.25-s*s); y = (2.25-s*s)**2/36; d = 1.5-abs(s); m1 = m2 = m3 = 0
    for th in np.linspace(0, 1, 21):
        z = s-1j*th*y; Q = 1/(2.25-z*z); m1 = max(m1, (q-Q.real).max()); m2 = max(m2, abs(Q.imag).max())
    print('max(q-Re q(z)) = %.4f (<= 1/16), max|Im q(z)| = %.4f (<= 1/6), y/d^2 in [%.4f, %.4f] (in [1/16, 1/4]), min(q-1/(3d)) = %.3f (>= 0), max y = %.3f, w_* on I_2 >= %.4f >= e^(-9/4) = %.4f'
          % (m1, m2, (y/d**2).min(), (y/d**2).max(), (q-1/(3*d)).min(), y.max(), np.exp(-np.exp(0.8)), np.exp(-2.25)), flush=True)
    for n1, n2 in ((1, 1), (2, 2), (4, 4), (8, 1)):
        out = []
        for D in (10.0, 40.0, 160.0, 640.0):
            v = [cross_star([(-D/2, n1)], [(D/2, n2)], n) for n in (int(D)+200, int(D)+300)]; out.append('D=%g: %.2e (%.2e) [%.1e]' % (D, v[1], v[0], np.exp(-D/(144*np.log(2+D)**2))))
        print('clusters %d+%d: s(D) (same with fewer nodes) [exp(-omega(D))]  ' % (n1, n2)+'  '.join(out), flush=True)
    print('time %.0f s' % (time.time()-t0))
