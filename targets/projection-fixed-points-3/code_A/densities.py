# Curated by Paata Ivanisvili
# Random even positive densities on S^2 (three families) and Steiner symmetrisation of the star body C with rho_C^4 = f along e_3.
import numpy as np

def rotation(rng):
    q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
    return q

def random_density(rng, mode):
    """mode: 'bumps' (sum of bumps and bands), 'cube' (three orthogonal correlated Gaussian bumps), 'prism' (one bump + one band)"""
    if mode == 'bumps':
        nb = rng.integers(1, 7); km = rng.choice([5, 15, 40]); U = [rng.normal(size=3) for _ in range(nb)]; U = [u/np.linalg.norm(u) for u in U]
        K = rng.uniform(2, km, nb); W = rng.uniform(.1, 1, nb); c0 = 10**rng.uniform(-3, 0); ty = rng.random(nb) < .7
        def fun(x):
            f = c0*np.ones(x.shape[1:])
            for u, k, w, b in zip(U, K, W, ty):
                t = np.tensordot(u, x, 1); f = f+w*(np.exp(k*(t*t-1))*k if b else np.exp(-k*t*t)*np.sqrt(k))
            return f
    elif mode == 'cube':
        Q = rotation(rng); Ms = []
        for i in range(3):
            A = rng.normal(size=(2, 2)); Ms.append((A @ A.T+.3*np.eye(2))*rng.uniform(3, 10))
        c0 = 10**rng.uniform(-3, -1)
        def fun(x):
            y = np.tensordot(Q, x, 1); f = c0*np.ones(x.shape[1:])
            for i in range(3):
                a, b = [j for j in range(3) if j != i]; n = y[i]**2+1e-12; M = Ms[i]
                q = (M[0, 0]*y[a]**2+2*M[0, 1]*y[a]*y[b]+M[1, 1]*y[b]**2)/n
                f = f+np.exp(-np.minimum(q, 500))*np.sqrt(np.linalg.det(M))/np.maximum(np.abs(y[i]), .05)**4*(np.abs(y[i]) > .05)
            return f
    else:
        Q = rotation(rng); A = rng.normal(size=(2, 2)); M = (A @ A.T+.3*np.eye(2))*rng.uniform(3, 9); k = rng.uniform(4, 20); c = rng.normal(size=4)*.4; c0 = 10**rng.uniform(-3, -1); mass = rng.uniform(.4, 3)
        def fun(x):
            y = np.tensordot(Q, x, 1); r2 = y[0]**2+y[1]**2; th = np.arctan2(y[1], y[0]); n = y[2]**2+1e-12
            f = np.exp(-k*(1+.6*np.cos(2*th+c[0]*3))*y[2]**2/(r2+1e-12))*np.exp(c[1]*np.cos(2*th)+c[2]*np.sin(4*th)+c[3]*np.cos(4*th))*np.sqrt(k)
            q = (M[0, 0]*y[0]**2+2*M[0, 1]*y[0]*y[1]+M[1, 1]*y[1]**2)/n
            return c0+f+mass*np.exp(-np.minimum(q, 500))*np.sqrt(np.linalg.det(M))
    return fun

def steiner(S, fun, N=8001):
    """symmetric decreasing rearrangement of t -> f(e_phi + t e_3), f homogeneous of degree -4, for every azimuth phi"""
    a = (np.arange(N)+.5)/N*np.pi-np.pi/2; t = np.tan(a); dt = np.pi/N/np.cos(a)**2; out = np.zeros((S.Nt, S.Np)); tt = S.ct/S.st
    for j in range(S.Np):
        ph = S.ph[j]; X = np.stack([np.cos(ph)*np.ones(N), np.sin(ph)*np.ones(N), t]); fv = fun(X/np.linalg.norm(X, axis=0))/np.sum(X*X, axis=0)**2
        o = np.argsort(-fv); cum = np.cumsum(dt[o]); out[:, j] = np.interp(2*np.abs(tt), cum-dt[o]/2, fv[o])/S.st**4
    return out
