"""Model question for (M2), p < 2 (numerical experiment).   Curated by Paata Ivanisvili
phi >= 0 on the circle, mean 1.  u = heat extension, U = int (u^m-1) tau^{-1/2} dtau.
Look for phi, y > 0 with  U' <= y (phi^m - 1)  everywhere.  We minimize
  mean( max(0, U' - y(phi^m-1))^2 )^{1/2} / size,   size = std(phi) (or entropy),
starting from random and structured data."""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize

M = int(sys.argv[2]) if len(sys.argv) > 2 else 256
m = int(sys.argv[1]) if len(sys.argv) > 1 else 2
th = 2 * np.pi * np.arange(M) / M
k = np.fft.rfftfreq(M, 1.0 / M)
# quadrature in s = log tau
s = np.linspace(np.log(0.2 / M ** 2), np.log(12.0), 70)
ds = s[1] - s[0]
tau = np.exp(s)
E = np.exp(-np.outer(tau, k ** 2))            # (J,K)
wt = tau ** 0.5 * ds                          # tau^{-1/2} dtau = tau^{1/2} ds


def field(phi):
    ph = np.fft.rfft(phi)
    uh = E * ph[None, :]
    u = np.fft.irfft(uh, n=M, axis=1)
    U = (wt[:, None] * (u ** m - 1)).sum(axis=0)
    # scales below the grid: u = phi
    U = U + 2 * tau[0] ** 0.5 * (phi ** m - 1)
    Up = np.fft.irfft(1j * k * np.fft.rfft(U), n=M)
    return U, Up, u


def obj_grad(g, y):
    e = np.exp(g - g.max())
    Z = e.mean()
    phi = e / Z
    U, Up, u = field(phi)
    r = Up - y * (phi ** m - 1)
    rp = np.maximum(r, 0)
    ent = np.mean(phi * np.log(np.maximum(phi, 1e-300)))
    val = np.mean(rp ** 2)
    # adjoint
    lam = 2 * rp / M
    dphi = -lam * y * m * phi ** (m - 1)
    q = np.fft.irfft(-1j * k * np.fft.rfft(lam), n=M)     # adjoint of d/dtheta
    dphi += 2 * tau[0] ** 0.5 * m * phi ** (m - 1) * q
    G = wt[:, None] * m * u ** (m - 1) * q[None, :]
    dphi += np.fft.irfft((E * np.fft.rfft(G, axis=1)).sum(axis=0), n=M)
    dy = -np.sum(lam * (phi ** m - 1))
    return val, ent, phi, dphi, dy, Up


KK = int(sys.argv[3]) if len(sys.argv) > 3 else 16      # g has frequencies 1..KK (oversampling M/KK)
B = np.concatenate([np.cos(np.outer(np.arange(1, KK + 1), th)), np.sin(np.outer(np.arange(1, KK + 1), th))])


def fun(z, e0):
    g, ly = z[:-1] @ B, z[-1]
    y = np.exp(ly)
    val, ent, phi, dphi, dy, Up = obj_grad(g, y)
    pen = max(0.0, e0 - ent)
    F = val + 10 * pen ** 2
    if pen > 0:
        dphi = dphi - 20 * pen * (np.log(np.maximum(phi, 1e-300)) + 1) / M
    dg = dphi * phi - phi * np.sum(dphi * phi) / M
    return F, np.concatenate([B @ dg, [dy * y]])


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    z0 = np.concatenate([0.3 * rng.normal(size=2 * KK) / (1 + np.arange(2 * KK) % KK), [0.1]])
    f0, g0 = fun(z0, 0.3)
    d = rng.normal(size=2 * KK + 1)
    h = 1e-6
    print("gradient check", (fun(z0 + h * d, 0.3)[0] - fun(z0 - h * d, 0.3)[0]) / (2 * h), g0 @ d)
    for e0 in (0.05, 0.2, 0.5):
        res = []
        for trial in range(8):
            amp = 1.0 / (1 + np.arange(KK))
            z = np.concatenate([rng.normal(size=KK) * amp, rng.normal(size=KK) * amp]) * (0.5 + trial / 5)
            z = np.concatenate([z, [rng.uniform(-1, 1.5)]])
            r = minimize(fun, z, args=(e0,), jac=True, method="L-BFGS-B", options=dict(maxiter=1500, maxfun=2000))
            y = np.exp(r.x[-1])
            g = r.x[:-1] @ B
            val, ent, phi, _, _, Up = obj_grad(g, y)
            res.append((np.sqrt(val), y, ent, phi.min(), phi.max(), np.max(Up - y * (phi ** m - 1)), np.sqrt(np.mean(Up ** 2))))
        res.sort()
        print("m", m, "M", M, "K", KK, "entropy >=", e0)
        for a in res[:3]:
            print("   rms+ %.4g  y %.3g  ent %.3g  min %.3g  max %.3g  sup+ %.4g  rms(U') %.3g" % a, flush=True)
