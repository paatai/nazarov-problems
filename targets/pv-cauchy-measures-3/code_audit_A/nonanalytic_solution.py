# Curated by Paata Ivanisvili
"""Test of the construction in Section 5.3 of the audit (evidence only): omega_n = image of dt/pi, 0<t<pi, under
x_n = 2cos(S_1 S_2 ... S_n), S_j(t) = Phi_{c_j}(N_j t)/N_j, Phi_c(u) = pi r + arcsin(c sin(u - pi r)) for |u - pi r| < pi/2.
(1) the principal value of the Cauchy transform of omega_n is 0 on its arcs; (2) C omega_n = P_n'/(2 N_n (P_n^2-4)^{1/2}) off the arcs;
(3) for the triple N_n t = 2 pi r + (0, 1/2, 1) the ratio (y3-y1)/(y2-y1) has imaginary part about -2 delta_n sin(kappa)(tan 1 - 2 tan(1/2)), at a scale 1/N_n."""
import numpy as np
def Phi(c, u, r): return np.pi * r + np.arcsin(c * np.sin(u - np.pi * r))
def xmap(t, cs, N):
    t = np.asarray(t, float); z = t.astype(complex)
    for c, n in reversed(list(zip(cs, N))): z = Phi(c, n * z, np.floor(n * t / np.pi + .5)) / n
    return 2 * np.cos(z)
def P(z, cs, ks):                                    # P_j = p_{c_j}(T_{k_j}(P_{j-1})), and derivative
    w, d = z, 1.0
    for c, k in zip(cs, ks):
        a = np.arccos(w / 2); d = d * k * np.sin(k * a) / np.sin(a); w = 2 * np.cos(k * a); d = d * 2 * w / c ** 2; w = 2 + (w * w - 4) / c ** 2
    return w, d
kap = np.pi / 4
for dl, ks in (((.06,), (1,)), ((.06, .03), (1, 4)), ((.06, .03), (1, 60)), ((.06, .03, .015), (1, 4, 6)), ((.06, .03, .015), (1, 4, 60)), ((.06, .03, .015, .01), (1, 3, 4, 6))):
    cs = [1 - d * np.exp(1j * kap) for d in dl]; N = []; cur = 1
    for k in ks: cur *= k; N.append(cur); cur *= 2
    m = 40; M = 2 * N[-1] * m; X = xmap((np.arange(M) + .5) * np.pi / M, cs, N)
    idx = np.array([i for i in range(1, M) if i % m in (8, 13, 20, 29)]); idx = idx[:: max(1, len(idx) // 80)]
    pv = max(abs(np.mean(1 / (x - X))) for x in xmap(idx * np.pi / M, cs, N))
    z = 0.37 + (0.9j if N[-1] < 200 else 0.05j); w, d = P(z, cs, ks); lhs = np.mean(1 / (z - X)); rhs = d / (2 * N[-1] * np.sqrt(w - 2) * np.sqrt(w + 2)); off = min(abs(lhs - rhs), abs(lhs + rhs))
    r = max(1, N[-1] // 5) if N[-1] > 4 else 0
    y = xmap((2 * np.pi * r + np.array([0., .5, 1.]) + (0.05 if r == 0 else 0)) / N[-1], cs, N); im = ((y[2] - y[0]) / (y[1] - y[0])).imag
    print(f"n={len(ks)} N_n={N[-1]:4d}: max|p.v.|={pv:.1e}; |C omega_n - formula|={off:.1e}; Im ratio={im:+.5f}, predicted {-2*dl[-1]*np.sin(kap)*(np.tan(1)-2*np.tan(.5)):+.5f}")
