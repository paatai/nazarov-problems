# Curated by Paata Ivanisvili
# Hostile audit of (4.3) (N108, additions A2), evidence only: the Jacobian of (X,Y,Z) -> (a,b,c) (vertices -> sides of a spherical triangle) by finite differences,
# and Q(g) = D(p|p') - 4 I by quadrature / Monte Carlo for a random smooth even density g on the sphere, K = Z(g/2).
import numpy as np, math
rng = np.random.default_rng(43); unit = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True)
def frame(x): a = unit(np.cross(x, [1., .3, .2])); return a, np.cross(x, a)
def sides(T): X, Y, Z = T; s = np.sign(np.linalg.det(T)); return np.array([s * unit(np.cross(Y, Z)), s * unit(np.cross(Z, X)), s * unit(np.cross(X, Y))])
err = 0
for _ in range(20):
    T = unit(rng.normal(size=(3, 3))); S = sides(T); J = np.zeros((6, 6)); e = 1e-6
    for k in range(3):
        for j, t in enumerate(frame(T[k])):
            P, Mn = T.copy(), T.copy(); P[k] = unit(T[k] + e * t); Mn[k] = unit(T[k] - e * t); d = (sides(P) - sides(Mn)) / (2 * e)
            for l in range(3): J[2 * l:2 * l + 2, 2 * k + j] = [d[l] @ f for f in frame(S[l])]
    x = lambda u, v: np.linalg.norm(np.cross(u, v)); d1, d2 = abs(np.linalg.det(T)), abs(np.linalg.det(S)); err = max(err, abs(abs(np.linalg.det(J)) / (d2 / d1)**3 - 1), abs(d2 / (d1**2 / (x(T[0], T[1]) * x(T[1], T[2]) * x(T[2], T[0]))) - 1))
print('Jacobian (|det(a,b,c)|/|det(X,Y,Z)|)^3 and the formula for det(a,b,c): largest relative error %.1e' % err)
# grid on the sphere
nz, nf = 48, 96; z, wz = np.polynomial.legendre.leggauss(nz); f = np.arange(nf) * 2 * np.pi / nf; G = np.array([(math.sqrt(1 - c * c) * math.cos(t), math.sqrt(1 - c * c) * math.sin(t), c) for c in z for t in f]); w = np.repeat(wz, nf) * 2 * np.pi / nf; ang = (np.arange(180) + .5) * np.pi / 180
for case in range(4):
    B = rng.normal(size=(3, 3)); B = B + B.T; v0 = unit(rng.normal(size=3)); amp = [.3, .6, 1., 1.5][case]; g = lambda U: np.exp(amp * (np.einsum('...i,ij,...j->...', U, B, U) / 2 + np.cos(3 * (U @ v0)**2)))
    def Phi(dens, L):                                                     # density of the surface area measure of Z(dens/2) at the normals L: (1/2) int int |x x y|^2 dens dens over the great circle  (derived from Phi and |x x y| dx dy)
        out = np.zeros(len(L))
        for i, n in enumerate(L):
            a, b = frame(n); C = np.cos(ang)[:, None] * a + np.sin(ang)[:, None] * b; d = dens(C); s2 = np.sin(ang[:, None] - ang[None, :])**2; out[i] = .5 * 4 * (d[:, None] * d[None, :] * s2).sum() * (np.pi / 180)**2 / 2
        return out
    gG = g(G); hK = .5 * np.abs(G @ G.T) @ (w * gG); fG = Phi(g, G); vol = (hK * fG * w).sum() / 3; hM = .5 * np.abs(G @ G.T) @ (w * fG)                                    # h_K, density f of S_K, |K|, h_{Pi K}
    fine = Phi(g, G[:1]);                                                 # density of S_M, for |M|
    from scipy.interpolate import RegularGridInterpolator
    fi = RegularGridInterpolator((z, np.r_[f, 2 * np.pi]), np.c_[fG.reshape(nz, nf), fG.reshape(nz, nf)[:, :1]], method='cubic', bounds_error=False, fill_value=None); fun = lambda U: fi((U[..., 2], np.mod(np.arctan2(U[..., 1], U[..., 0]), 2 * np.pi)))
    volM = (hM * Phi(fun, G) * w).sum() / 3; lawS, lawX = w * fG * hK / (3 * vol), w * gG * hM / (3 * vol)
    Q = (lawS * np.log(fG * hK**4)).sum() - (lawX * np.log(gG * hM**4)).sum() + math.log(volM / vol)
    # D and I by Monte Carlo over triples from g x g x g with weights |det|
    N = 1500000; pg = w * gG / (w * gG).sum(); I = rng.choice(len(G), size=(3, N), p=pg); X, Y, Z = G[I[0]], G[I[1]], G[I[2]]; jit = lambda U: U                                # (grid points as nodes of the quadrature)
    dt = np.abs(np.einsum('ij,ij->i', X, np.cross(Y, Z))); W = dt / dt.sum(); cr = lambda U, V: np.linalg.norm(np.cross(U, V), axis=1); ok = dt > 1e-9; X, Y, Z, dt, W, I = X[ok], Y[ok], Z[ok], dt[ok], W[ok], I[:, ok]
    a, b, c = unit(np.cross(Y, Z)), unit(np.cross(Z, X)), unit(np.cross(X, Y)); dabc = dt**2 / (cr(X, Y) * cr(Y, Z) * cr(Z, X)); E = lambda q: (W * q).sum()
    lf = sum(np.log(fun(q)) for q in (a, b, c)); lg = np.log(gG[I[0]]) + np.log(gG[I[1]]) + np.log(gG[I[2]])
    D = E(lg + np.log(dt) - math.log(6 * vol) - (lf + np.log(dabc) - math.log(6 * volM)) - 3 * np.log(dabc / dt))
    Hs = -(lawS * np.log(fG * hK / (3 * vol))).sum(); Hx = -(lawX * np.log(gG * hM / (3 * vol))).sum(); XA = np.abs(np.einsum('ij,ij->i', X, a)); In = Hs - Hx - E(np.log(XA)) + 2 * E(np.log(cr(X, Y)))
    print('case %d: int g h_M/(3|K|) = %.5f, |K| two ways %.5f; Q = %.5f, D - 4I = %.5f (D = %.5f, I = %.5f)' % (case, lawX.sum(), (np.abs(np.linalg.det(np.stack([G[I[0][:1000]], G[I[1][:1000]], G[I[2][:1000]]], 1))).mean() > 0) * vol, Q, D - 4 * In, D, In))
