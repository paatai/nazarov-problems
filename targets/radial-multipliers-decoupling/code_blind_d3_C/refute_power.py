"""Adversarial coefficients for the discrete inequality in R^3 (nonlinear power iteration on a Monte Carlo grid).
max over c of  ||sum c_P F_P||_p^p / sum_P |c_P|^p ||F_P||_p^p ; the maximizer found on sample set A is re-evaluated on
an independent sample set B (reported as 'fresh').  Usage: python3 refute_power.py CONFIG p seed J iters [extra] [s] [Lfac]
"""
import sys, numpy as np
import refute_mc as R

def samples(Y, R0, p, J, rng):
    N = len(R0); dens, cdf = R.make_density(p)
    w = R0**2 / np.sum(R0**2)
    idx = rng.choice(N, size=J, p=w)
    uu = np.interp(rng.random(J), np.concatenate([[0.0], cdf]), np.concatenate([[R.ugrid[0]], R.ugrid + 0.01]))
    om = rng.normal(size=(J, 3)); om /= np.linalg.norm(om, axis=1, keepdims=True)
    X = Y[idx] + np.maximum(R0[idx] + uu, 1e-3)[:, None]*om
    F = np.empty((J, N)); q = np.zeros(J)
    for k in range(0, N, 500):
        D = np.linalg.norm(X[:, None, :] - Y[None, k:k+500, :], axis=2)
        U = D - R0[None, k:k+500]
        F[:, k:k+500] = R.Phi_f(U) * R0[None, k:k+500]/np.maximum(D, 1e-3)
        cell = np.clip(((U + R.UMAX)/0.01).astype(int), 0, len(dens)-1)
        q += ((dens[cell]*(np.abs(U) <= R.UMAX)) / (4*np.pi*np.maximum(D, 1e-3)**2)) @ w[k:k+500]
    W = np.where(q > 0, 1/np.where(q > 0, q, 1), 0.0)/J
    return F, W

def main():
    name = sys.argv[1]; p = float(sys.argv[2]); seed = int(sys.argv[3]); J = int(sys.argv[4]); it = int(sys.argv[5])
    extra = sys.argv[6] if len(sys.argv) > 6 and sys.argv[6] != 'none' else None
    s = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
    Lfac = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
    normPhi = np.sum(np.abs(R.Phi)**p)*0.01
    pp = p/(p-1)
    for N in [16, 64, 256]:
        rng = np.random.default_rng(seed)
        L = max(10.0, Lfac*N*s)
        Y, r = R.config(name, rng, L, N, s, extra); Y = np.asarray(Y, float); r = np.asarray(r, float)
        wP = 4*np.pi*normPhi*r**2
        FA, WA = samples(Y, r, p, J, rng)
        best = 0.0
        for trial in range(2):
            c = np.ones(len(r)) if trial == 0 else rng.normal(size=len(r))
            for k in range(it):
                G = FA @ c
                num = np.sum(WA*np.abs(G)**p); den = np.sum(wP*np.abs(c)**p); rat = num/den
                g = np.abs(G)**(p-2+1e-300)*G if p < 2 else np.abs(G)**(p-2)*G
                g = np.where(np.abs(G) > 0, np.abs(G)**(p-1)*np.sign(G), 0.0)
                h = FA.T @ (WA*g)                     # adjoint
                b = h/wP                               # maximize <h,c> subject to sum w|c|^p <= 1
                c = np.abs(b)**(pp-1)*np.sign(b)
                c /= (np.sum(wP*np.abs(c)**p))**(1/p)
            G = FA @ c; rat = np.sum(WA*np.abs(G)**p)/np.sum(wP*np.abs(c)**p)
            if rat > best: best, cbest = rat, c
        FB, WB = samples(Y, r, p, J, rng)
        fresh = np.sum(WB*np.abs(FB @ cbest)**p)/np.sum(wP*np.abs(cbest)**p)
        print(f"{name:10s} extra={extra} s={s} p={p:.3f} N={N:4d} #P={len(r):5d} L={L:7.1f} max ratio (fit)={best:7.3f} (fresh)={fresh:7.3f}", flush=True)

if __name__ == '__main__':
    main()
