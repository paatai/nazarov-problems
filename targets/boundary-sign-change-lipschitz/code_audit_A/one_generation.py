"""Hostile audit A, numerical test of one generation of bumps (evidence only, d = 3).

Domain {X3 > tau*beta(X')}, beta = sum_i eta(X' - (3/2, 4i)), period 4 in X2.
h^ is harmonic there, zero on the boundary, h^ - X1*X3 -> 0.  h^ = X1*X3 + sum_j tau^j w_j,
w_j harmonic in the half-space with boundary values from the Taylor expansion of the
condition h^ = 0 on X3 = tau*beta:
   w_1 = -beta*X1,   w_n = - sum_{j=1}^{n-1} beta^j/j! d3^j w_{n-j}   (n >= 2).
A posteriori check: the sum is evaluated on the true boundary; by the maximum principle the
largest value there bounds the error in the whole domain.
Outputs: psi and its Fourier coefficient, c_6 = mean of psi'^2, the nodal curve X1 = m(X2) of
d3 h^ on the flat part, its first-order approximation tau*psi, the gain of length per period.
"""
import math
import numpy as np

LX, LY, H = 16.0, 4.0, 1 / 128
N1, N2 = int(LX / H), int(LY / H)
x1 = (np.arange(N1) - N1 // 2) * H
x2 = np.arange(N2) * H
X1, X2 = np.meshgrid(x1, x2, indexing="ij")


def eta_raw(r):
    out = np.zeros_like(r)
    m = r < 0.25
    out[m] = np.exp(-1 / (1 - (4 * r[m]) ** 2))
    return out


rr = np.linspace(0, 0.25, 200001)
slope = np.abs(np.diff(eta_raw(rr)) / np.diff(rr)).max()
d2 = np.minimum(X2, LY - X2)
beta = eta_raw(np.sqrt((X1 - 1.5) ** 2 + d2 ** 2)) / slope          # |grad eta| <= 1
print("height of the profile %.4f, largest slope 1" % beta.max())

k1 = 2 * math.pi * np.fft.fftfreq(N1, H)
k2 = 2 * math.pi * np.fft.rfftfreq(N2, H)
K = np.sqrt(k1[:, None] ** 2 + k2[None, :] ** 2)


def d3(w, j):
    return np.fft.irfft2(np.fft.rfft2(w) * (-K) ** j, s=(N1, N2))


order = 7
w = [None, -beta * X1]
for n in range(2, order + 1):
    s = np.zeros_like(beta)
    for j in range(1, n):
        s -= beta ** j / math.factorial(j) * d3(w[n - j], j)
    w.append(s)
V = [None] + [d3(w[n], 1) for n in range(1, order + 1)]

i0 = N1 // 2                                                          # X1 = 0
psi = -V[1][i0]
# direct integral for psi (with the periodic images in X2 and without images in X1)
q = beta > 0
xi1, xi2, g = X1[q], X2[q], (beta * X1)[q]
t = x2[::16]
direct = np.zeros(len(t))
for shift in range(-400, 401):
    direct += (g[None, :] * ((xi1[None, :]) ** 2 + (xi2[None, :] + 4 * shift - t[:, None]) ** 2) ** -1.5).sum(1)
direct *= H * H / (2 * math.pi)
print("psi: min %.6e max %.6e; direct integral min %.6e max %.6e" % (psi.min(), psi.max(), direct.min(), direct.max()))
print("max |(psi - mean) - (direct - mean)| = %.2e" % np.abs((psi[::16] - psi.mean()) - (direct - direct.mean())).max())
c = np.fft.rfft(psi) / N2
print("first Fourier coefficient of psi: %.6e (positive), second: %.2e" % (c[1].real, c[2].real))
kk = 2 * math.pi * np.fft.rfftfreq(N2, H)
dpsi = np.fft.irfft(1j * kk * np.fft.rfft(psi), n=N2)
c6 = (dpsi ** 2).mean()
print("c_6 = mean psi'^2 = %.4e" % c6)


def residual(tau, npts=4000, seed=0):
    """largest |h^| on the bumps, at grid points, by direct summation of the Fourier series"""
    rng = np.random.default_rng(seed)
    idx = np.argwhere(q)
    idx = idx[rng.choice(len(idx), size=min(npts, len(idx)), replace=False)]
    tot = np.zeros(len(idx))
    # interpolate in the height: exact values on Chebyshev levels
    zmax = tau * beta.max()
    M = 14
    lev = 0.5 * zmax * (1 + np.cos(math.pi * (2 * np.arange(M) + 1) / (2 * M)))
    what = sum(tau ** n * np.fft.rfft2(w[n]) for n in range(1, order + 1))
    vals = np.array([np.fft.irfft2(what * np.exp(-K * z), s=(N1, N2))[idx[:, 0], idx[:, 1]] for z in lev])
    z = tau * beta[idx[:, 0], idx[:, 1]]
    L = np.ones((M, len(idx)))
    for a in range(M):
        for b in range(M):
            if a != b:
                L[a] *= (z - lev[b]) / (lev[a] - lev[b])
    tot = (vals * L).sum(0) + X1[idx[:, 0], idx[:, 1]] * z
    return np.abs(tot).max()


for tau in (0.1, 0.3, 1.0):
    vv = sum(tau ** n * V[n] for n in range(1, order + 1))
    lo, hi = i0 - 40, i0 + 41
    m = np.zeros(N2)
    for j in range(N2):
        F = x1[lo:hi] + vv[lo:hi, j]
        k = np.where((F[:-1] < 0) & (F[1:] >= 0))[0]
        assert len(k) == 1
        k = k[0]
        m[j] = x1[lo + k] - F[k] * H / (F[k + 1] - F[k])
    dm = np.fft.irfft(1j * kk * np.fft.rfft(m), n=N2)
    gain = (np.sqrt(1 + dm ** 2) - 1).mean()
    print("tau = %.1f: residual on the true boundary %.1e (size of h there %.1e); max|m - tau psi|/tau^2 = %.2e; "
          "gain of length / (tau^2 c_6 / 2) = %.4f" % (tau, residual(tau), tau * (beta * X1).max(),
                                                       np.abs(m - tau * psi).max() / tau ** 2, gain / (tau ** 2 * c6 / 2)))
