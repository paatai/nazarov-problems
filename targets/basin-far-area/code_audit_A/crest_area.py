# Curated by Paata Ivanisvili
# Test (evidence only) of Section 5 of constructor_A.md. On the strip S the potential is
#   U = g x - y^2 + log|zeta + eta(zeta)|,  g = 10 R/T, |eta| <= kappa = 1e-3 min(g,1/g).
# Ascending curves from the zero a' in the directions theta, |theta| < pi/2: times t1, t2 at X = 1.05 R and X = 20 R,
# |Y| <= 0.8, and the area  int (e^{-2 t1} - e^{-2 t2})/2 dtheta  of the part of B(a') beyond 1.05 R, against e^{-T}.
# The perturbation eta is a random polynomial-exponential sum, scaled to sup |eta| = kappa on the strip.
import numpy as np
rng = np.random.default_rng(3)
def run(R, T, nth=41, pert=True):
    g = 10 * R / T; kap = 1e-3 * min(g, 1 / g)
    fr = rng.uniform(-0.8, 0.8, 6); ph = rng.uniform(0, 2 * np.pi, 6); am = rng.uniform(0.3, 1, 6)
    am = am / np.sum(am * np.exp(1.5 * abs(fr))) * (kap if pert else 0)
    eta = lambda z: np.sum(am[:, None] * np.exp(1j * (fr[:, None] * z[None, :] + ph[:, None])), 0)
    deta = lambda z: np.sum(1j * fr[:, None] * am[:, None] * np.exp(1j * (fr[:, None] * z[None, :] + ph[:, None])), 0)
    a = np.array([0j])
    for _ in range(30): a = a - (a + eta(a)) / (1 + deta(a))
    a = a[0]
    th = np.linspace(-np.pi / 2, np.pi / 2, nth + 2)[1:-1]
    r0 = 1e-4 * min(1, 1 / g)
    z = a + r0 * np.exp(1j * th); t = np.full(nth, r0 ** 2 / 2)
    def grad(z):
        h = (1 + deta(z)) / (z + eta(z))
        return (g + h.real) + 1j * (-2 * z.imag - h.imag)
    t1 = np.full(nth, np.nan); t2 = np.full(nth, np.nan); ymax = np.zeros(nth); alive = np.ones(nth, bool)
    n = 0
    while alive.any() and n < 4000000:
        v = grad(z); sp = abs(v); rho = abs(z - a)
        dt = np.minimum(0.02, 0.02 * np.minimum(rho, 1.0) / sp)      # step: small fraction of the distance to the zero
        dt = np.minimum(np.maximum(dt, 0), 0.02)
        k1 = v; k2 = grad(z + dt / 2 * k1); k3 = grad(z + dt / 2 * k2); k4 = grad(z + dt * k3)
        zn = z + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        X, Xn = (z - a).real, (zn - a).real
        for L, tt in ((1.05 * R, t1), (20 * R, t2)):
            c = alive & np.isnan(tt) & (Xn >= L)
            tt[c] = (t + dt * (L - X) / (Xn - X))[c]
        z = np.where(alive, zn, z); t = np.where(alive, t + dt, t)
        ymax = np.maximum(ymax, abs((z - a).imag)); alive &= np.isnan(t2); n += 1
    w = np.pi / (nth + 1)
    # e^{-2t} can underflow only for large T: use logs
    e1 = np.exp(-2 * (t1 - t1.min())); e2 = np.exp(-2 * (t2 - t1.min()))
    la = np.log(np.sum((e1 - e2) / 2) * w) - 2 * t1.min()
    return g, t1.max() / T, t2.min() / T, ymax.max(), la, n
print('   R      T        g     max t1/T  min t2/T  max|Y|   log(area)   -T    log(area)+T>0')
for R in (6.0, 12.0, 25.0):
    for T in (1.0, 2.0, R ** 0.8, R, R ** 1.6 / 2, R ** 2 / np.log(R)):
        T = min(max(T, 1), R ** 2 / np.log(R))
        g, a1, a2, y, la, n = run(R, T)
        print('%5.0f %8.2f %8.3f %9.4f %9.4f %8.4f %11.3f %8.2f   %s' % (R, T, g, a1, a2, y, la, -T, la + T > 0))
