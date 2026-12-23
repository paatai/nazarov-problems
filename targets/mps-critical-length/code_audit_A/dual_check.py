"""Curated by Paata Ivanisvili

Independent check of the proof of Theorem 1 of constructor_A.md (own code).  For several 1-separated sets, lengths L (integer or not) and eps:
 (1) sup|F| <= 1/(1-exp(-eps)) ;  (2) G_m has no negative frequencies s/L on the circle R/LZ and |G_m| = exp(-eps S_m) ;
 (3) identity (3.7): the pairing of the NON-periodic function e(lambda_k t) f_m phi with G_m - 1, computed (a) by quadrature on I_L and
     (b) as the sum over s >= 0 of g'_{m,s} sum_j phi^(lambda_k - lambda_j + s/L)/j ;
 (4) k M_k >= 1 and |E_k| <= D_L eps/k with the explicit constant D_L of (3.8) ;  (5) the final inequality for random phases in an arc.
The boundary function of the analytic completion is computed by FFT on the circle of length L.
"""
import numpy as np

def bump(s):
    o = np.zeros_like(s); i = np.abs(s) < 1; o[i] = np.exp(-1/(1-s[i]**2)); return o

def setup(L, M):
    t = (np.arange(M)+.5)*L/M-L/2; dt = L/M
    psi = bump(4*t/L); psi /= psi.sum()*dt                                            # support [-L/4,L/4]
    phi = np.convolve(psi, psi)*dt                                                    # psi*psi at the points t_a+t_b = -L+(a+b+1)dt ; support [-L/2,L/2]
    x = -L+(np.arange(2*M-1)+1)*dt; phi = np.interp(t, x, phi)
    n = 4096; u = ((np.arange(n)+.5)/n-.5)*L/2; w = bump(4*u/L); w /= w.sum()                      # own grid on [-L/4,L/4]: exact up to rounding for |y| < n/L
    psih = lambda y: np.cos(2*np.pi*np.outer(np.atleast_1d(y), u))@w
    yy = np.linspace(1e-3, 60/L, 3001); K = np.max(yy**.75*np.abs(psih(yy)))    # sup |y|^{3/4}|psi_L^(y)| = K L^{-3/4}
    return t, dt, phi, psih, phi.max(), K**2

def run(name, lam, L, eps, M=2**14, rng=np.random.default_rng(0)):
    lam = np.asarray(lam, float); lam = lam-lam[0]; N = len(lam); j = np.arange(1, N+1); assert np.diff(lam).min() >= 1-1e-12
    t, dt, phi, psih, A, B = setup(L, M); kap = 2+2**.5
    D = 8*A*(L+1)*kap+kap**2*L**-.5*(L+1)**.5*(8+2*L)**.5*B
    mm = int(np.log2(N)); bl = [np.arange(2**m-1, min(2**(m+1)-1, N)) for m in range(mm+1)]
    f = [np.exp(-2j*np.pi*np.outer(t, lam[b]))@(1/j[b]) for b in bl]
    shift = np.exp(-2j*np.pi*np.fft.fftfreq(M)*0)                                      # frequencies in units 1/L ; phase from the grid offset is irrelevant for the completion
    h = []
    for g in f:
        c = np.fft.fft(np.abs(g)); c[1:M//2] *= 2; c[M//2:] = 0; h.append(np.fft.ifft(c*shift))
    F = np.zeros(M, complex); tail = np.zeros(M, complex); G = [None]*len(f); neg = 0; mod = 0
    for m in range(len(f)-1, -1, -1):
        G[m] = np.exp(-eps*tail); c = np.fft.fft(G[m])/M; neg = max(neg, np.abs(c[M//2:]).max()); S = sum((np.abs(f[l]) for l in range(m+1, len(f))), np.zeros(M))
        mod = max(mod, np.abs(np.abs(G[m])-np.exp(-eps*S)).max()); F += f[m]*G[m]; tail = tail+h[m]
    P = np.array([np.sum(np.exp(2j*np.pi*l*t)*F*phi)*dt for l in lam]); Mk = np.array([np.sum(psih(l-lam)**2/j) for l in lam])
    # (3.7) for one k and one low block
    k = N; m = max(0, int(np.log2(k))-2); g = G[m]-1; direct = np.sum(np.exp(2j*np.pi*lam[k-1]*t)*f[m]*g*phi)*dt
    s = np.arange(0, 400); gs = np.array([np.sum(g*np.exp(-2j*np.pi*q*t/L))*dt/L for q in s])
    series = np.sum(gs*np.array([np.sum(psih(lam[k-1]-lam[bl[m]]+q/L)**2/j[bl[m]]) for q in s]))
    worst = np.inf
    for al in (0, .5, 1.2, 1.5):
        for _ in range(4):
            a = rng.exponential(size=N)*j**rng.uniform(-1, .5)*np.exp(1j*rng.uniform(-al, al, N)); a *= (rng.random(N) < .7) | (j == 1)
            worst = min(worst, (np.sum(np.abs(np.exp(2j*np.pi*np.outer(t, lam))@a))*dt)/np.sum(np.abs(a)/j)/np.cos(al))
    print(f"{name:22s} N={N} L={L} eps={eps}: sup|F| {np.abs(F).max():.2f} <= {1/(1-np.exp(-eps)):.2f}; neg.freq {neg:.0e}; ||G|-e^-S| {mod:.0e}; "
          f"(3.7) |a-b| {abs(direct-series):.0e} (size {abs(direct):.0e}); min k M_k {np.min(j*Mk):.3f}; max k|E_k| {np.max(j*np.abs(P-Mk)):.3f} <= D eps {D*eps:.0f}; min k Re P_k {np.min(j*P.real):.2f}; ratio/cos(alpha) >= {worst:.3f}", flush=True)

if __name__ == "__main__":
    rng = np.random.default_rng(1); N = 64
    dy = [0.0]
    while len(dy) < N: dy.append(dy[-1]+(1.5 if (len(dy) & (len(dy)-1)) == 0 else 1.0))
    sets = {"integers": np.arange(N), "dilation 1.9": 1.9*np.arange(N), "dyadic jumps 1/2": dy, "random gaps [1,2]": np.cumsum(rng.uniform(1, 2, N)),
            "clusters, wide gaps": np.cumsum(np.where(rng.random(N) < .15, rng.uniform(1, 40, N), 1.0)), "gaps growing": np.cumsum(1+np.arange(N)**.7)}
    for L, eps in ((1.0, .1), (0.37, .05), (0.1, .02), (2**.5, .1)):
        for nm, lam in sets.items(): run(nm, lam, L, eps)
