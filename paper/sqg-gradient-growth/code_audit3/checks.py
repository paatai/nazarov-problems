"""Independent numerical checks for the paper sqg-gradient-growth, version 2 (floating point, evidence only).
1. Theorem 3(b): time derivative of |grad theta|^2 at the point (-pi/6,-pi/6), computed spectrally from the equation.
2. Identity (5.1): g . Lambda g = Lambda(|g|^2)/2 + D/2 at random points, D by quadrature.
3. Formula (5.2) for the derivatives of the velocity: the symbol of the right side for random frequencies and cut-off radii.
4. Lemma 3.3: -int_S u . grad(alpha) = 2 pi psi(O) for random stream functions in the symmetry class.
5. Lemma 3.2: E = |Theta|^2 - <Theta, Lambda^{-1} Theta> and psi(O) >= 4/5 along a computed solution with thin slits."""
import numpy as np
rng = np.random.default_rng(5)
n = 256
x = 2 * np.pi * np.arange(n) / n
X1, X2 = np.meshgrid(x, x, indexing='ij')
k = np.fft.fftfreq(n, 1 / n)
K1, K2 = np.meshgrid(k, k, indexing='ij')
A = np.hypot(K1, K2)
iA = np.where(A > 0, 1 / np.where(A > 0, A, 1), 0)
F = np.fft.fft2
I = lambda h: np.fft.ifft2(h).real
d1 = lambda f: I(1j * K1 * F(f))
d2 = lambda f: I(1j * K2 * F(f))
Lam = lambda f: I(A * F(f))
vel = lambda f: (I(-1j * K2 * iA * F(f)), I(1j * K1 * iA * F(f)))


def at(f, p):
    """value of the trigonometric interpolant at p"""
    h = F(f) / n ** 2
    return (h * np.exp(1j * (K1 * p[0] + K2 * p[1]))).sum().real


print('1. Theorem 3(b)')
s1, s2 = X1, X2
fun = lambda s: np.sin(s) + np.cos(2 * s) / 4
p = (-np.pi / 6, -np.pi / 6)
for M in (8.0, 32 / 3, 12.0, 20.0):
    th = M / 2 * (fun(s1) - fun(s2))
    u1, u2 = vel(th)
    rhs = -(u1 * d1(th) + u2 * d2(th)) - Lam(th)
    g = (at(d1(th), p), at(d2(th), p))
    dt = 2 * (g[0] * at(d1(rhs), p) + g[1] * at(d2(rhs), p))
    print(f'   M={M:7.4f} sup|theta0|/M={np.abs(th).max()/M:.6f}  |g0|^2-max|grad|^2={g[0]**2+g[1]**2-(d1(th)**2+d2(th)**2).max():.2e}  '
          f'(1/2)d_t|g|^2/|g0|^2={dt/2/(g[0]**2+g[1]**2):.6f}  M/8-4/3={M/8-4/3:.6f}')

print('2. identity (5.1)')
q = rng.normal(size=(9, 9)) + 1j * rng.normal(size=(9, 9))
f = sum((q[a, b] * np.exp(1j * ((a - 4) * X1 + (b - 4) * X2))).real / (1 + (a - 4) ** 2 + (b - 4) ** 2) ** 2 for a in range(9) for b in range(9))
g1, g2 = d1(f), d2(f)
modes = [(a - 4, b - 4, q[a, b] / (1 + (a - 4) ** 2 + (b - 4) ** 2) ** 2) for a in range(9) for b in range(9)]
grad = lambda y1, y2: (sum((1j * a * c * np.exp(1j * (a * y1 + b * y2))).real for a, b, c in modes), sum((1j * b * c * np.exp(1j * (a * y1 + b * y2))).real for a, b, c in modes))
nr, nt = 4000, 64
for _ in range(3):
    i, j = rng.integers(0, n, 2)
    P = (x[i], x[j])
    lhs = g1[i, j] * Lam(g1)[i, j] + g2[i, j] * Lam(g2)[i, j]
    half = Lam(g1 ** 2 + g2 ** 2)[i, j] / 2
    Rm = 200.0
    t = 2 * np.pi * (np.arange(nt) + .5) / nt
    e = np.linspace(np.log(1e-4), np.log(Rm), nr)
    D = 0
    for tt in t:
        r = np.exp(e)
        G = grad(P[0] + r * np.cos(tt), P[1] + r * np.sin(tt))
        h = ((g1[i, j] - G[0]) ** 2 + (g2[i, j] - G[1]) ** 2) / r
        D += np.trapezoid(h, e) * 2 * np.pi / nt
    tail = 2 * np.pi / Rm * (g1[i, j] ** 2 + g2[i, j] ** 2 + (g1 ** 2 + g2 ** 2).mean())
    D = (D + tail) / (2 * np.pi)
    print(f'   g.Lambda g={lhs:.5f}   Lambda|g|^2/2+D/2={half+D/2:.5f}')

print('3. formula (5.2): symbol of the right side against -xi_j xi_i^perp/|xi|')
ch = lambda s: np.where(s <= 1, 1.0, np.where(s >= 2, 0.0, 0.0)) + np.where((s > 1) & (s < 2), np.exp(-1 / np.clip(2 - s, 1e-12, None)) / (np.exp(-1 / np.clip(2 - s, 1e-12, None)) + np.exp(-1 / np.clip(s - 1, 1e-12, None))), 0)
for _ in range(4):
    xi = rng.normal(size=2) * 1.5
    r0 = rng.uniform(.3, 2)
    a, b = rng.integers(0, 2, 2)          # i = a, j = b
    m = 720
    t = 2 * np.pi * (np.arange(m) + .5) / m
    rr = np.linspace(1e-6, 2 * r0, 4001)
    R, T = np.meshgrid(rr, t, indexing='ij')
    z = (R * np.cos(T), R * np.sin(T))
    zp = (-z[1], z[0])
    ph = np.exp(1j * (xi[0] * z[0] + xi[1] * z[1]))
    first = np.trapezoid((ch(R / r0) * zp[a] / (2 * np.pi * R ** 3) * 1j * xi[b] * (ph - 1) * R).mean(axis=1) * 2 * np.pi, rr)
    # second integral, after integration by parts back: + int (1-eta) K_i i xi_j e^{i xi z}; computed with a smooth radial damping
    out = []
    for L in (60.0, 120.0):
        rr2 = np.linspace(r0, 6 * L, 60001)
        amp = np.exp(-(rr2 / L) ** 2)
        from scipy.special import jv
        rho, om = np.hypot(*xi), np.arctan2(xi[1], xi[0])
        # angular mean of (z^perp)_i/|z| e^{i xi z}: i J_1(rho r) (xi^perp)_i/|xi|
        xp = (-xi[1], xi[0])
        ang = 1j * jv(1, rho * rr2) * xp[a] / rho
        out.append(np.trapezoid((1 - ch(rr2 / r0)) / rr2 * amp * ang * 1j * xi[b], rr2))
    tot = first + out[-1]
    xp = (-xi[1], xi[0])
    print(f'   i={a+1} j={b+1} r={r0:.3f}: {tot.real:.5f} (imag {tot.imag:.1e})   exact {-xi[b]*xp[a]/np.hypot(*xi):.5f}')

print('4. winding identity of Lemma 3.3')
m1, m2 = 1600, 800
y1 = 2 * np.pi * (np.arange(m1) + .5) / m1
y2 = -np.pi / 2 + np.pi * (np.arange(m2) + .5) / m2
Y1, Y2 = np.meshgrid(y1, y2, indexing='ij')
Z = Y1 + 1j * Y2
c = .5 / np.tan(Z / 2)              # derivative of log sin(z/2) = g + i alpha
ga1, ga2 = c.imag, c.real           # grad alpha = (Im, Re) of the derivative
for _ in range(3):
    psi0, px, py = 0.0, 0 * Y1, 0 * Y1
    for a in range(0, 7, 2):
        for b in range(0, 6):
            co = rng.normal() / (1 + a * a + b * b) ** 1.5
            # even functions, pi-periodic in x1, odd under x2 -> pi - x2:  cos(a x1) cos(b x2), b odd;  sin(a x1) sin(b x2), b even
            if b % 2 == 1:
                psi0 += co
                px += -a * co * np.sin(a * Y1) * np.cos(b * Y2)
                py += -b * co * np.cos(a * Y1) * np.sin(b * Y2)
            elif a > 0 and b > 0:
                px += a * co * np.cos(a * Y1) * np.sin(b * Y2)
                py += b * co * np.sin(a * Y1) * np.cos(b * Y2)
    u1, u2 = -py, px
    val = -(u1 * ga1 + u2 * ga2).sum() * (2 * np.pi / m1) * (np.pi / m2)
    print(f'   -int u.grad alpha = {val:.5f}    2 pi psi(O) = {2*np.pi*psi0:.5f}')

print('5. stability along a solution of (2.1) with kappa = 1/400, rho = 1/20 (n = 256, RK4 with 2/3 dealiasing)')
rho, kap = 1 / 20, 1 / 400


def chi(s):
    s = np.abs(s)
    v = np.clip((s - .5) / .5, 0, 1)
    w = np.where(v < 1, np.exp(-1 / np.clip(1 - v, 1e-12, None)), 0)
    y = np.where(v > 0, np.exp(-1 / np.clip(v, 1e-12, None)), 0)
    return w / (w + y)


qq = sum(chi((X1 - np.pi * j) / rho) for j in range(3))
T0 = (1 - qq) * np.cos(X2)
mask = (np.abs(K1) < n / 3) & (np.abs(K2) < n / 3)
h = F(T0) * mask


def N(h):
    th = I(h)
    u1, u2 = I(-1j * K2 * iA * h), I(1j * K1 * iA * h)
    return -(mask * F(u1 * I(1j * K1 * h) + u2 * I(1j * K2 * h))) - kap * A * h


dt, t = .004, 0.0
E0 = None
for step in range(int(12 / dt) + 1):
    if step % 500 == 0:
        c2 = np.abs(h) ** 2 / n ** 4 * (2 * np.pi) ** 2
        E = (c2 * (1 - iA))[A > 0].sum()
        perp = c2[A > 1.5].sum()
        psiO = (h * iA).sum().real / n ** 2
        gr = np.sqrt((I(1j * K1 * h) ** 2 + I(1j * K2 * h) ** 2).max())
        E0 = E if E0 is None else E0
        print(f'   t={t:5.1f}  E/E(0)={E/E0:.4f}  |Theta_perp|^2={perp:.4f} (bound {8*np.pi*rho:.4f})  psi(O)={psiO:.4f}  max|grad|={gr:.1f}')
    k1 = N(h); k2 = N(h + dt / 2 * k1); k3 = N(h + dt / 2 * k2); k4 = N(h + dt * k3)
    h = h + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    t += dt
