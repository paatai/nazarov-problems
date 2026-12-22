"""Curated by Paata Ivanisvili

Check of the auditor's strengthened Theorem 1+ (audit_hostile_A.md, Section 4): arbitrary real lambda_1 <= ... <= lambda_N (no separation), Re a_j >= 0, any L > 0:
    int_{-L/2}^{L/2} |sum a_j e(lambda_j t)| dt >= c_0 L sum_j Re(a_j)/j .
By scaling L = 1.  n_j = floor(lambda_j), m_1 < ... < m_R the distinct values, F = MPS dual function of {m_r} on R/Z, phi(t) = 2(1-2|t|)_+, phi^(y) = sinc(y/2)^2.
Checked on random, clustered, repeated and separated frequencies:
 (a) |E(n)| (rho(n)+1) <= 4 kappa eps, rho(n) = #{r : m_r < n};       (b) sum_n phi^(y-n)/(rho(n)+1) <= (4+8/pi^2)/r for y in [m_r, m_r+1);
 (c) sum_n phi^(y-n) = 2;                                              (d) the ratio int_I |f| / sum_j Re(a_j)/j and its values under minimisation in a.
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(3); kap = 2+2**.5

def dual(m, eps, M=2**15):
    R = len(m); r = np.arange(1, R+1); t = (np.arange(M)+.5)/M-.5; bl = [np.arange(2**q-1, min(2**(q+1)-1, R)) for q in range(int(np.log2(R))+1)]
    f = [np.exp(-2j*np.pi*np.outer(t, m[b]))@(1/r[b]) for b in bl]; tail = np.zeros(M, complex); F = np.zeros(M, complex)
    for q in range(len(f)-1, -1, -1):
        F += f[q]*np.exp(-eps*tail); c = np.fft.fft(np.abs(f[q])); c[1:M//2] *= 2; c[M//2:] = 0; tail = tail+np.fft.ifft(c)
    return t, F

phih = lambda y: np.sinc(np.asarray(y)/2)**2

def freqs(kind, N):
    if kind == "uniform random, density 5": return np.sort(rng.uniform(0, N/5, N))
    if kind == "uniform random, density 1/3": return np.sort(rng.uniform(0, 3*N, N))
    if kind == "clusters": return np.sort(np.repeat(np.cumsum(rng.uniform(1, 9, N//8)), 8)+rng.uniform(0, .3, N))
    if kind == "repeated": return np.sort(np.repeat(np.arange(N//4), 4))*1.0
    if kind == "1-separated": return np.cumsum(rng.uniform(1, 2, N))
    if kind == "geometric": return 1.15**np.arange(N)
    return np.sort(np.concatenate([np.arange(N//2)*1.0, 40*np.arange(N-N//2)+.5]))

if __name__ == "__main__":
    N = 96; eps = .1; j = np.arange(1, N+1); worst = np.inf
    for kind in ("uniform random, density 5", "uniform random, density 1/3", "clusters", "repeated", "1-separated", "geometric", "two scales"):
        lam = freqs(kind, N); lam = lam-lam[0]+rng.uniform(0, 1); n = np.floor(lam).astype(int); m, r_of = np.unique(n, return_inverse=True); r_of = r_of+1; R = len(m)
        assert np.all(r_of <= j)
        top = min(m[-1]+50, m[0]+6000); q = np.arange(m[0]-50, top); M = 2**15 if m[-1]-m[0] < 4000 else 2**21
        rho = np.searchsorted(m, q); t, F = dual(m, eps, M); c = np.fft.ifft(F*np.exp(1j*np.pi*0))
        P = np.array([np.mean(np.exp(2j*np.pi*x*t)*F) for x in q]) if M == 2**15 else None
        ea = "-"
        if P is not None:
            main = np.zeros(len(q)); main[m-q[0]] = 1/np.arange(1, R+1); ea = f"{np.max(np.abs(P-main)*(rho+1)):.3f} <= {4*kap*eps:.2f}"
        nn = np.arange(m[0]-4000, m[-1]+4000) if m[-1]-m[0] < 20000 else None; eb = ec = "-"
        if nn is not None:
            rn = np.searchsorted(m, nn)+1; K = phih(lam[:, None]-nn[None, :]); eb = f"{np.max((K/rn).sum(1)*r_of):.3f} <= {4+8/np.pi**2:.3f}"; ec = f"{np.abs(K.sum(1)-2).max():.0e}"
        span = lam[-1]-lam[0]; MM = int(max(2000, 12*span)); tt = (np.arange(MM)+.5)/MM-.5; out = []
        if MM*N < 4e7:
            E = np.exp(2j*np.pi*np.outer(tt, lam-lam.mean()))
            for a in (np.ones(N), j**-.5, 1.0*(rng.random(N) < .3), rng.exponential(size=N)*np.exp(1j*rng.uniform(-np.pi/2, np.pi/2, N))): out.append(np.abs(E@a).mean()/max(1e-300, np.sum(a.real/j)))
            def obj(x):
                f = E@x; ab = np.abs(f)+1e-300; I = ab.mean(); S = np.sum(x/j); g = ((np.conj(f)/ab)@E).real/MM; return np.log(I/S), g/I-1/(j*S)
            o = minimize(obj, np.ones(N)+.01*rng.random(N), jac=True, method="L-BFGS-B", bounds=[(0, None)]*N, options={"maxiter": 400}); out.append(np.exp(o.fun)); worst = min(worst, min(out))
        print(f"{kind:28s} R={R:3d}: (a) {ea}; (b) {eb}; (c) {ec}; (d) ratios {' '.join(f'{x:.3f}' for x in out)}", flush=True)
    print(f"smallest ratio seen {worst:.3f}; constant of the proof (eps = 0.003) {0.003/(2*np.pi**2):.1e}")
