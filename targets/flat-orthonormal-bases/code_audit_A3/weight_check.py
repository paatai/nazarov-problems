# Curated by Paata Ivanisvili
# Hostile audit A3 of N187 (weight w_N = exp(-2 e^{-2A} cosh(2A(x-1/2))) on 3I, A = log(C0 N)).
# (1) constant C1' of Lemma 2.1(b); (2) Lemma 2.2: s(D) = sup |int_{3I} v conj(u) w| over v in H(Xi'), u in H(Xi''), norms in L2(I)
# (largest singular value), compared with exp(-pi D/(6A)); (3) cosine of the angle of two clusters in L2(w_N) and in L2(3I).
import sys, time
import numpy as np
from flint import acb_mat, acb, arb, ctx
from scipy.integrate import quad
sys.path.insert(0, '../code_audit_A2')
from split_check import topeig, block
def nodes(n):
    return [arb.legendre_p_root(n, k, weight=True) for k in range(n)]
def gram(Xi, Xj, al, be, bits, A=None):
    """matrix int_al^be conj(f_i) g_j (w) dx; functions (2t)^r/r! e^{i xi t}, t = x-1/2 (the scaling is irrelevant for all results)."""
    ctx.prec = bits; L = max([abs(x) for x, _ in Xi]+[abs(x) for x, _ in Xj]); mm = max([m for _, m in Xi]+[m for _, m in Xj])
    w, c = (be-al)/2, (al+be)/2-0.5; n = int(L*w+mm+12*(L*w+1)**(1/3))+60+bits//25+(int(12*A) if A else 0)
    nd = nodes(n); X = [arb(w)*z+arb(c) for z, _ in nd]; W = [q*arb(w) for _, q in nd]
    if A: a = arb(A); W = [q*(-((2*a*(x-1)).exp()+(-2*a*(x+1)).exp())).exp() for q, x in zip(W, X)]
    def cols(S):
        out = []
        for x, m in S:
            f = [(acb(0, 1)*acb(arb(x))*acb(s)).exp() for s in X]
            for r in range(m): out.append(f); f = [u*acb(s)*(2.0/(r+1)) for u, s in zip(f, X)]
        return out
    a, b = cols(Xi), cols(Xj)
    return acb_mat([[a[i][k].conjugate()*acb(W[k]) for k in range(n)] for i in range(len(a))])*acb_mat([[b[j][k] for j in range(len(b))] for k in range(n)])
def adj(M): return acb_mat([[M[j, i].conjugate() for j in range(M.nrows())] for i in range(M.ncols())])
def cross(Xi, Xj, norm, A):
    """sup |<v,u>_w| with norms: 'I' = L2(I), 'w' = L2(w); A=None: weight 1 on 3I."""
    n = sum(m for _, m in Xi)+sum(m for _, m in Xj); bits = 500+40*n
    C = gram(Xi, Xj, -1.0, 2.0, bits, A)
    if norm == 'I': G1, G2 = gram(Xi, Xi, 0.0, 1.0, bits), gram(Xj, Xj, 0.0, 1.0, bits)
    else: G1, G2 = gram(Xi, Xi, -1.0, 2.0, bits, A), gram(Xj, Xj, -1.0, 2.0, bits, A)
    return topeig(G1.solve(C)*G2.solve(adj(C)))[0]**0.5
if __name__ == '__main__':
    t0 = time.time(); v = 2/np.pi*quad(lambda r: np.log1p(r)/(1+r*r), 0, np.inf)[0]
    print("C1' = %.3f, Gamma_1 = 8e C1' = %.1f" % (np.exp(v), 8*np.e*np.exp(v)), flush=True)
    for (n1, n2, N, C0) in ((1, 1, 8, 4.0), (3, 3, 8, 4.0), (6, 2, 16, 4.0), (8, 8, 16, 4.0), (8, 8, 64, 8.0)):
        A = np.log(C0*N); out = []
        for q in (1, 2, 4, 8, 16):
            D = q*(n1+n2+A); s = cross([(-D/2, n1)], [(D/2, n2)], 'I', A); out.append('D=%6.1f: %.1e [%.1e]' % (D, s, np.exp(-np.pi*D/(6*A))))
        print('clusters %d+%d, N=%d, A=%.2f: s(D) [exp(-pi D/6A)] ' % (n1, n2, N, A)+'  '.join(out), flush=True)
    rng = np.random.default_rng(1)
    for k in range(3):
        a = np.sort(rng.random(5))*20; b = np.sort(rng.random(5))*20; out = []; A = np.log(4.0*10)
        for D in (10.0, 40.0, 80.0, 160.0):
            s = cross([(float(x-a[-1]-D/2), 1) for x in a], [(float(x-b[0]+D/2), 1) for x in b], 'I', A); out.append('D=%5.1f: %.1e [%.1e]' % (D, s, np.exp(-np.pi*D/(6*A))))
        print('random 5+5 points in intervals of length <= 20: '+'  '.join(out), flush=True)
    for n in (4, 8, 16, 32):
        D = 8.0*n; print('clusters n+n, D=8n, n=%2d: cos(angle) in L2(3I) %.4f, in L2(w_2n), A=log 8n: %.1e' % (n, cross([(-D/2, n)], [(D/2, n)], 'w', None), cross([(-D/2, n)], [(D/2, n)], 'w', np.log(8.0*n))), flush=True)
    print('time %.0f s' % (time.time()-t0))
