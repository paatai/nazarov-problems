"""Monte Carlo test of the discrete inequality  ||sum c_P F_P||_p^p <= C sum |c_P|^p r_P^2  in R^3.

F_P(x) = (r/R) Phi(R - r),  R = |x-y|,  P = (y, r); this is the smoothed sphere (up to a constant and the
negligible term Phi(R+r)), Phi = Re F^{-1}chi with a bump chi supported in [1/2, 2].
Estimator: importance sampling from q = sum_P w_P * (density of a random point of the shell of P);
ratio := ||sum c_P F_P||_p^p / sum_P ||c_P F_P||_p^p   (= 1 for disjoint spheres).
Usage: python3 refute_mc.py CONFIG p seed samples
"""
import sys, numpy as np

rho = np.linspace(0.5, 2.0, 4001)[1:-1]
chi = np.exp(-1.0 / ((rho - 0.5) * (2.0 - rho)))
chi /= chi.sum() * (rho[1] - rho[0])
UMAX = 40.0
ugrid = np.arange(-UMAX, UMAX + 1e-9, 0.01)
Phi = np.zeros_like(ugrid)
for i in range(0, len(ugrid), 500):
    Phi[i:i+500] = np.cos(2*np.pi*np.outer(ugrid[i:i+500], rho)) @ chi * (rho[1]-rho[0])
Phi_f = lambda u: np.interp(u, ugrid, Phi, left=0.0, right=0.0)

def make_density(p):
    a = np.abs(Phi)**p
    a = 0.9 * a / (a.sum()*0.01) + 0.1 / (2*UMAX)
    a /= a.sum()*0.01
    cdf = np.cumsum(a)*0.01
    return a, cdf

def estimate(Y, R0, c, p, S, rng, chunk=20000):
    Y = np.asarray(Y, float); R0 = np.asarray(R0, float); c = np.asarray(c, complex)
    N = len(R0)
    dens, cdf = make_density(p)
    normPhi = np.sum(np.abs(Phi)**p)*0.01
    w = np.abs(c)**p * R0**2
    w /= w.sum()
    tot = 0.0; tot2 = 0.0; n = 0
    vals = []
    while n < S:
        m = min(chunk, S-n)
        idx = rng.choice(N, size=m, p=w)
        uu = np.interp(rng.random(m), np.concatenate([[0.0], cdf]), np.concatenate([[ugrid[0]], ugrid + 0.01]))
        omega = rng.normal(size=(m, 3)); omega /= np.linalg.norm(omega, axis=1, keepdims=True)
        rad = np.maximum(R0[idx] + uu, 1e-3)
        X = Y[idx] + rad[:, None]*omega
        G = np.zeros(m, complex); q = np.zeros(m); den = np.zeros(m)
        for k in range(0, N, 2000):
            D = np.linalg.norm(X[:, None, :] - Y[None, k:k+2000, :], axis=2)
            U = D - R0[None, k:k+2000]
            ph = Phi_f(U)
            amp = R0[None, k:k+2000] / np.maximum(D, 1e-3)
            G += (amp*ph) @ c[k:k+2000]
            cell = np.clip(((U + UMAX)/0.01).astype(int), 0, len(dens)-1)
            inside = np.abs(U) <= UMAX
            q += ((dens[cell]*inside) / (4*np.pi*np.maximum(D, 1e-3)**2)) @ w[k:k+2000]
            den += (np.abs(amp*ph)**p) @ (np.abs(c[k:k+2000])**p)
        # integral |G|^p / sum ||c_P F_P||_p^p  with sum ||c_PF_P||^p = 4 pi ||Phi||_p^p sum |c|^p r^2 (amp~1)
        vals.append(np.where(q > 0, np.abs(G)**p / np.where(q > 0, q, 1.0), 0.0))
        n += m
    vals = np.concatenate(vals)
    norm = 4*np.pi*normPhi*np.sum(np.abs(c)**p * R0**2)
    return vals.mean()/norm, vals.std()/np.sqrt(len(vals))/norm

def config(name, rng, L, N, s=1.0, extra=None):
    th = np.array([1.0, 0, 0])
    if name == 'ray':            # light ray, spacing s
        t = np.arange(N)*s
        return np.outer(t, th), L + t
    if name == 'sparse_ray':
        t = np.arange(N)*s
        return np.outer(t, th), L + t
    if name == 'bundle':         # m parallel light rays, transverse unit lattice disc
        m = int(extra)
        k = int(np.ceil(np.sqrt(m)))
        off = np.array([(0, a, b) for a in range(-k, k+1) for b in range(-k, k+1)])
        off = off[np.argsort(np.sum(off**2, axis=1))][:m]
        t = np.arange(N)*s
        Y = (np.outer(t, th)[:, None, :] + off[None, :, :]).reshape(-1, 3)
        return Y, np.repeat(L + t, m)
    if name == 'hyperbola':      # all spheres through a circle of radius a=extra in the plane x1=0
        a = float(extra); z = (np.arange(N) - N//2)*s
        return np.outer(z, th), np.sqrt(a*a + z*z)
    if name == 'walk':           # transverse random walk along a light ray, step extra
        t = np.arange(N)*s
        st = rng.normal(size=(N, 2))*float(extra)/np.sqrt(2)
        wlk = np.cumsum(st, axis=0)
        Y = np.outer(t, th); Y[:, 1:] += wlk
        return Y, L + t
    if name == 'nullwalk':       # each step (theta_j,1), theta_j random in a cap of radius extra
        d = rng.normal(size=(N, 3))*float(extra); d[:, 0] = 0
        th_j = th + d; th_j /= np.linalg.norm(th_j, axis=1, keepdims=True)
        Y = np.cumsum(th_j*s, axis=0)
        return Y, L + np.arange(1, N+1)*s
    if name == 'cantor':         # product Cantor set y in C*theta, r in L + C, C = {sum eps_j 4^j}
        J = int(np.log2(N))//2
        C = np.array([sum(((k >> j) & 1)*4**j for j in range(J)) for k in range(2**J)], float)*s
        Y = np.array([[c, 0, 0] for c in C for _ in C]); r = np.array([L + b for _ in C for b in C])
        return Y, r
    if name == 'cantor3':        # centres in a 3-d Cantor dust, radii Cantor
        J = max(1, int(np.log2(N))//4)
        C = np.array([sum(((k >> j) & 1)*4**j for j in range(J)) for k in range(2**J)], float)*s
        Y = []; r = []
        for a in C:
            for b in C:
                for e in C:
                    for f in C:
                        Y.append((a, b, e)); r.append(L + f)
        return np.array(Y), np.array(r)
    if name == 'lattice2':       # 2-d lattice generated by two null vectors, opening angle extra
        al = float(extra); e2 = np.array([np.cos(al), np.sin(al), 0])
        K = int(np.sqrt(N)); Y = []; r = []
        for i in range(K):
            for j in range(K):
                Y.append(i*s*th + j*s*e2); r.append(L + (i+j)*s)
        return np.array(Y), np.array(r)
    raise SystemExit(name)

if __name__ == '__main__':
    name = sys.argv[1]; p = float(sys.argv[2]); seed = int(sys.argv[3]); S = int(sys.argv[4])
    extra = sys.argv[5] if len(sys.argv) > 5 else None
    s = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
    Lfac = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
    rng = np.random.default_rng(seed)
    for N in [8, 32, 128, 512]:
        L = max(10.0, Lfac*N*s)
        Y, r = config(name, rng, L, N, s, extra)
        c = np.ones(len(r))
        rat, err = estimate(Y, r, c, p, S, rng)
        eps = rng.choice([-1.0, 1.0], size=len(r))
        rat2, err2 = estimate(Y, r, eps, p, S, rng)
        print(f"{name:10s} extra={extra} s={s} p={p:.3f} N={N:4d} #P={len(r):5d} L={L:7.1f}  ratio(c=1)={rat:7.3f}+-{err:.3f}"
              f"  ratio(signs)={rat2:7.3f}+-{err2:.3f}", flush=True)
