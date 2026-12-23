# b_eta/nu_eta(0) and nu_eta(T)/nu_eta(0) with the true length of the oval (no quadratic approximation).
# Proposal: quadratic model with eta' = f*eta (Gibbs sampler of model_b.py); weights (1-|z_2|^2) chi_eta(L)/h_{eta'}(Q).
import numpy as np, sys
from scipy.special import j0, j1
from model_b import gibbs, weights, j
def bess(r, m):
    J = np.empty((m+1,)+r.shape); J[0] = j0(r); J[1] = j1(r)
    for k in range(1, m): J[k+1] = 2*k/r*J[k]-J[k-1]
    return J
def oval_length(z, m, N=48):
    """z: complex (m+1, M), z_0=1, z_1=0.  Returns length of the nodal oval around 0 (first zero on each ray), nan if not star-shaped/closed."""
    M = z.shape[1]; th = 2*np.pi*np.arange(N)/N; E = np.exp(1j*np.outer(np.arange(m+1), th))
    C = 2*np.real(z[:, :, None]*E[:, None, :]); C[0] = 1.0                     # (m+1,M,N)
    rr = np.linspace(.6, 4.6, 41); Jt = bess(rr, m)
    U = np.einsum('kmn,kr->mnr', C, Jt, optimize=True); neg = U < 0
    ok = neg.any(2).all(1); i = np.maximum(neg.argmax(2), 1)
    u1 = np.take_along_axis(U, i[:, :, None], 2)[:, :, 0]; u0 = np.take_along_axis(U, i[:, :, None]-1, 2)[:, :, 0]
    lo, hi = rr[i-1], rr[i]; r = lo+(hi-lo)*np.clip(u0/(u0-u1+1e-300), 0, 1)
    for _ in range(4):                                                          # Newton, kept inside the bracket
        J = bess(r, m); f = (C*J).sum(0)
        dJ = np.empty_like(J); dJ[0] = -J[1]; dJ[1:] = J[:-1]-np.arange(1, m+1)[:, None, None]/r*J[1:]
        r = np.clip(r-f/np.where(np.abs(d := (C*dJ).sum(0)) < 1e-9, 1e-9, d), lo, hi)
    dr = np.real(np.fft.ifft(1j*np.fft.fftfreq(N, 1/N)*np.fft.fft(r, axis=1), axis=1))
    L = np.sqrt(r*r+dr*dr).mean(1)*2*np.pi
    ok &= (np.abs(np.diff(np.c_[r, r[:, :1]], axis=1)) < .6).all(1)
    return np.where(ok, L, np.nan)
def chi(L, eta): return np.clip((2*np.pi*j+eta-L)/(eta/2), 0, 1)
def estimate(eta, m, f, chains, keep, seed, Ts):
    w = weights(m); rng = np.random.default_rng(seed+1)
    W = []; B = []; RT = []; D = []
    for s, p in gibbs(f*eta, m, chains, 60+6*keep, 60, seed)[::6]:
        z = np.sqrt(p/s)*np.exp(2j*np.pi*rng.random(p.shape)); z[0] = 1; z[1] = 0
        Q = (w[:, None]*p).sum(0)/s; h = np.clip((f*eta-Q)/(f*eta/2), 0, 1)
        L = oval_length(z, m); g = np.where(np.isnan(L), 0, (1-np.abs(z[2])**2)*chi(np.nan_to_num(L, nan=99.), eta))/np.maximum(h, 1e-12)
        a0 = np.sqrt(s); q = np.zeros(chains); R = np.zeros((len(Ts), chains)); nph = 0
        for ph in (np.arange(8)+.5)*np.pi/8:
            c = np.cos(ph+np.arange(m+1)*np.pi/2); V = c[0]**2+2*(c[1:]**2).sum()
            for om in 2*np.pi*(np.arange(8)+rng.random())/8:
                X = c[0]*a0+2*a0*np.real((c[1:, None]*z[1:]*np.exp(1j*np.arange(1, m+1)*om)[:, None])).sum(0)
                q += X**4-6*X**2*V+3*V*V; nph += 1
                for i, T in enumerate(Ts): R[i] += np.cosh(T*X)*np.exp(-T*T*V/2)
        ok = np.isfinite(L) & (g > 0)
        W.append(g.mean()); B.append((g*q/nph).mean()); RT.append((g*R/nph).mean(1)); D.append((np.abs(L-2*np.pi*j-Q)/np.maximum(Q, 1e-300))[ok].mean() if ok.any() else 0)
    W, B, RT = map(np.array, (W, B, RT)); G = 10; n = len(W)//G*G
    bl = B[:n].reshape(G, -1).sum(1)/W[:n].reshape(G, -1).sum(1)/9
    rt = RT[:n].reshape(G, -1, len(Ts)).sum(1)/W[:n].reshape(G, -1).sum(1)[:, None]
    return B.sum()/W.sum()/9, bl.std()/np.sqrt(G), RT.sum(0)/W.sum(), rt.std(0)/np.sqrt(G), np.mean(D)
if __name__ == '__main__':
    Ts = (.5, 1., 1.5)
    for eta, f, m in ((2., 2.5, 8), (1., 2., 8), (.5, 1.6, 8), (.1, 1.4, 8), (.01, 1.2, 9), (1e-4, 1.1, 11)):
        b, e, R, eR, D = estimate(eta, m, f, 1500, 60, 7, Ts)
        print('eta=%-7.1e b/nu(0)=%8.3f +- %.3f   nu(T)/nu(0): %s   mean |L-2pi j-Q|/Q=%.3f' % (eta, b, e, '  '.join('T=%.1f: %.3f(%.3f)' % x for x in zip(Ts, R, eR)), D), flush=True)
