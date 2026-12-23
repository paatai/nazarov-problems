# Curated by Paata Ivanisvili
import numpy as np, sys
from mean_width_ratio import poly, zon, zvol, sphere, minwidth
from scipy.spatial import ConvexHull
from scipy.interpolate import BSpline
# (*R): max_e 4 R_K(e) >= S_min^3/(64 wbar_min^3 |K|) ?   R_K(e) = (int sqrt A_e)^2/(h_K(e)|K|)
def bspl2(t, k0, k1, k2, k3):
    """quadratic B-spline density with integral 1, knots k0<=k1<=k2<=k3 (arrays), t scalar or array broadcast"""
    eps = 1e-12
    a = np.clip(t-k0, 0, None)**2/((k1-k0+eps)*(k2-k0+eps)*(k3-k0+eps))
    # use divided difference formula: B(t) = 3 * [k0..k3] (x-t)_+^2
    def p(x): return np.clip(x-t, 0, None)**2
    k = [k0, k1, k2, k3]
    d = 0
    return a
def area_fun(P, H, e, ts):
    # signed sum over boundary triangles: vol of cone(0,tri) as density in direction e
    S = P[H.simplices]@e                      # m,3
    vol = np.abs(np.einsum('ij,ij->i', P[H.simplices[:, 0]], np.cross(P[H.simplices[:, 1]], P[H.simplices[:, 2]])))/6
    K = np.sort(np.c_[np.zeros(len(S)), S], 1)
    K = K+np.arange(4)*1e-9*(1+np.abs(K).max())
    A = np.zeros(len(ts))
    for i, t in enumerate(ts):
        g = np.clip(K-t, 0, None)**2
        d1 = (g[:, 1:]-g[:, :-1])/(K[:, 1:]-K[:, :-1])
        d2 = (d1[:, 1:]-d1[:, :-1])/(K[:, 2:]-K[:, :-2])
        d3 = (d2[:, 1]-d2[:, 0])/(K[:, 3]-K[:, 0])
        A[i] = (3*d3*vol).sum()
    return np.clip(A, 0, None)
D = sphere(500); D = D[D[:, 2] > 0]
gl, gw = np.polynomial.legendre.leggauss(24)
def maxR(V):
    P = np.vstack([V, -V]); H = ConvexHull(P); vol = H.volume
    best = 0
    def R(e):
        h = (P@e).max(); ts = 0.5*h*(gl+1); A = area_fun(P, H, e, ts)
        return (2*0.5*h*(gw*np.sqrt(A)).sum())**2/(h*vol)
    vals = np.array([R(e) for e in D]); i = np.argsort(vals)[-3:]
    r = np.random.default_rng(0); m = vals.max()
    for j in i:
        e = D[j]; cur = vals[j]; s = 0.1
        for _ in range(60):
            f = e+s*r.normal(size=3); f /= np.linalg.norm(f); v = R(f)
            if v > cur: e, cur = f, v
            else: s *= 0.93
        m = max(m, cur)
    return 4*m, vals.min()*4
if __name__ == "__main__":
    r = np.random.default_rng(int(sys.argv[1]))
    for t in range(int(sys.argv[2])):
        mode = t % 3
        if mode == 0: V = r.normal(size=(r.integers(3, 12), 3)); 
        elif mode == 1:
            n = r.integers(3, 7); B = r.normal(size=(n, 3))*np.exp(.7*r.normal(size=(n, 1)))
            s = np.array(np.meshgrid(*[[-1, 1]]*n)).reshape(n, -1).T; V = s@B; V = V[:len(V)//2]
        else:
            m = r.integers(2, 7); an = np.sort(r.uniform(0, np.pi, m)); C = np.stack([np.cos(an), np.sin(an)], 1); C = np.vstack([C, -C]); V = np.c_[C, np.ones(2*m)]+r.normal(size=(2*m, 3))*10**r.uniform(-2, -.4)
        P, vol, N = poly(V)
        hK = lambda u: (u@P.T).max(1); hM = lambda u: np.abs(u@N.T).sum(1)
        w = minwidth(hK); S4 = minwidth(hM)
        rhs = S4**3/(w**3*vol); mr, mn = maxR(V)
        print("mode %d max4R=%.4f  RHS=%.4f  P=%.4f min4R=%.4f %s" % (mode, mr, rhs, zvol(N)/vol**2, mn, '' if mr >= rhs-1e-3 else '<<<'), flush=True)
