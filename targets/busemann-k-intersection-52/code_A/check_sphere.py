# Curated by Paata Ivanisvili
# Independent test of the final inequality ||T F||_q <= ||F||_p on S^{n-1}, p = n/(n-k), q = n/k, 0 < k < n/2,
# T = (Fourier transform of the extension of degree -n+k)/(its value for F = 1), norms with respect to the normalized measure.
# T multiplies harmonics of degree l by (-i)^l G((k+l)/2) G((n-k)/2) / (G((n-k+l)/2) G(k/2)), G = Gamma.
# Zonal functions F(x) = F(x_n) (real, complex, not even): random ones, and then the monotone iteration F -> |TF|^{q-2} TF.
# No formula of the proof is used.
import numpy as np
from scipy.special import roots_gegenbauer, loggamma

rng = np.random.default_rng(1)
N, L = 700, 90                                            # quadrature nodes, largest degree


def setup(n):
    lam = (n-2)/2
    t, w = roots_gegenbauer(N, lam)
    w = w/w.sum()
    P = [np.ones(N), 2*lam*t]                             # Gegenbauer polynomials by the three-term recurrence
    for l in range(2, L+1):
        P.append((2*(l+lam-1)*t*P[-1]-(l+2*lam-2)*P[-2])/l)
    P = np.array(P)
    return t, w, P/np.sqrt((P*P*w).sum(1))[:, None]


def mult(n, k):
    l = np.arange(L+1)
    return (-1j)**l*np.exp(loggamma((k+l)/2)+loggamma((n-k)/2)-loggamma((n-k+l)/2)-loggamma(k/2))


for n, k in [(5, 2), (7, 2), (7, 3), (8, 3), (9, 2), (9, 4), (12, 5), (13, 2), (3, 1.2), (3, 0.7), (4, 1.7), (5, 2.4)]:
    t, w, P = setup(n)
    m = mult(n, k)
    p, q = n/(n-k), n/k

    def T(F): return (P*((P*w)@F*m)[:, None]).sum(0)
    def proj(F): return (P*((P*w)@F)[:, None]).sum(0)
    def nm(F, s): return (abs(F)**s*w).sum()**(1/s)
    def Q(F): return nm(T(F), q)/nm(F, p)

    best, mono, ends = 0, True, []
    for trial in range(60):
        kind = trial % 4
        c = rng.normal(size=L+1)*np.exp(-rng.uniform(0.05, 1.5)*np.arange(L+1))
        if kind == 1:
            c = c*(np.arange(L+1) % 2 == 0)
        if kind == 2:
            c = c*np.exp(1j*rng.uniform(0, 6.3, L+1))
        F = (P*c[:, None]).sum(0)
        if kind == 3:                                     # positive even functions with thin spikes: rho_K^{n-k}
            F = proj(1+rng.uniform(0, 30)*np.exp(-rng.uniform(1, 60)*(1-abs(t)))+rng.uniform(0, 5)*np.exp(-rng.uniform(1, 40)*t*t))
        old = Q(F)
        best = max(best, old)
        for it in range(40):
            G = T(F)
            F = proj(abs(G)**(q-2)*G)
            F = F/nm(F, p)
            new = Q(F)
            mono = mono and new > old-1e-6
            old = new
        best = max(best, old)
        ends.append(old)
    ell = proj((1+1.5*t*t)**(-(n-k)/2))                   # an ellipsoid: the quotient must be 1
    print(f"n={n} k={k}: largest quotient {best:.9f}, limits of the iteration in [{min(ends):.6f}, {max(ends):.6f}], monotone {mono}, ellipsoid {Q(ell):.9f}")
