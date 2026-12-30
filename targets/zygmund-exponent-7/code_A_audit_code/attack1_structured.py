# Curated by Paata Ivanisvili
# N133, Theorem B: numerical attack.  For frequencies lam (n of them) on 5W=[-2.5,2.5], W=[-.5,.5]:
#   K(H)^2 = max ||p||^2_{L2(W)} / ||p||^2_{L2(5W minus H)},  |H| = rho*5,
# alternating maximisation: H = set where |p| is largest (top rho-quantile), then p = maximiser for this H.
# Structured start sets H (interval, Cantor dust, periodic holes at one or several scales) and structured spectra.
import numpy as np, sys
def basis(lam, N):
    t = -2.5+5*(np.arange(N)+.5)/N
    lam = np.asarray(lam, float)
    A = np.exp(2j*np.pi*np.outer(t, lam))/np.sqrt(N)
    Q, R = np.linalg.qr(A)      # orthonormal in L2(5W, normalised)
    return t, Q
def poly_basis(n, N):           # confluent case: polynomials of degree < n (Legendre)
    t = -2.5+5*(np.arange(N)+.5)/N
    A = np.polynomial.legendre.legvander(t/2.5, n-1).astype(complex)/np.sqrt(N)
    Q, _ = np.linalg.qr(A); return t, Q
def best_p(Q, t, out):
    q, r = np.linalg.qr(Q[out]); W = np.abs(t) <= .5
    u, s, vh = np.linalg.svd(r); s = np.maximum(s, 1e-15)
    B = Q[W] @ (vh.conj().T/s)     # p = Q c, c = V diag(1/s) y, |y|=1 -> ||p||_out = 1
    _, s2, vh2 = np.linalg.svd(B, full_matrices=False)
    c = (vh.conj().T/s) @ vh2[0].conj()
    return s2[0], np.abs(Q @ c)
def supratio(ap, t, H):
    W = np.abs(t) <= .5
    return ap[W].max()/ap[~H].max()
def ascend(Q, t, rho, H0, it=60):
    N = len(t); k = int(round(rho*N)); best = 0; bs = 0; H = H0.copy(); last = 0
    for i in range(it):
        K, ap = best_p(Q, t, ~H)
        bs = max(bs, supratio(ap, t, H)); best = max(best, K)
        idx = np.argpartition(-ap, k)[:k]; H = np.zeros(N, bool); H[idx] = True
        if K < last*(1+1e-6): break
        last = K
    return best, bs
def start_sets(t, rho, rng):
    N = len(t); out = {}
    out['interval'] = np.abs(t) <= 2.5*rho
    for per in (5, 17, 61):
        out[f'holes{per}'] = ((t*per/5+100) % 1) < rho
    H = np.zeros(N, bool)
    for per in (5, 25, 125, 625): H |= ((t*per/5+100+.3) % 1) < rho/4
    out['multi'] = H
    # Cantor dust of relative measure rho in 5 generations
    q = rho**(1/5); m = np.ones(N, bool); x = (t+2.5)/5
    for g in range(5): m &= (np.abs((x*3**g) % 1-.5) <= q/2)
    out['cantor'] = m
    r = rng.random(N//50+1); out['random'] = np.repeat(r, 50)[:N] < rho
    return out
def spectra(n):
    S = {}
    for s in (.05, .2, .5, 1., 2.): S[f'AP{s}'] = np.arange(n)*s
    m = int(round(n**.5)); S['2scale'] = (np.add.outer(np.arange(m)*.2, 40*np.arange(m))).ravel()
    m3 = int(round(n**(1/3))); S['3scale'] = np.add.outer(np.add.outer(np.arange(m3)*.2, 8*np.arange(m3)), 320*np.arange(m3)).ravel()
    k = n//3; S['union'] = np.r_[np.arange(k)*.2, 60+np.arange(k)*4, 1500+np.arange(n-2*k)*30]
    k = n//4; S['union4'] = np.r_[np.arange(k)*.1, 50+np.arange(k)*1.5, 400+np.arange(k)*12, 2000+np.arange(n-3*k)*60]
    S['geom'] = np.cumsum(1.35**np.arange(n)*.05) if n <= 30 else np.cumsum(1.2**np.arange(n)*.05)
    return S
if __name__ == '__main__':
    rng = np.random.default_rng(0); N = 24000
    for n in [int(a) for a in sys.argv[1].split(',')]:
        for rho in ([float(a) for a in sys.argv[2].split(',')] if len(sys.argv) > 2 else (.01, .03, .1)):
            res = []
            sp = spectra(n); sp['poly'] = None
            for name, lam in sp.items():
                if lam is not None and lam.max() > N/5/6: continue
                t, Q = poly_basis(n, N) if lam is None else basis(lam, N)
                b = (0, 0, '')
                for hn, H in start_sets(t, rho, rng).items():
                    if len(sys.argv) > 3 and hn not in sys.argv[3].split(','): continue
                    K, s = ascend(Q, t, rho, H)
                    if K > b[0]: b = (K, s, hn)
                nn = Q.shape[1]
                res.append((np.log(b[0]), np.log(max(b[1], 1e-9)), name, nn, b[2]))
            res.sort(reverse=True)
            print(f'n={n} rho={rho} n*rho={n*rho:.2f}: '+'; '.join(f'{r[2]}(n={r[3]},{r[4]}): logK2={r[0]:.2f}, logKsup={r[1]:.2f}' for r in res[:6]), flush=True)
