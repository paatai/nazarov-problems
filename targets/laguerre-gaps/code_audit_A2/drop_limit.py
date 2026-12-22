# Curated by Paata Ivanisvili
"""The distance of C_k from the constants (J={0}): dist_t^2 = sum_{j<k}|delta_t^(j)|^2.
Limit k->infinity for the densities a(1+Re(zeta^k psi)):  W(t) = int e^{2t(1-a)}dm + t^2 |P_-(delta_{ta} a psi)|^2   (Step 1 of Section 3 of the audit).
a = G on the arc F, a = a0 on I = T \\ F, psi = X_0/(...) on I with X_0 from the spectral subspace of T = chi_I P_- chi_I for small eigenvalues.
Printed: log(dist_s/dist_{s+l}) in the limit s->infinity and for finite s, against the trivial bound (G-1)l."""
import numpy as np
N = 1024; th = 2*np.pi*(np.arange(N)+.5)/N; fr = np.fft.fftfreq(N, 1/N)
phase = np.exp(-1j*fr*th[0])
def Pm(x): c = np.fft.fft(x); c[fr >= 0] = 0; return np.fft.ifft(c)
def H_of(a): c = np.fft.fft(a); c[fr > 0] *= 2; c[fr <= 0] = 0; return np.fft.ifft(c)          # 2 sum_{q>=1} a^(q) z^q, Re H = a-1
def run(G, f, l, eta):
    F = np.abs(th-np.pi) < np.pi*f; I = ~F; f = F.mean(); a0 = (1-f*G)/(1-f); a = np.where(F, G, a0); H = H_of(a)
    idx = np.where(I)[0]; P = np.array([Pm(np.eye(N)[:, i]) for i in idx]).T; T = P[idx]; w, V = np.linalg.eigh((T+T.conj().T)/2)
    best = None
    for j in np.where((w > 1e-9) & (w < .5))[0]:
        X = np.zeros(N, complex); X[idx] = V[:, j]; X /= np.abs(X).max(); p = Pm(X); kap2 = np.mean(np.abs(p)**2); q = Pm(np.exp(-l*H)*p); d = .5*np.log(kap2/np.mean(np.abs(q)**2))
        if best is None or d > best[0]: best = (d, w[j], kap2, np.mean(np.abs(p[I])**2)/kap2, X, p)
    d, wj, kap2, fracI, X, p = best; out = []
    for s in (1e1, 1e2, 1e3, 1e4, 1e6):
        W = lambda tau: (1-f)*np.exp(2*tau*(1-a0))+(s+tau)**2*a0**2*np.mean(np.abs(Pm(np.exp(-tau*H)*p))**2)          # divided by e^{2s(1-a0)}
        out.append(.5*np.log(W(0)/W(l)))
    return a0, d, wj, fracI, out
for G, f in ((1.8, .4), (3.5, .15), (7., .08)):
    for l in (.5, 1, 2):
        a0, d, wj, fr_I, out = run(G, f, l, None)
        print("Gamma'=%.1f |F|=%.2f a0=%.2f l=%.1f: trivial bound (G'-1)l=%.2f; drop for s->inf %.2f (eigenvalue %.1e, part of |p|^2 on I %.1e); s=10,1e2,1e3,1e4,1e6: %s" % (G, f, a0, l, (G-1)*l, d, wj, fr_I, " ".join("%.2f" % x for x in out)), flush=True)
