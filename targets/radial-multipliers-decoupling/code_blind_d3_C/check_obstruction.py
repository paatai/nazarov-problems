"""Proposition 4.1 of blind_reconstruction_d3_C.md: exact scalar products of the smoothed spheres
F_P (d = 3), for a sparse transverse random walk P_k = (k s th0 + w_k, L + k s) along a light ray, |w_{k+1}-w_k| = sigma sqrt(s).
Re<F_j,F_k> = (2 pi r_j r_k/|Dy|) [J(h) + J(2V+h)], V = |k-j| s, h = |Dy| - V, J(v) = int |chi|^2 sin(2 pi rho v)/(2 pi rho).
"""
import numpy as np
rho = np.linspace(0.5, 2.0, 4001)[1:-1]
chi = np.exp(-1.0/((rho-0.5)*(2.0-rho))); chi /= chi.max()
dr = rho[1]-rho[0]; c2 = np.sum(chi**2)*dr
vg = np.linspace(0, 60, 60001)
Jg = np.array([np.sum(chi**2*np.sin(2*np.pi*rho*v)/(2*np.pi*rho))*dr for v in vg[:6001]])
Jf = lambda v: np.interp(np.abs(v), vg[:6001], Jg, right=0.0)*np.sign(v)

rng = np.random.default_rng(7)
print("int|chi|^2 =", c2, " J(0.05..0.5) =", np.round(Jf(np.array([0.05,0.1,0.2,0.3,0.5])), 4))
for sigma in [0.3, 0.5]:
    s = 50.0
    print(f"sigma={sigma}, s={s}: mean of J(h) over realizations, lag m")
    row = []
    for e in range(0, 21, 2):
        m = 2**e; reps = 4000 if m <= 2**12 else 400
        if m <= 4096:
            ph = rng.uniform(0, 2*np.pi, size=(reps, m))
            S = np.stack([np.cos(ph).sum(1), np.sin(ph).sum(1)], 1)
        else:
            S = rng.normal(size=(reps, 2))*np.sqrt(m/2)     # CLT for long lags
        d2 = sigma**2*s*np.sum(S**2, 1); V = m*s
        h = np.sqrt(V**2+d2) - V
        row.append((m, float(np.mean(Jf(h)))))
    print("  ", [(m, round(a, 4)) for m, a in row])
# direct O(N^2) computation of ||sum F||^2 / sum ||F||^2
def ratio(N, s, sigma, walk=True, L=None):
    L = L or 4*N*s
    ph = rng.uniform(0, 2*np.pi, size=N); st = sigma*np.sqrt(s)*np.stack([np.cos(ph), np.sin(ph)], 1)
    w = np.cumsum(st, 0) if walk else np.zeros((N, 2))
    k = np.arange(1, N+1); r = L + k*s
    tot = 0.0
    for a in range(N):
        b = np.arange(a+1, N)
        if len(b) == 0: continue
        V = (k[b]-k[a])*s; d2 = np.sum((w[b]-w[a])**2, 1); Dy = np.sqrt(V**2+d2); h = Dy-V
        tot += np.sum(2*r[a]*r[b]*(Jf(h)+Jf(2*V+h))/Dy)*2*np.pi
    diag = 4*np.pi*np.sum(r**2)*c2
    return 1 + tot/diag
for N in [100, 1000, 4000]:
    print(f"N={N}: walk (s=4, sigma=0.5): {np.mean([ratio(N,4.0,0.5) for _ in range(3 if N>2000 else 6)]):.4f}"
          f"   exact ray: {ratio(N,4.0,0.5,walk=False):.4f}"
          f"   walk (s=20): {np.mean([ratio(N,20.0,0.5) for _ in range(3 if N>2000 else 6)]):.4f}")
# geometry of (b): |L_{D,theta}(P_k-P_j)| >= V/(4 D^2)
D = 30.0; s = 8*D**2; N = 2000
ph = rng.uniform(0, 2*np.pi, size=N); w = np.cumsum(0.5*np.sqrt(s)*np.stack([np.cos(ph), np.sin(ph)], 1), 0)
k = np.arange(1, N+1); P = np.stack([k*s, w[:,0], w[:,1], 100*N*s + k*s], 1)
worst = np.inf
for _ in range(300):
    th = rng.normal(size=3); th /= np.linalg.norm(th)
    if rng.random() < 0.5: th = np.array([-1.0, 0, 0]) + 0.3*rng.normal(size=3)/D; th /= np.linalg.norm(th)
    i = rng.integers(0, N, 2000); j = rng.integers(0, N, 2000); ok = i != j
    d = P[i[ok]]-P[j[ok]]; V = np.abs(k[i[ok]]-k[j[ok]])*s
    ip = d[:, :3]@th
    b = d[:, 3]+ip; a = ip/D**2; z = (d[:, :3]-ip[:, None]*th)/D
    worst = min(worst, np.min(np.sqrt(b**2+a**2+np.sum(z**2,1))*D**2/V))
print("min |L_{D,theta}(P_k-P_j)| D^2/V =", round(float(worst), 4), "(claimed >= 1/4)")
