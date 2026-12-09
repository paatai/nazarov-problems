"""Check of (F2): sup_{x,y>0} p_1(x,y) for BESQ^{2-2mu} absorbed at 0, where (w.r.t. dy)
    p_1(x,y) = (1/2) (x/y)^{mu/2} exp(-(x+y)/2) I_mu(sqrt(x y)).
Claims checked: sqrt(mu) * sup p_1 -> 1/(2 sqrt(2 pi)) = 0.19947 (attained as y -> 0, x = 2 mu),
and sup_x p_1(x,y) * sqrt(y) stays bounded.
log I_mu uses the Debye uniform expansion with two correction terms (checked against mpmath)."""
import numpy as np
import mpmath as mp


def log_iv(mu, z):
    w = z / mu
    sq = np.sqrt(1.0 + w * w)
    t = 1.0 / sq
    eta = sq + np.log(w / (1.0 + sq))
    u1 = (3 * t - 5 * t ** 3) / 24.0
    u2 = (81 * t ** 2 - 462 * t ** 4 + 385 * t ** 6) / 1152.0
    return mu * eta - 0.5 * np.log(2 * np.pi * mu) - 0.25 * np.log1p(w * w) + np.log1p(u1 / mu + u2 / mu ** 2)


def log_p1(mu, x, y):
    z = np.sqrt(x * y)
    return -np.log(2.0) + 0.5 * mu * (np.log(x) - np.log(y)) - 0.5 * (x + y) + log_iv(mu, z)


mp.mp.dps = 30
for mu, z in ((12.5, 3.0), (12.5, 40.0), (125.0, 50.0), (1250.0, 900.0), (1250.0, 5000.0)):
    try:
        exact = float(mp.log(mp.besseli(mu, z, maxterms=10 ** 6)))
    except mp.libmp.libhyper.NoConvergence:
        exact = float("nan")
    print(f"check log I_{mu}({z}): Debye {log_iv(mu, z):.10f}  mpmath {exact:.10f}")

from scipy.integrate import quad
from scipy.special import gammainc

for mu, x in ((12.5, 20.0), (12.5, 30.0), (125.0, 240.0), (125.0, 260.0)):
    mass, _ = quad(lambda y: np.exp(log_p1(mu, x, y)), 0.0, np.inf, limit=500, points=None)
    print(f"mass check mu={mu}, x={x}: int p_1 dy = {mass:.8f}, P(Gamma_mu < x/2) = {gammainc(mu, x / 2):.8f}")

for mu in (12.5, 125.0, 1250.0, 12500.0):
    xs = mu * np.geomspace(1e-2, 30.0, 1500)
    ys = mu * np.geomspace(1e-7, 30.0, 2500)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    L = log_p1(mu, X, Y)
    i, j = np.unravel_index(np.argmax(L), L.shape)
    A = np.exp(L[i, j]) * np.sqrt(mu)
    B = np.max(np.exp(L + 0.5 * np.log(Y)))
    far = xs > 2 * (mu + 1)
    A_far = np.exp(np.max(L[far])) * np.sqrt(mu)
    lim = 0.5 * float(mp.exp(mu * mp.log(mu) - mu - mp.loggamma(mu + 1))) * np.sqrt(mu)
    print(f"mu={mu:8.1f}: sqrt(mu)*sup p_1 = {A:.5f} at x/mu={xs[i]/mu:.3f}, y/mu={ys[j]/mu:.2e}; "
          f"y->0 limit value {lim:.5f}; sup over x>2(mu+1): {A_far:.5f}; sup sqrt(y)*p_1 = {B:.5f}")
print("Gaussian constant 1/(2 sqrt(2 pi)) =", 1 / (2 * np.sqrt(2 * np.pi)))
