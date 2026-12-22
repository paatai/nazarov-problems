# Curated by Paata Ivanisvili
# Hostile audit D of N187, Theorem U.  H(Z) = span{x^r e^{i zeta x}}, Z finite multiset of COMPLEX numbers, J = (-1,2), d = distance to the end points.
# An orthonormal basis (e_j) of H(Z) in L2(J) is computed with ball arithmetic (Cholesky of the Gram matrix), then everything is done in this basis:
#   D_kj = <-i e_j', e_k>,  (Q_p)_kj = e_j(p) conj(e_k(p)),  A_s = D + (s+i/2) Q_b + (s-i/2) Q_a.
# Printed: defects of (1.1) (A_s self-adjoint), of Lemma 1.2(a),(b); max over lambda of n(lambda) (Lemma 1.3, allowed 2);
#   avg_s and min_s of N^{-1} sum_j sup_J d |v_j(s)|^2; for comparison the same mean for a random orthonormal basis; K(a,a)+K(b,b);
#   int F / N and (int_0^1 sum_j m_j F(lambda_j) ds)/(2 int F) (Lemma 1.3 for the function F of the proof; must be <= 1).
import sys, time
import numpy as np
from flint import acb_mat, acb, arb, ctx
a, b = -1.0, 2.0
def nodes(n): return [arb.legendre_p_root(n, k, weight=True) for k in range(n)]
def system(Z, pts, bits, nq):
    """values at pts of (e_j) and of e_j', and nothing else in floating point before the orthonormalisation"""
    ctx.prec = bits; w = arb(b-a)/2; c = arb(a+b)/2; nd = nodes(nq); X = [w*z for z, _ in nd]+[arb(float(p))-c for p in pts]; W = [q*w for _, q in nd]
    F, G = [], []
    for zeta, m in Z:
        z = acb(zeta.real, zeta.imag); E = [(acb(0, 1)*z*acb(t)).exp() for t in X]; prev = None; f = E
        for r in range(m):
            F.append(f); g = [acb(0, 1)*z*u for u in f]
            if r: g = [u+acb(r)*v*(acb(2)/acb(r)) for u, v in zip(g, prev)]      # f_r = (2t)^r/r! E, f_r' = i z f_r + 2 f_{r-1}
            G.append(g); prev = f; f = [u*acb(t)*(acb(2)/acb(r+1)) for u, t in zip(f, X)]
    n = len(F); Gm = acb_mat([[F[i][k]*acb(W[k]) for k in range(nq)] for i in range(n)])*acb_mat([[F[j][k].conjugate() for j in range(n)] for k in range(nq)])
    L = [[acb(0)]*n for _ in range(n)]; mid = lambda v: acb(v.real.mid(), v.imag.mid())
    for i in range(n):
        for j in range(i+1):
            s = Gm[i, j]-sum((L[i][k]*L[j][k].conjugate() for k in range(j)), acb(0))
            L[i][j] = mid(acb(arb(s.real.mid()).sqrt())) if i == j else mid(s/L[j][j])
    E, dE = [], []
    for i in range(n):
        u, v = F[i], G[i]
        for k in range(i): lk = L[i][k]; u = [p-lk*q for p, q in zip(u, E[k])]; v = [p-lk*q for p, q in zip(v, dE[k])]
        E.append([p/L[i][i] for p in u]); dE.append([p/L[i][i] for p in v])
    M = acb_mat([[dE[i][k]*acb(W[k]) for k in range(nq)] for i in range(n)])*acb_mat([[E[j][k].conjugate() for j in range(n)] for k in range(nq)])   # <e_i', e_j>
    C = lambda A: np.array([[complex(v) for v in row] for row in A]).T
    Dm = -1j*np.array([[complex(M[i, j]) for i in range(n)] for j in range(n)])                      # D_kj = <-i e_j', e_k>
    rad = max(float(E[i][k].real.rad()) for i in range(n) for k in range(len(X)))
    return C([row[nq:] for row in E]), C([row[nq:] for row in dE]), Dm, rad
def pack(name, Z, F_test=False):
    t0 = time.time(); Z = [(complex(z), m) for z, m in Z]; N = sum(m for _, m in Z); R = max(abs(z) for z, _ in Z); ell = b-a
    g = np.concatenate([a+ell*0.5*np.logspace(-6, 0, 260), b-ell*0.5*np.logspace(-6, 0, 260), np.linspace(a, b, int(40*N+8*R*ell)+3)[1:-1]]); g = np.unique(g)
    pts = np.concatenate([[a, b], g]); bits = 300+30*N+int(6*max(abs(z.imag) for z, _ in Z)*ell); nq = int(R*ell/2+N+12*(R*ell+1)**(1/3))+60+bits//25
    E, dE, D, rad = system(Z, pts, bits, nq); ea, eb, Eg = E[0], E[1], E[2:]; Q = {p: np.outer(v.conj(), v) for p, v in (('a', ea), ('b', eb))}
    A = lambda s: D+(s+0.5j)*Q['b']+(s-0.5j)*Q['a']; herm = max(abs(A(s)-A(s).conj().T).max() for s in (0, 1))/abs(A(1)).max()
    Kd = (abs(Eg)**2).sum(1); dK = 2*(dE[2:]*Eg.conj()).sum(1).real; ka, kb = Eg@ea.conj(), Eg@eb.conj(); defa = abs(dK-(abs(kb)**2-abs(ka)**2)).max()/max(abs(ka).max(), abs(kb).max())**2
    qx, qw = np.polynomial.legendre.leggauss(4*nq); dd = np.minimum(g-a, b-g)
    tr = lambda f: np.trapezoid(f, g); defb = abs(tr((g-a)*abs(ka)**2+(b-g)*abs(kb)**2)/N-1)
    ss = np.linspace(0, 1, 41); mean = []; ev = []
    for s in ss:
        lam, V = np.linalg.eigh((A(s)+A(s).conj().T)/2); v = Eg@V; mean.append((dd[:, None]*abs(v)**2).max(0).mean()); ev.append((lam, abs(ea@V)**2+abs(eb@V)**2))
    l0, l1 = np.sort(ev[0][0]), np.sort(ev[-1][0]); allv = np.sort(np.concatenate([l0, l1])); mids = (allv[1:]+allv[:-1])/2; nmax = max(int((l0 <= x).sum()-(l1 <= x).sum()) for x in mids)
    rng = np.random.default_rng(0); H = np.linalg.qr(rng.normal(size=(N, N))+1j*rng.normal(size=(N, N)))[0]; rnd = (dd[:, None]*abs(Eg@H)**2).max(0).mean()
    out = '%-44s N=%3d | A_s self-adjoint %.0e, Lemma 1.2: (a) %.0e (b) %.0e, n(lambda)<=%d | mean over j of sup_J d|v_j(s)|^2: avg_s %.2f max_s %.2f (random basis %.2f) | K(a,a)+K(b,b)=%.3g' % (name, N, herm, defa, defb, nmax, np.mean(mean), max(mean), rnd, (abs(ea)**2+abs(eb)**2).sum())
    if F_test:
        edges = [(a+ell*2.0**(-k-1), a+ell*2.0**(-k)) for k in range(1, 9)]+[(b-ell*2.0**(-k), b-ell*2.0**(-k-1)) for k in range(1, 9)]; L = max(abs(l0).max(), abs(l1).max())+60*N/ell+60
        lam = np.linspace(-L, L, 4001); Fv = np.zeros(len(lam)); allam = np.concatenate([e[0] for e in ev]); Fe = np.zeros(len(allam))
        for x0, x1 in edges:
            t = np.linspace(x0, x1, int(60+(x1-x0)*(L*1.5+6*N))); h = t[1]-t[0]; Et = np.array([np.interp(t, pts[2:], Eg[:, j].real)+1j*np.interp(t, pts[2:], Eg[:, j].imag) for j in range(N)]).T if False else system(Z, t, bits, nq)[0]
            for p in (ea, eb):
                k = Et@p.conj()
                for lv, acc in ((lam, Fv), (allam, Fe)):
                    ph = np.exp(-1j*np.outer(lv, t))*k; c = np.concatenate([np.zeros((len(lv), 1)), np.cumsum((ph[:, 1:]+ph[:, :-1])*h/2, axis=1)], axis=1); acc += (x1-x0)*(abs(c)**2).max(1)
        IF = np.trapezoid(Fv, lam); m = np.concatenate([e[1] for e in ev]).reshape(len(ss), N); val = np.trapezoid((m*Fe.reshape(len(ss), N)).sum(1), ss); out += ' | int F/N=%.2f, Lemma 1.3 quotient %.2f' % (IF/N, val/(2*IF))
    print(out+' | rad %.0e, %.0f s' % (rad, time.time()-t0), flush=True)
def sets():
    rng = np.random.default_rng(11); S = []
    for n in (8, 16): S.append(('two clusters %d+%d, distance 8n' % (n, n), [(-4.0*n, n), (4.0*n, n)], n == 8))
    S.append(('0, 2^i with multiplicity 2^i/4, i<=6', [(0.0, 1)]+[(float(2**i), 2**i//4) for i in range(2, 7)], False))
    S.append(('0, +-2^i with multiplicity 2^i/8, i<=6', [(0.0, 1)]+[(sg*float(2**i), 2**i//8) for i in range(3, 7) for sg in (1, -1)], False))
    c = [0.0]
    for k in range(5): c = c+[x+8.0*2.2**k for x in c]
    S.append(('self-similar, 2^5 points, ratio 2.2', [(x, 1) for x in sorted(c)], False))
    S.append(('random real, N=16, mean gap 6', [(float(x), 1) for x in np.sort(rng.random(16))*96], True)); S.append(('random real, N=40, mean gap 6', [(float(x), 1) for x in np.sort(rng.random(40))*240], False))
    S.append(('2 pi k + noise 0.01, N=24', [(float(2*np.pi*k+0.01*rng.normal()), 1) for k in range(-12, 12)], False))
    S.append(('2 pi k with multiplicity 4, N=32', [(float(2*np.pi*k), 4) for k in range(-4, 4)], False))
    S.append(('random complex, |Re|<40, |Im|<10, N=16', [(complex(rng.uniform(-40, 40), rng.uniform(-10, 10)), 1) for _ in range(16)], True))
    S.append(('random complex, |Re|<60, |Im|<30, N=32', [(complex(rng.uniform(-60, 60), rng.uniform(-30, 30)), 1) for _ in range(32)], False))
    S.append(('i t, t=-30..30 step 4 (real exponentials)', [(complex(0, t), 1) for t in range(-30, 31, 4)], True))
    S.append(('complex points with multiplicity 4, N=24', [(complex(20*np.cos(t), 20*np.sin(t)), 4) for t in np.arange(6)*np.pi/3], False))
    return S
if __name__ == '__main__':
    t0 = time.time(); base = [('one real point', [(0.0, 1)], True), ('one complex point 3i', [(3j, 1)], True), ('one complex point 40i', [(40j, 1)], True), ('point of multiplicity 6', [(0.0, 6)], True), ('point of multiplicity 24', [(0.0, 24)], False), ('point of multiplicity 48', [(0.0, 48)], False)]
    for name, Z, F in base+sets(): pack(name, Z, F)
    print('time %.0f s' % (time.time()-t0))
