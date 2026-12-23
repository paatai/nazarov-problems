# Curated by Paata Ivanisvili
import numpy as np, sys
from entropy_base import grid, frames
# faster: all quantities by circle integrals; tests (SE+) Q+ <= 0 and (U) Ups(Pi K) <= Ups(K)
def circ(fun, A, nt):
    U, V = frames(A)
    th = np.pi*(np.arange(nt)+0.5)/nt
    m11 = np.zeros(len(A)); m12 = m11.copy(); m22 = m11.copy()
    for t in th:
        c, s = np.cos(t), np.sin(t)
        q = fun(c*U+s*V)
        m11 += q*c*c; m12 += q*c*s; m22 += q*s*s
    k = 2*np.pi/nt
    return (m11*m22-m12**2)*k*k

def run(g, nz=36, nph=72, nt=96, nt2=64):
    X, W = grid(nz, nph)
    h = X[:, 2] > 0
    X = X[h]; W = 2*W[h]
    G = np.abs(X@X.T)
    gX = g(X)
    F = lambda A: circ(g, A, nt)
    f = F(X)
    m = circ(F, X, nt2)
    hK = 0.5*G@(W*gX); hM = 0.5*G@(W*f); 
    volK = np.sum(W*f*hK)/3; volK2 = np.sum(W*gX*hM)/3; volM = np.sum(W*m*hM)/3
    Pa = W*f*hK/(3*volK); Px = W*gX*hM/(3*volK2)
    Qp = np.sum(Pa*np.log(f*hK**4))-np.sum(Px*np.log(gX*hM**4))+np.log(volM/volK)
    UK = np.sum(Pa*np.log(f*hK**4))-2*np.log(volK)
    PM = W*m*hM/(3*volM)
    UM = np.sum(PM*np.log(m*hM**4))-2*np.log(volM)
    return Qp, volM/volK**2, UK, UM

if __name__ == "__main__":
    one = lambda X: np.ones(len(X))
    print("ball", run(one), 3*np.pi**2/4, flush=True)
    r = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    kmax = float(sys.argv[3]) if len(sys.argv) > 3 else 12
    for t in range(N):
        k = r.integers(1, 7)
        C = r.normal(size=(k, 3)); C /= np.linalg.norm(C, axis=1, keepdims=True)
        kap = r.uniform(1, kmax, size=k); a = r.uniform(0.2, 1, size=k); b = 10**r.uniform(-3, 0)
        mode = r.integers(0, 3)
        if mode == 0:
            g = lambda X: b+(a*np.exp(kap*((X@C.T)**2-1))).sum(-1)
        elif mode == 1:   # bands around great circles
            g = lambda X: b+(a*np.exp(-kap*(X@C.T)**2)).sum(-1)
        else:             # near prism: pole + equator with azimuthal structure
            n1 = r.integers(1, 5); e1 = r.uniform(0, 0.95); kk = r.uniform(2, kmax)
            g = lambda X: b+np.exp(kk*(X[..., 2]**2-1))*a[0]+np.exp(-kk*X[..., 2]**2)*(1+e1*np.cos(2*n1*np.arctan2(X[..., 1], X[..., 0])))
        q = run(g)
        print("mode %d k=%d b=%.4f  Q+=%.5f  kappa=%.4f  Ups(K)=%.4f Ups(PiK)=%.4f  diff=%.5f" % (mode, k, b, q[0], q[1], q[2], q[3], q[3]-q[2]), flush=True)
