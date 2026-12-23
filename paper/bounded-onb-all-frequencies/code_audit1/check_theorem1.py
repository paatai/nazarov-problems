# Curated by Paata Ivanisvili
# evidence only: (i) check of Theorem 1's ingredients; (ii) the question in Section 1.6 (eigenvectors of (D+D*)/2)
import mpmath as mp, random, sys
import numpy as np
mp.mp.dps = 60
random.seed(5)


def basis_orth(funcs, derivs, nodes, wts):
    """orthonormalize columns of values (mp) in L2(J) by Cholesky; return values, derivative values"""
    n = len(funcs)
    F = mp.matrix(len(nodes), n); G = mp.matrix(len(nodes), n)
    return F, G


def gl(a, b, m):
    x, w = np.polynomial.legendre.leggauss(m)
    return x, w


def run_real_clusters(clusters, a=-1.0, b=2.0, s_list=(0.0, 0.5, 1.0), nx=1500):
    """clusters: list of (xi, mult). Work with the well conditioned basis e^{i xi x} p_k(x) (Legendre on J),
    then orthonormalize numerically by QR in double precision with a fine Gauss rule."""
    ell = b - a; c = (a + b) / 2
    maxf = max(abs(x) for x, _ in clusters); N = sum(m for _, m in clusters)
    m = int(60 + 4 * N + 1.2 * maxf * ell)
    t, w = np.polynomial.legendre.leggauss(m)
    x = c + ell / 2 * t; w = w * ell / 2
    # evaluation grid including ends
    y = c + ell / 2 * np.cos(np.linspace(np.pi, 0, nx)); y[0] = a; y[-1] = b
    def cols(pts):
        tt = (pts - c) * 2 / ell; V = []; dV = []
        for xi, mult in clusters:
            for k in range(mult):
                co = np.zeros(k + 1); co[k] = np.sqrt((2 * k + 1) / ell)
                P = np.polynomial.legendre.Legendre(co)
                p = P(tt); dp = P.deriv()(tt) * 2 / ell if k > 0 else 0 * tt
                e = np.exp(1j * xi * pts)
                V.append(e * p); dV.append(e * (dp + 1j * xi * p))
        return np.array(V).T, np.array(dV).T
    V, dV = cols(x); Vy, dVy = cols(y)
    W = np.sqrt(w)[:, None]
    Q, R = np.linalg.qr(W * V)
    cond = np.linalg.cond(R)
    Ri = np.linalg.inv(R)
    E = V @ Ri; dE = dV @ Ri; Ey = Vy @ Ri
    D = (np.conj(E).T * w) @ (-1j * dE)           # D_{jk} = <D e_k, e_j>
    ea = Ey[0]; eb = Ey[-1]
    # Q_p: <Q_p e_k, e_j> = e_k(p) conj(e_j(p))
    Qa = np.outer(np.conj(ea), ea); Qb = np.outer(np.conj(eb), eb)
    chk = np.abs(D - np.conj(D).T + 1j * (Qb - Qa)).max() / max(1, np.abs(D).max())
    d = np.minimum(y - a, b - y)
    out = []
    for s in s_list:
        A = (D + np.conj(D).T) / 2 + s * (Qa + Qb)
        lam, U = np.linalg.eigh((A + np.conj(A).T) / 2)
        v = Ey @ U
        sup = (d[:, None] * np.abs(v) ** 2).max(axis=0)
        out.append((round(float(sup.max()), 3), round(float(sup.mean()), 3)))
    return N, cond, chk, out


if __name__ == '__main__':
    print('one point (polynomials):')
    for n in (4, 8, 16, 32, 64, 128):
        N, cond, chk, out = run_real_clusters([(0.0, n)])
        print(N, 'cond %.1e' % cond, 'chk %.1e' % chk, '(max, mean) of sup d|v|^2 for s=0, 1/2, 1:', out)
    print('two clusters at distance q n:')
    for n in (4, 8, 16, 32):
        for q in (1.5, 3, 8):
            N, cond, chk, out = run_real_clusters([(0.0, n), (q * n, n)])
            print(n, q, 'cond %.1e' % cond, 'chk %.1e' % chk, out)
    print('random clusters:')
    for tr in range(12):
        r = random.randint(2, 6); cl = []; pos = 0.0
        for i in range(r):
            mu = random.choice([1, 2, 4, 8, 16]); cl.append((pos, mu)); pos += random.uniform(1.5, 6) * (mu + 8)
        N, cond, chk, out = run_real_clusters(cl)
        print(N, [c[1] for c in cl], 'cond %.1e' % cond, 'chk %.1e' % chk, out)
