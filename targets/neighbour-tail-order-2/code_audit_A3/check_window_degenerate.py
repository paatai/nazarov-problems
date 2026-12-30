# Curated by Paata Ivanisvili
# Hostile audit of N066 A3, Section 5 (the window): for f_th=f+th*g and a saddle s with |F(s)|-1=delta, the offset q of the separatrix of f_th on the normal
# line of gamma at gamma(0), in units of |X|, is q(th)*x^2=X^(gamma_th-gamma)/x..., claim q(0)=th*Im V_g(0)+O(th^2 delta^-6). We measure the exponent:
# second difference (q(th)+q(-th))/(2 th^2) as a function of delta. th=1e-4 delta^2 (with 1e-2 delta^2 one sample with |f_s(0)|=0.16, h'=11, F'=14 left the
# disc of analyticity, whose radius contains the factor e^{-CM}).
import numpy as np, math, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 2); N = 12; rho0 = .05; sq = np.sqrt([float(math.factorial(k)) for k in range(N + 1)])
P = lambda c, z: np.polyval(c[::-1], z); D = lambda c: c[1:] * np.arange(1, len(c))
def field(f):
    f1 = D(f); f2 = D(f1); X = lambda z: z - np.conj(P(f1, z) / P(f, z)); F = lambda z: P(f2, z) / P(f, z) - (P(f1, z) / P(f, z)) ** 2
    return X, F
def saddle(f, s):
    X, F = field(f)
    for _ in range(60):                                                             # Newton: DX v = v - conj(F v) = -X(s)
        x = -X(s); Fs = F(s); v = (x + np.conj(Fs) * np.conj(x)) / (1 - abs(Fs) ** 2); s = s + v     # v - conj(F) conj(v) = x
        if abs(v) < 1e-17: break
    return s
def point_on_line(f, s, eb0, p0, X0):                                               # crossing of the separatrix with the line through p0 orthogonal to X0
    X, F = field(f); Fs = F(s); eb = np.exp(1j * (np.pi - np.angle(Fs)) / 2); eb = eb if (eb * np.conj(eb0)).real > 0 else -eb
    lam = 1 + abs(Fs); eps = 1e-5
    # second-order start on the unstable manifold: z=s+eps*e_b+eps^2*w, (2 lam - DX)w = second-order part of X
    X2 = (X(s + 1e-3 * eb) + X(s - 1e-3 * eb)) / 2e-6; A = 2 * lam - 1; w = (A * X2 - np.conj(Fs) * np.conj(X2)) / (A ** 2 - abs(Fs) ** 2)
    z = s + eps * eb + eps ** 2 * w; dt = 2e-3; side = lambda z: ((z - p0) * np.conj(X0)).real
    while True:
        a = X(z); b = X(z + dt / 2 * a); c = X(z + dt / 2 * b); d = X(z + dt * c); zn = z + dt / 6 * (a + 2 * b + 2 * c + d)
        if side(zn) >= 0: break
        z = zn
    for _ in range(4):                                                              # Newton in time
        h = -side(z) / (X(z) * np.conj(X0)).real; a = X(z); b = X(z + h / 2 * a); c = X(z + h / 2 * b); d = X(z + h * c); z = z + h / 6 * (a + 2 * b + 2 * c + d)
    return z
for delta in (3e-2, 1e-2, 3e-3, 1e-3):
    second = []; first = []
    for rep in range(6):
        xi = (rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)) / 2 ** .5; xi[1] = 0; xi[2] *= (1 + delta) * abs(xi[0]) / (2 ** .5 * abs(xi[2])); f = xi / sq
        g = (rng.standard_normal(N + 1) + 1j * rng.standard_normal(N + 1)) / 2 ** .5 / sq; X, F = field(f); eb = np.exp(1j * (np.pi - np.angle(F(0j))) / 2)
        p0 = rho0 * eb; X0 = X(p0); p0 = point_on_line(f, 0j, eb, p0, X0); X0 = X(p0); th = 1e-4 * delta ** 2
        q = [((point_on_line(f + t * g, saddle(f + t * g, 0j), eb, p0, X0) - p0) * np.conj(1j * X0)).real for t in (th, -th)]
        first.append(abs(q[0] - q[1]) / (2 * th)); second.append(abs(q[0] + q[1]) / (2 * th ** 2))
    print("delta=%.0e: median |q'| * delta = %.3f, median |second-order coefficient| * delta^3 = %.3f, max * delta^3 = %.3f, max * delta^6 = %.1e" % (delta, np.median(first) * delta, np.median(second) * delta ** 3, max(second) * delta ** 3, max(second) * delta ** 6))
