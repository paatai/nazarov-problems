# Curated by Paata Ivanisvili
# Audit 1 of reflectionless-codimension-one-growth: independent numerical checks.
#  A. (2.3) for a function w on R^2 with a smooth density (not in the class U; both sides are not zero).
#  B. (9.1) for u = |V|, V = x_1 x_2 in R^3 (measure on two crossing planes, u(z) != 0), and dW/drho.
#  C. (4.5) for u = |V|, V harmonic of degree 3 in R^3, with b, e not adapted to V.
import numpy as np
rng = np.random.default_rng(7)

# ---------------------------------------------------------------- A
def testA(n):
    c = np.array([[0.2, 0.1], [-0.4, 0.3]]); m = np.array([1.0, 0.7]); s = np.array([0.5, 0.35])
    H = lambda x: np.stack([0.3 + 0.4*x[..., 0] - 0.2*x[..., 1], -0.1 - 0.4*x[..., 1] - 0.2*x[..., 0]], -1)  # gradient of a harmonic polynomial
    def F(x):
        f = H(x)
        for ci, mi, si in zip(c, m, s):
            v = x - ci; q = np.sum(v*v, -1)
            f = f + mi*v*(-np.expm1(-q/si**2)/np.maximum(q, 1e-300))[..., None]
        return f
    rho = lambda x: sum(mi/(np.pi*si**2)*np.exp(-np.sum((x-ci)**2, -1)/si**2) for ci, mi, si in zip(c, m, s))
    def X(x):
        r2 = np.sum(x*x, -1); p = np.maximum(0.81 - r2, 0)**2
        return np.stack([p*(1 + x[..., 1]), p*(x[..., 0] - 0.5*x[..., 1]**2)], -1)
    # left side on a fine grid, DX by central differences
    N = 1200; g = (np.arange(N) + .5)/N*2 - 1; G = np.stack(np.meshgrid(g, g, indexing='ij'), -1); h = 1e-5
    f = F(G); T = f[..., :, None]*f[..., None, :] - .5*np.sum(f*f, -1)[..., None, None]*np.eye(2)
    DX = np.stack([(X(G + h*np.eye(2)[j]) - X(G - h*np.eye(2)[j]))/(2*h) for j in range(2)], -1)
    L = -np.sum(T*DX)*(2/N)**2/(2*np.pi)
    # right side: B = B(0,1), midpoint rule with n^2 points
    g = (np.arange(n) + .5)/n*2 - 1; P = np.stack(np.meshgrid(g, g, indexing='ij'), -1).reshape(-1, 2)
    P = P[np.sum(P*P, 1) < 1]; w = rho(P)*(2/n)**2; XP = X(P); near = np.zeros_like(P); D = 0.
    for i in range(len(P)):
        v = P[i] - P; q = np.sum(v*v, 1); q[i] = 1.; K = v/q[:, None]; K[i] = 0
        near[i] = (K*w[:, None]).sum(0); D += w[i]*np.sum(np.sum(K*(XP[i] - XP), 1)*w)
    Fout = F(P) - near
    return L, np.sum(np.sum(XP*Fout, 1)*w) + .5*D
for n in (40, 80):
    L, R = testA(n); print('A (2.3)  n=%d  left %.6f  right %.6f' % (n, L, R))

# ---------------------------------------------------------------- B
def sphere(N):
    t = (np.arange(N) + .5)/N; ph = 2*np.pi*(np.arange(2*N) + .5)/(2*N); ct = 2*t - 1
    C, Ph = np.meshgrid(ct, ph, indexing='ij'); S = np.sqrt(1 - C*C)
    return np.stack([S*np.cos(Ph), S*np.sin(Ph), C], -1).reshape(-1, 3), np.full(C.size, 4*np.pi/C.size)
V = lambda x: x[..., 0]*x[..., 1]
dV = lambda x: np.stack([x[..., 1], x[..., 0], 0*x[..., 0]], -1)
NS, WS = sphere(1500); gx, gw = np.polynomial.legendre.leggauss(12); ns, ws = sphere(160)
def disc(cent, r2, f):                       # integral of f over a disc in a coordinate plane, midpoint rule in polar coordinates
    if r2 <= 0: return 0.
    n = 600; r = np.sqrt(r2)*(np.arange(n) + .5)/n; a = 2*np.pi*(np.arange(n) + .5)/n; R, A = np.meshgrid(r, a, indexing='ij')
    return np.sum(f(cent[0] + R*np.cos(A), cent[1] + R*np.sin(A))*R)*np.sqrt(r2)/n*2*np.pi/n
def terms(z, rho, e):
    x = z + rho*NS; dS = WS*rho**2; v = V(x); F = np.sign(v)[:, None]*dV(x); ut = np.abs(v) - abs(V(z))
    ne = NS @ e; h = rho*ne; Fe = F @ e; Fp = F - Fe[:, None]*e; psi = ut - h*Fe; Y = np.sum(F*NS, 1) - ut/rho
    I2 = Ip = 0.
    for t, wt in zip(.5*rho*(gx + 1), .5*rho*gw):
        G = dV(z + t*ns); I2 += wt*t*t*np.sum(ws*np.sum(G*G, 1)); Ip += wt*t*t*np.sum(ws*(np.sum(G*G, 1) - (G @ e)**2))
    # Delta|V| = 2|grad V| H^2 on {V=0}; there u - u(z) = -|V(z)|
    M = -2*abs(V(z))*(disc(z[[1, 2]], rho**2 - z[0]**2, lambda p, q: np.abs(p)) + disc(z[[0, 2]], rho**2 - z[1]**2, lambda p, q: np.abs(p)))
    W = I2/rho**3 - np.sum(dS*ut**2)/rho**4
    lhs = 2*Ip + 2*M + rho**3*W + np.sum(dS*psi**2)/rho
    rhs = np.sum(dS*(rho*ne**2*np.sum(Fp**2, 1) + 2*psi*np.sum(Fp*NS, 1)))
    return lhs, rhs, W, M, np.sum(dS*Y**2)
for _ in range(4):
    z = rng.uniform(-.4, .4, 3); e = rng.normal(size=3); e /= np.linalg.norm(e); rho = rng.uniform(.6, 1.4)
    l, r, W, M, Y2 = terms(z, rho, e); d = 1e-2
    dW = (terms(z, rho + d, e)[2] - terms(z, rho - d, e)[2])/(2*d)
    print('B (9.1)  left %.5f  right %.5f   M %.4f   dW/drho %.4f  formula %.4f' % (l, r, M, dW, 2*Y2/rho**3 + 2*M/rho**4))

# ---------------------------------------------------------------- C
dV3 = lambda x: np.stack([x[..., 1]*x[..., 2] + 3*x[..., 0]**2 - 3*x[..., 1]**2, x[..., 0]*x[..., 2] - 6*x[..., 0]*x[..., 1], x[..., 0]*x[..., 1]], -1)
for _ in range(3):
    z = rng.uniform(-.5, .5, 3); c0 = rng.uniform(-.3, .3, 3); e = rng.normal(size=3); e /= np.linalg.norm(e); b = rng.uniform(.5, 1)
    A = B = 0.
    for t, wt in zip(.5*(gx + 1), .5*gw):    # chi = (1-|x-c0|^2)_+^3
        x = c0 + t*ns; F = dV3(x); Fe = F @ e; chi = (1 - t*t)**3; gc = -6*(1 - t*t)**2*t*ns
        Y = x - z; h = Y @ e; Z = Y + h[:, None]*e                       # y + k h e, k = 2
        q = F*np.sum(F*gc, 1)[:, None] - .5*np.sum(F*F, 1)[:, None]*gc - b*b*(np.outer(gc @ e, e) - .5*gc)
        A += wt*t*t*np.sum(ws*chi*(np.sum(F*F, 1) - Fe**2)); B += wt*t*t*np.sum(ws*np.sum(q*Z, 1))
    print('C (4.5)  left %.6f  right %.6f' % (A, B))
