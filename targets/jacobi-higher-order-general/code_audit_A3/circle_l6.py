# Curated by Paata Ivanisvili
# Hostile audit of constructor_A3.md, circle part. Own code from the definition H(alpha) = int V log(1+|phi_{-inf}|^2) dtheta/2pi, (3.2) of A2.
# (a) one critical point of order 2m = 6: H(eps f(eps .)) / eps^7 against D*(sixth energy), complex chirped f.
# (b) critical points 0 and pi/2, both m = 3: slow waves of fixed small amplitude; the leading density must be (1/4) sum a(sigma)|n_sigma|^2.
# (c) sharpness example (zero of A of multiplicity 6 at sqrt 2, alpha_n = 2 c cos(pi n/4)): energy per site against 512 c^6, and for the
#     corrected wave of Theorem 10(a).
# (d) Section 7/8: w = 2.3, where the test of the author gives 29% more than 2 D H_6: cubic correction with its first derivative term.
import numpy as np
def phi2(al, z):                                                        # |phi_{-inf}|^2; alpha given on consecutive sites
    F, G = np.zeros(z.shape, z.dtype), np.ones(z.shape, z.dtype)
    for a in al[::-1]:
        r = 1 / np.sqrt(1 - abs(a) ** 2); F, G = (z * F + a * G) * r, (np.conj(a) * z * F + G) * r
    return np.abs(F) ** 2
def H(al, V, M):
    t = 2 * np.pi * np.arange(M) / M; return np.mean(V(t) * np.log1p(phi2(al, np.exp(1j * t))))
def spec(f, L=30.0, N=4096):
    x = -L / 2 + L / N * np.arange(N); k = 2 * np.pi * np.fft.fftfreq(N, L / N); Q = np.fft.fft(f(x))
    return L / N, [np.fft.ifft((1j * k) ** j * Q) for j in range(4)]
def H6(f):
    h, (q, q1, q2, q3) = spec(f); r = abs(q) ** 2; p = np.conj(q) * q1
    return h * np.sum(abs(q3) ** 2 + 12 * r * abs(q2) ** 2 - 5 * abs(q1) ** 4 + 6 * (np.conj(q * q2) * q1 ** 2).real + 2 * (np.conj(q) ** 2 * q2 ** 2).real
                      + 70 * r * p.real ** 2 + 30 * r * p.imag ** 2 + 5 * r ** 4)
f = lambda t: (0.8 + 0.6j * t - 0.2 * t ** 2) * np.exp(-0.6 * t ** 2 + 0.5j * t)
print("(a) W = (1-cos t)^3, D = 1/8")
for eps in (0.08, 0.04, 0.02):
    n = np.arange(-int(8 / eps), int(8 / eps) + 1); lam = np.linspace(-14, 14, 2801); th = eps * lam
    val = np.sum((1 - np.cos(th)) ** 3 * np.log1p(phi2(eps * f(eps * n), np.exp(1j * th)))) * eps * (lam[1] - lam[0]) / (2 * np.pi)
    print(f"   eps={eps}: H/(eps^7 D H_6) = {val / eps ** 7 / (H6(f) / 8):.6f}")
print("(b) critical points of W: 0, pi/2 (m = 3, 3); frequencies 0, -pi/2")
V = lambda t: (1 - np.cos(t)) ** 3 * (1 - np.cos(t - np.pi / 2)) ** 3
om = np.array([0.0, -np.pi / 2])
def L6(z):                                                              # (1/4) sum_sigma a(sigma) |n_sigma|^2, (5.1) of A2
    S = {}
    for a in range(2):
        for b in range(2):
            for c in range(2):
                s = (om[a] - om[b] + om[c]) % (2 * np.pi)
                if min(abs(np.exp(1j * s) - np.exp(1j * o)) for o in om) < 1e-9: continue
                S[round(s, 6)] = S.get(round(s, 6), 0) + 0.5 * (1 + 1 / np.tan((s - om[a]) / 2) / np.tan((s - om[c]) / 2)) * z[a] * np.conj(z[b]) * z[c]
    return sum(0.25 * V(-s) * abs(v) ** 2 for s, v in S.items())
for amp in (0.2, 0.1, 0.05):
    L = 400; n = np.arange(-6 * L, 6 * L + 1); x = n / L; e = np.exp(-x ** 2 / 2)
    z = np.array([amp * e * np.exp(0.7j * x), amp * (0.8 - 0.3j) * e]); al = sum(z[k] * np.exp(1j * om[k] * n) for k in range(2))
    pred = np.sum(L6(z)); print(f"   amplitude {amp}: H = {H(al, V, 1 << 14):.6e}, H/(sextic term) = {H(al, V, 1 << 14) / pred:.4f}")
print("(c) A = (x - sqrt 2)^6, W_A = 4 sin^2 t A(2 cos t): energy per site for alpha_n = 2c cos(pi n/4) and for the corrected wave")
VA = lambda t: 4 * np.sin(t) ** 2 * (2 * np.cos(t) - np.sqrt(2)) ** 6
for c in (0.2, 0.1, 0.05):
    out = []
    for corr in (0, 1):
        g = lambda N: 2 * c * np.cos(np.pi * np.arange(N) / 4) - corr * c ** 3 * np.cos(3 * np.pi * np.arange(N) / 4)
        out.append((H(g(1600), VA, 1 << 14) - H(g(800), VA, 1 << 14)) / 800)
    print(f"   c={c}: E/c^6 = {out[0] / c ** 6:.3f} (predicted limit 512); corrected wave: E/c^8 = {out[1] / c ** 8:.3f}")
print("(d) A = (x - 2 cos w)^6 (1.3 + 0.2 x + 0.1 x^2), w = 2.3, slow wave Z at +-w: H/(2 D eps^7 H_6(Z))")
Zf = lambda t: (0.9 + 0.5j * t) * np.exp(-t ** 2 / 2 + 0.4j * t); dZ = lambda t: (0.5j + (0.9 + 0.5j * t) * (-t + 0.4j)) * np.exp(-t ** 2 / 2 + 0.4j * t)
w = 2.3; B = lambda x: 1.3 + 0.2 * x + 0.1 * x * x; D = 4 * np.sin(w) ** 2 * (2 * np.sin(w)) ** 6 * B(2 * np.cos(w)); h6 = H6(Zf)
def Hld(al, M):
    LD = np.longdouble; pi_ = LD("3.14159265358979323846264338327950288"); t = 2 * pi_ * np.arange(M, dtype=LD) / M; z = np.cos(t) + 1j * np.sin(t)
    x = 2 * np.cos(t); return float(np.mean(4 * np.sin(t) ** 2 * (x - 2 * np.cos(LD(w))) ** 6 * B(x) * np.log1p(phi2(al.astype(LD), z))))
for eps in (0.04, 0.02, 0.01, 0.005):
    n = np.arange(-int(8 / eps), int(8 / eps) + 1); Z = eps * Zf(eps * n); Zt = eps ** 2 * dZ(eps * n); r = []
    for lev in (1, 2):
        cub = -Z ** 3 / (4 * np.sin(w) ** 2) - (lev == 2) * 0.5j * np.cos(w) / np.sin(w) ** 3 * Z ** 2 * Zt
        r.append(Hld(2 * (Z * np.exp(1j * w * n) + cub * np.exp(3j * w * n)).real, 1 << 13) / (2 * D * eps ** 7 * h6))
    print(f"   eps={eps}: correction of order 0: {r[0]:.4f};  with the first derivative term: {r[1]:.4f}", flush=True)
