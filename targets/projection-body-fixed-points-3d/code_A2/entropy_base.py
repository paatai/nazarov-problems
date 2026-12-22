# Curated by Paata Ivanisvili
import numpy as np, sys
# test of (SE+): Q+(g) <= 0 for even densities g on S^2 (general, no symmetry)
# grid: Gauss-Legendre in z, uniform in phi. Circle integrals by interpolation-free evaluation of an analytic g.
def grid(nz, nph):
    z, w = np.polynomial.legendre.leggauss(nz)
    ph = 2*np.pi*(np.arange(nph)+0.5)/nph
    Z, P = np.meshgrid(z, ph, indexing='ij')
    s = np.sqrt(1-Z**2)
    X = np.stack([s*np.cos(P), s*np.sin(P), Z], -1).reshape(-1, 3)
    W = (np.outer(w, np.ones(nph))*2*np.pi/nph).ravel()
    return X, W

def frames(A):
    e = np.where(np.abs(A[:, [0]]) < 0.7, np.array([[1., 0, 0]]), np.array([[0., 1, 0]]))
    U = np.cross(A, e); U /= np.linalg.norm(U, axis=1, keepdims=True)
    V = np.cross(A, U)
    return U, V

def Qplus(g, nz=48, nph=96, nt=200):
    X, W = grid(nz, nph)
    half = X[:, 2] > 0
    X = X[half]; W = 2*W[half]           # even functions
    gX = g(X)
    G = np.abs(X@X.T)
    hK = 0.5*G@(W*gX)
    U, V = frames(X)
    th = np.pi*(np.arange(nt)+0.5)/nt
    f = np.zeros(len(X))
    c, s = np.cos(th), np.sin(th)
    m11 = np.zeros(len(X)); m12 = m11.copy(); m22 = m11.copy()
    for k in range(nt):
        q = g(c[k]*U+s[k]*V)
        m11 += q*c[k]**2; m12 += q*c[k]*s[k]; m22 += q*s[k]**2
    m11 *= 2*np.pi/nt; m12 *= 2*np.pi/nt; m22 *= 2*np.pi/nt
    f = m11*m22-m12**2
    hM = 0.5*G@(W*f)
    # density of S_M
    vol = np.sum(W*f*hK)/3
    vol2 = np.sum(W*gX*hM)/3
    # |M| = (1/3) int h_M dS_M ; S_M density = det of circle integral of f ; use |M| = (1/3) int h_{Pi M} f ... = V(M,M,M)
    # interpolate f on circles through its own formula is costly: use |M| = (4/3)... random formula: |M| = (1/3) int h_M m, m from f by quadrature below
    return X, W, gX, hK, f, hM, vol, vol2

def circle_f(g, A, nt):
    U, V = frames(A)
    th = np.pi*(np.arange(nt)+0.5)/nt
    m11 = np.zeros(len(A)); m12 = m11.copy(); m22 = m11.copy()
    for t in th:
        c, s = np.cos(t), np.sin(t)
        q = g(c*U+s*V)
        m11 += q*c*c; m12 += q*c*s; m22 += q*s*s
    k = 2*np.pi/nt
    return (m11*m22-m12**2)*k*k

def volM(X, W, f):
    # |M| for M = Z(f/2): |Z(rho)| = (4/3) iiint |det| rho rho rho ; rho = f/2 -> (1/6) sum |det| f f f
    # use h_M and S_M via support function second derivatives is noisy; do triple sum on a coarse subset by einsum
    w = W*f
    tot = 0.0
    n = len(X)
    B = 64
    for i in range(0, n, B):
        C = np.cross(X[i:i+B, None, :], X[None, :, :])       # b n 3
        D = np.abs(C@X.T)                                     # b n n
        tot += np.einsum('b,n,m,bnm->', w[i:i+B], w, w, D)
    return tot/6

def value(g, nz=24, nph=48, nt=160):
    X, W, gX, hK, f, hM, vol, vol2 = Qplus(g, nz, nph, nt)
    vM = volM(X, W, f)
    P = W*f*hK/(3*vol); Pp = W*gX*hM/(3*vol2)
    q = np.sum(P*np.log(f*hK**4))-np.sum(Pp*np.log(gX*hM**4))+np.log(vM/vol)
    return q, vM/vol**2, abs(vol-vol2)/vol

if __name__ == "__main__":
    one = lambda X: np.ones(len(X))
    print("ball", value(one), 3*np.pi**2/4)
    D = np.array([1., 1.7, 0.6])
    ell = lambda X: 1/((X*D)**2).sum(-1)**2
    print("ellipsoid", value(ell))
    r = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    for t in range(6):
        k = r.integers(2, 6)
        C = r.normal(size=(k, 3)); C /= np.linalg.norm(C, axis=1, keepdims=True)
        kap = r.uniform(1, 8); a = r.uniform(0.3, 1, size=k); b = 10**r.uniform(-2, 0)
        g = lambda X: b+(a*np.exp(kap*((X@C.T)**2-1))).sum(-1)
        print("bumps k=%d kap=%.1f b=%.3f" % (k, kap, b), value(g), flush=True)
