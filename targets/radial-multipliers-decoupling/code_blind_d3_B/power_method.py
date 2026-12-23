"""Curated by Paata Ivanisvili
Attempt to refute the discrete inequality (d = 3, flat model) with optimized coefficients: monotone ascent for
   sup_c || sum_P c_P phi(t-pi_omega(P)) ||_{L^p(S^2 x R)} / ||c||_p ,  1 < p < 2  (maximization of a convex function on a ball).
The quadrature on S^2 is coarse, so this can only overestimate; the interesting point is growth in N."""
import numpy as np, sys, time
rng = np.random.default_rng(7)
h = 0.25; rho = np.linspace(0.5, 1.5, 201)[1:-1]
chi = np.exp(-1.0 / (1 - (2 * (rho - 1)) ** 2) + 1.0)
tt = np.arange(-60, 61) * h; phi = np.exp(2j * np.pi * np.outer(tt, rho)) @ chi * (rho[1] - rho[0])
psi = lambda z, a: z * np.maximum(np.abs(z), 1e-300) ** (a - 2)

def sup_ratio(Y, R, om, w, p, it=15):
    x = R[None, :] + om @ Y.T; k = np.round(x / h).astype(np.int64); k -= k.min(axis=1, keepdims=True)
    n = k.max() + 1; L = 1 << int(np.ceil(np.log2(n + len(phi)))); m, N = k.shape
    ph = np.fft.fft(phi, L); flat = (k + L * np.arange(m)[:, None]).ravel()
    def fwd(c):
        cc = np.broadcast_to(c, (m, N)).ravel()
        f = (np.bincount(flat, cc.real, m * L) + 1j * np.bincount(flat, cc.imag, m * L)).reshape(m, L)
        return np.fft.ifft(np.fft.fft(f, axis=1) * ph, axis=1)
    def adj(g):
        gg = np.fft.ifft(np.fft.fft(g, axis=1) * ph.conj(), axis=1).ravel()[flat].reshape(m, N)
        return (w[:, None] * gg).sum(axis=0) * h
    best = 0
    for start in range(2):
        c = np.ones(N, complex) if start == 0 else np.exp(2j * np.pi * rng.random(N))
        for _ in range(it):
            c /= np.sum(np.abs(c) ** p) ** (1 / p); g = fwd(c)
            val = (np.sum(w[:, None] * np.abs(g) ** p) * h) ** (1 / p)
            c = psi(adj(psi(g, p)), p / (p - 1))
        best = max(best, val)
    return best

def dirs(m_ax, m_un, thmin, axis=True):
    z = 1 - 2 * (np.arange(m_un) + .5) / m_un; ps = np.pi * (3 - np.sqrt(5)) * np.arange(m_un); s = np.sqrt(1 - z * z)
    U = np.c_[z, s * np.cos(ps), s * np.sin(ps)]; wU = np.full(m_un, 4 * np.pi / m_un)
    if not axis: return U, wU
    keep = U[:, 0] > -np.cos(0.5); U, wU = U[keep], wU[keep]
    a, b = np.log(thmin), np.log(0.5); th = np.exp(a + (np.arange(m_ax) + .5) / m_ax * (b - a)); ps = np.pi * (3 - np.sqrt(5)) * np.arange(m_ax)
    A = np.c_[-np.cos(th), np.sin(th) * np.cos(ps), np.sin(th) * np.sin(ps)]
    return np.r_[U, A], np.r_[wU, 2 * np.pi * np.sin(th) * th * (b - a) / m_ax]

t0 = time.time()
for p in (1.3, 1.45, 2.0):
    out = []
    for N in (16, 64, 256):
        n = np.arange(N).astype(float); W = np.cumsum(rng.normal(size=(N, 2)), axis=0)
        om, w = dirs(450, 350, 0.2 / np.sqrt(N)); out.append(sup_ratio(np.c_[n, W], n, om, w, p))
    print(f"p={p}: random walk N=16,64,256:", np.round(out, 3), flush=True)
    out = []
    for Rr in (4, 12, 36):
        a = np.arange(int(2 * np.pi * Rr)) / Rr; s = np.arange(-Rr, Rr + 1).astype(float)
        Y = np.r_[np.c_[Rr * np.cos(a), Rr * np.sin(a), 0 * a], np.c_[0 * s, 0 * s, s]]; R = np.r_[0 * a, np.sqrt(Rr ** 2 + s ** 2)]
        om, w = dirs(0, 700, 0, axis=False); out.append(sup_ratio(Y, R, om, w, p))
    print(f"p={p}: circle + hyperbola R=4,12,36:", np.round(out, 3), f"  [{time.time()-t0:.0f} s]", flush=True)
