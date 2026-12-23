"""Check of the energy step (Section 5 of the report) on the analytic curve z = w + 0.35/w + 0.12 i/w^2, |w| = 1
(capacity 1, equilibrium measure = d theta/2 pi) and on a circle.  All points lie on a grid of G nodes.
Checks: zero mean of the kernel, the increment identity E_{t+1}-E_t = -2 S_r U_t(x_t) + I(sigma), E_t >= 0,
the lower bound S_r^2 u_t(x_t) >= M_t - (small), and the relaxation from a deliberately bad start."""
import numpy as np, sys
G = 4096; th = 2 * np.pi * np.arange(G) / G; w = np.exp(1j * th)
def curve(name): return w if name == "circle" else w + 0.35 / w + 0.12j / w ** 2
def smooth_hat(r):
    x = ((th + np.pi) % (2 * np.pi)) - np.pi; k = np.where(abs(x) < r, np.exp(-1 / np.maximum(1e-12, 1 - np.minimum(abs(x) / r, 1 - 1e-12) ** 2)), 0)
    return np.fft.fft(k / k.sum())
def S(F, kh): return np.real(np.fft.ifft(np.fft.fft(F) * kh))
def column(z, j):
    d = abs(z - z[j]); d[j] = 1; K = np.log(d)
    dz = abs(z[(j + 1) % G] - z[j - 1]) / 2
    K[j] = np.log(dz) - np.log(2 * np.pi) ; return K        # value that makes the discrete mean of log|1-e^{i theta}| equal to 0
rng = np.random.default_rng(0)
for name in ("circle", "curve"):
    z = curve(name); print("==", name, " max |mean K(z,.)| over 50 nodes = %.2e" % max(abs(column(z, j).mean()) for j in range(0, G, G // 50)))
    for r in (0.2, 0.05):
        kh = smooth_hat(r)
        for tau, bad in ((1.0, 0), (0.3, 0), (1.0, 60)):
            u = np.zeros(G); cnt = np.zeros(G); n = 700; E = 0.0; used = []
            maxE = []; Mt = []; low = []; iderr = 0
            for t in range(n):
                M = u.max() if t else 0.0
                if t < bad: j = int(rng.integers(0, G // 6)); 
                elif t == 0: j = 0
                else:
                    adm = np.flatnonzero(u >= M - np.log(1 / tau)); j = int(adm[rng.integers(len(adm))]) if tau < 1 else int(np.argmax(u))
                if cnt[j] and t < bad: continue
                col = column(z, j)
                sig = np.zeros(G); sig[j] = 1; sig = S(sig, kh)
                # exact smoothed potentials through the full kernel: U_t = sum_j int K(.,zeta) d sigma_{x_j}
                idx = np.flatnonzero(sig > 1e-14)
                Ksig = sum(sig[i] * column(z, i) for i in idx) if t % 10 == 0 or t < 3 else None
                if t == 0: U = np.zeros(G); exactU = True
                if Ksig is None: Ksig = S(col, kh) if name == "circle" else sum(sig[i] * column(z, i) for i in idx[::1])
                Iself = -float(sig @ Ksig); SU = float(sig @ U)
                Enew = E - 2 * SU + Iself
                if t and t >= bad: low.append((S(S(u, kh), kh)[j]) - M)
                U = U + Ksig; cnt[j] += 1; u = u + col; u[j] = -40 if False else u[j]
                E = Enew; maxE.append(E); Mt.append(u.max())
                if t % 100 == 99: iderr = max(iderr, abs(E + float(S(cnt, kh) @ U)))
            maxE = np.array(maxE); Mt = np.array(Mt)
            s = " ".join("%d:%.1f/%.1f" % (t, maxE[t], Mt[t]) for t in (59, 80, 100, 150, 200, 400, len(Mt) - 1))
            print("r=%.2f tau=%.1f bad=%2d  min E=%.2e identity err=%.1e  min[S_r^2u_t(x_t)-M_t]=%.2f   t:E/M  %s" % (r, tau, bad, maxE.min(), iderr, min(low), s), flush=True)
