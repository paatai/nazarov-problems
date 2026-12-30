# Curated by Paata Ivanisvili
# Independent check of formula (3.1): det(f_i(x_j)) v = Delta(x)/prod_{j<k} j! * C(diag x) v with ONE vector v for all x,
# C(X) = int_{U(k)} e^{i tr(M U X U*)} tensor_s (U X U* - t_s) dU, k = 2 and k = 3 (spectral quadrature on the flag manifold,
# torus average done exactly by projection on the weight preserving part).
import numpy as np, sys, math
from numpy.polynomial import polynomial as P
from w_test import wron_poly

def kron_all(L):
    r = L[0]
    for a in L[1:]: r = np.kron(r, a)
    return r

def weight_mask(k, d):
    idx = np.array(np.meshgrid(*[np.arange(k)]*d, indexing='ij')).reshape(d, -1).T
    w = np.stack([(idx == a).sum(1) for a in range(k)], 1)
    return np.all(w[:, None, :] == w[None, :, :], axis=2)

def C_op(mu, t, x, n1=14, n2=14):
    k = len(mu); d = len(t); M = np.diag(mu); I = np.eye(k)
    g, wg = np.polynomial.legendre.leggauss(n1); phi = 2*np.pi*np.arange(n2)/n2
    tot = np.zeros((k**d, k**d), complex)
    def add(A, w):
        nonlocal tot
        tot += w*np.exp(1j*np.trace(M @ A).real)*kron_all([A-s*I for s in t])
    if k == 2:
        for c, wc in zip(g, wg):
            s = math.sqrt(1-c*c)
            n = np.array([[c, s], [s, -c]])       # phi = 0, the angle phi is a torus angle
            add((x[0]+x[1])/2*I+(x[0]-x[1])/2*n, wc/2)
    else:
        gs = (g+1)/2; ws = wg/2
        for a1, w1 in zip(gs, ws):
            for a2, w2 in zip(gs, ws):
                a = a1; b = (1-a1)*a2; c = (1-a1)*(1-a2); jac = (1-a1)*2     # uniform law on the simplex
                u3 = np.sqrt(np.array([a, b, c])); Q, _ = np.linalg.qr(np.column_stack([u3, np.eye(3)[:, :2]]))
                W = Q[:, 1:3]
                for cc, wc in zip(g, wg):
                    ss = math.sqrt(1-cc*cc)
                    for ph in phi:
                        n = np.array([[cc, ss*np.exp(-1j*ph)], [ss*np.exp(1j*ph), -cc]])
                        B = W @ ((x[0]+x[1])/2*np.eye(2)+(x[0]-x[1])/2*n) @ W.T
                        add(x[2]*np.outer(u3, u3)+B, w1*w2*jac*wc/2/n2)
    return tot*weight_mask(k, d)

def det_norm(mu, pol, x):
    k = len(mu); d = sum(len(p)-1 for p in pol); c = wron_poly(mu, pol)[d]
    A = np.array([[P.polyval(xx, pol[j])*np.exp(1j*mu[j]*xx) for j in range(k)] for xx in x])
    V = np.prod([x[j]-x[i] for i in range(k) for j in range(i+1, k)])
    return np.linalg.det(A)/c/V*np.prod([math.factorial(j) for j in range(k)])

if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]))
    for k, degs, n1, n2 in ((2, (1, 1), 24, 1), (2, (2, 1), 24, 1), (2, (2, 2), 24, 1), (3, (1, 1, 0), 12, 12), (3, (1, 1, 1), 12, 12)):
        d = sum(degs)
        for rep in range(2):
            mu = np.sort(rng.normal(size=k))*1.2+0.4*np.arange(k)
            pol = [np.concatenate([rng.normal(size=dd)+1j*rng.normal(size=dd), [1.0]]) for dd in degs]
            w = wron_poly(mu, pol)[:d+1]; t = P.polyroots(w)
            x = np.sort(rng.normal(size=k)); y = np.sort(rng.normal(size=k))
            Cx = C_op(mu, t, x, n1, n2); Cy = C_op(mu, t, y, n1, n2)
            lx, ly = det_norm(mu, pol, x), det_norm(mu, pol, y)
            # common vector: null space of the stacked matrix
            N = np.vstack([Cx-lx*np.eye(len(Cx)), Cy-ly*np.eye(len(Cy))])
            sv = np.linalg.svd(N)[1]; s1 = np.linalg.svd(Cx-lx*np.eye(len(Cx)))[1]
            print("k", k, "degs", degs, "quadrature", n1, n2, "| smallest sing. values of [C(x)-lx; C(y)-ly]: %.2e %.2e" % (sv[-1], sv[-2]), "| norm C(x) %.3f <= prod max %.3f, |lx| = %.3f" % (np.linalg.norm(Cx, 2), np.prod([max(abs(xx-s) for xx in x) for s in t]), abs(lx)), flush=True)
