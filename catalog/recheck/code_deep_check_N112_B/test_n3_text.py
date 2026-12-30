# Curated by Paata Ivanisvili
"""Independent floating-point test of the 23 certificates for n = 3 (reader B, 30 December 2026). Written from the text PROOF_n3_n4.md, Sections 1.3 and Part 3, only; no function of the two verifiers is used.
It evaluates (A), (B) at end points and samples, (C), and (D), (E) on a grid of the triangle. It proves nothing; it tests that the text, the data and the verifiers mean the same inequalities.
usage: python3 test_n3_text.py cert_n3/*.json"""
import sys, json, math
import numpy as np
from numpy.polynomial import chebyshev as Ch, legendre as Le
def run(fn, G=240, J=60):
    c = json.load(open(fn)); L1, L2, H = float(c['L1']), float(c['L2']), float(c['H']); V = {k: np.array(v, float) for k, v in c['v'].items()}; g = 1/L1-1; b = 1/L1-1/H; d = np.array([0, 1, 2, 2, 2, 1.])
    assert float(c['opts']['k2']) == 0                              # then the multipliers nu of the marginal parameter are not used (they are of size 1e-10)
    M = np.zeros((6, 6)); M[np.triu_indices(6)] = V['M']; M = (M+np.triu(M, 1).T)/g**(d[:, None]+d[None]); P = np.zeros((6, 6)); Q = np.zeros((5, 5)); Q[np.triu_indices(5)] = V['M1']; P[1:, 1:] = (Q+np.triu(Q, 1).T)/g**(d[1:, None]+d[None, 1:])
    kap = .999*float(c['kap'])/g**2; ax = list(zip(c['ax'], [max(0., float(w)) for w in c['w']])); r = {0: 1.}
    for j in range(0, J+4, 2): r[j+2] = -(j+1)/(j+2)*r[j]
    S = lambda rj: np.array([[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [rj, 0, 0, 0.]])
    leg = lambda j, v: Le.legval(v, [0]*j+[1]); al = 0.; ts = 0.; mA = 9e9
    def cj(j): return sum(w*(r[j] if a[0] == 'Ze' else -r[j]**2 if a[0] == 'RZe' else -leg(j, a[1])) for a, w in ax)
    for j in range(2, J+1, 2):
        T = S(r[j]); N = T.T @ (M+j*(j+1)*P) @ T
        if j == 2: E = np.array([[1, 0, 0], [0, 1, 0], [-2.5, 0, 0], [0, 0, 1.]]); N = E.T @ N @ E
        D = np.diag(1/np.sqrt(np.diag(N))); mA = min(mA, np.linalg.eigvalsh(D @ N @ D)[0]); ts += (2*j+1)*cj(j)**2*np.linalg.inv(N)[0, 0]/4
    mB = 9e9; lam = (J+2)*(J+3)
    for x in np.linspace(-abs(r[J+2]), abs(r[J+2]), 21):
        for t in (0, 1/lam):
            N = S(x).T @ (P+t*M) @ S(x); N[0, 0] -= kap; D = np.diag(1/np.sqrt(np.abs(np.diag(N)))); mB = min(mB, np.linalg.eigvalsh(D @ N @ D)[0])
    w_ = lambda k: sum(w for a, w in ax if a[0] == k); cb = w_('Ze')+w_('RZe')*abs(r[J+2])+sum(w*(1-a[1]**2)**-.25 for a, w in ax if a[0] == 'X'); tail = cb**2/(2*math.pi*J*kap)
    T = np.zeros((6, 5)); T[:5] = np.eye(5); T[5, 1] = 1; N = T.T @ M @ T; N[0, 0] += w_('Ze')*(1/L2-1)+w_('RZe')*(1-L2**.5)+sum(w*(1-L2**2/a[1]**2) for a, w in ax if a[0] == 'X')-ts-tail
    e = (w_('Ze')-w_('RZe')-w_('X'))/2; N[0, 1] -= e; N[1, 0] -= e; D = np.diag(1/np.sqrt(np.abs(np.diag(N)))); mC = np.linalg.eigvalsh(D @ N @ D)[0] if min(np.diag(N)) > 0 else -9.
    # points R>=x (or x>=y) of the triangle
    s = (np.arange(G+1)/G); A, B = np.meshgrid(s, s, indexing='ij'); k = A >= B; u, v = 1/H+b*A[k], 1/H+b*B[k]
    def two(co, D_): 
        m = np.zeros((D_+1, D_+1)); it = iter(co)
        for i in range(D_+1):
            for j in range(D_+1-i): m[i, j] = next(it)
        return m
    tt = lambda z: 2*(z-1/H)/b-1; ev = lambda m: Ch.chebval2d(tt(u), tt(v), m); dv = lambda m, ax_: Ch.chebval2d(tt(u), tt(v), Ch.chebder(m, axis=ax_))*2/b
    D2 = c['opts']['D2']; ph, ps = two(V['phi'], D2), two(V['psi'], D2); R, x = u, v; W2 = R*R-x*x; f, fR, fx, p, pR, px = ev(ph), dv(ph, 0), dv(ph, 1), ev(ps), dv(ps, 0), dv(ps, 1); c1, c2 = V['cc']; one = lambda co, z: Ch.chebval(tt(z), co)
    Ca = f+fR*W2/R+p/R**2; Cg = f+p/x**2-px*W2/(x*R*R); J1 = -2*x*f+fx*W2; J2 = -2*p/R-pR*W2/x**2
    S1 = one(V['p0'], x)+one(V['p1'], x)*W2/g**2+J1-c2/g**2*(R/x-1)**2/x**2; S2 = one(V['q0'], R)+one(V['q1'], R)*(R**4/x**2-R*R)/g**2+J2-c1/g**2*(R/x)**2*(R-x)**2; mD = [float(z.min()) for z in (Ca, Cg, S1, S2)]
    x, y = u, v; X = x**-2-1; F = [np.ones_like(x), X, x-1+X/2, x**-5-1-2.5*X, 1/y-2+y, y-1]; dF = [0*x, -2*x**-3, 1-x**-3, -5*x**-6+5*x**-3, 1-y**-2, np.ones_like(y)]; W = sum(M[i, j]*F[i]*F[j] for i in range(6) for j in range(6)); q = lambda I, K: sum(P[i, j]*dF[i]*dF[j] for i in I for j in K); ka = y*(x-y)
    aa, bb, dd = q((1, 2, 3), (1, 2, 3)), 2*q((1, 2, 3), (4, 5)), q((4, 5), (4, 5)); a_, b_, g_ = (1/L1-x)/b, (x-y)/b, (y-1/H)/b; f1, fa, fb, fg = 0*x, 0*x, 0*x, 0*x; it = iter(V['f1']); D1 = c['opts']['D1']; pw = lambda z, n: z**n if n >= 0 else 0*z; neg = 0.
    for i in range(D1+1):
        for j in range(D1+1-i):
            l = D1-i-j; co = next(it); neg = min(neg, co); co = max(co, 0.)*(math.factorial(D1)/(math.factorial(i)*math.factorial(j)*math.factorial(l)) if MULT else 1.)
            f1 = f1+co*pw(a_, i)*pw(b_, j)*pw(g_, l); fa = fa+co*i*pw(a_, i-1)*pw(b_, j)*pw(g_, l); fb = fb+co*j*pw(a_, i)*pw(b_, j-1)*pw(g_, l); fg = fg+co*l*pw(a_, i)*pw(b_, j)*pw(g_, l-1)
    f1x, f1y = (fb-fa)/b, (fg-fb)/b; W = W+2*x*f1+one(V['p0'], x)+one(V['q0'], y)+c1/g**2*(2*x*x-2*y*y)+c2/g**2*(2/y**2-2/x**2); aa = aa-f1x+one(V['p1'], x)/g**2-c1/g**2-c2/g**2/x**4; bb = bb-f1y; dd = dd+one(V['q1'], y)/g**2-c1/g**2-c2/g**2/y**4
    ro = np.sqrt(np.maximum(aa*dd, 0)); E1 = (-aa).min(); E2 = (-dd).min(); E3 = (-bb+2*ro).min(); E4 = (-(W+bb*ka)+2*ro*ka).min(); ok = mA > 0 and mB > 0 and mC > 0 and min(mD) > 0 and min(E1, E2, E3, E4) > 0
    print('%-10s (A) %.1e (B) %.1e (C) %.1e sum t %.4f tail %.4f (D) %s (E) p %.2g d %.2g k+2rt %.2g v+.. %.3g  %s' % (fn.split('/')[-1], mA, mB, mC, ts, tail, ' '.join('%.2g' % z for z in mD), E1, E2, E3, E4, 'ok' if ok else 'NOT ok'), flush=True); return ok
if __name__ == '__main__':
    for MULT in (True, False):
        if run(sys.argv[1]): break
    print('basis with multinomial factor:', MULT); r = [run(f) for f in sys.argv[1:]]; print('%d of %d certificates satisfy all conditions at all test points' % (sum(r), len(r)))
