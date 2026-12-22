# Curated by Paata Ivanisvili
"""Paper audit 2 of version 3 (draft 2): numerical test of Lemma 4.1 and of Lemma 5.1(i). Evidence only.

Solve Lambda psi = lam_e*mu*f(psi) - b*sigma on the torus with the periods 2pi/a (a = 3/4) and 4pi,
psi = e + phi, phi orthogonal to e = sin(ax) sin(y), f(r) = (|r|-s)_+ sgn r, sigma = sgn sin(y/2).
The fixed point equation of the paper is solved with Anderson acceleration.
Usage: python3 steady_state_audit.py
"""
import numpy as np

a, lam_e = 0.75, 1.25
Lx, Ly = 2 * np.pi / a, 4 * np.pi


def grid(nx_, ny_):
    global nx, ny, x, y, X, Y, KX, KY, K, invK, e, sig
    nx, ny = nx_, ny_
    x = np.arange(nx) * Lx / nx
    y = (np.arange(ny) + 0.5) * Ly / ny        # no grid point on the jumps y in 2 pi Z
    X, Y = np.meshgrid(x, y, indexing="ij")
    KX, KY = np.meshgrid(np.fft.fftfreq(nx, 1 / nx) * a, np.fft.fftfreq(ny, 1 / ny) / 2, indexing="ij")
    K = np.hypot(KX, KY)
    invK = np.where(K > 0, 1 / np.where(K > 0, K, 1), 0)
    e = np.sin(a * X) * np.sin(Y)
    sig = np.sign(np.sin(Y / 2))


area = Lx * Ly
mean = lambda f: f.mean() * area
F = np.fft.fft2
Fi = lambda g: np.real(np.fft.ifft2(g))
refl = lambda f: np.roll(f[::-1, :], 1, axis=0)     # x -> -x


def mult(f, m):
    return Fi(F(f) * m)


def solve(s, b, it=400):
    g = lambda r: np.clip(r, -s, s)
    e2 = mean(e * e)

    def step(phi):
        gp = g(e + phi)
        mu = 1 / (1 - mean(gp * e) / e2)
        rhs = lam_e * mu * (gp - mean(gp * e) / e2 * e) + b * sig
        den = K - lam_e * mu
        out = -Fi(F(rhs) / den)
        out -= mean(out * e) / e2 * e
        return out, mu

    phi = np.zeros_like(e)
    PH, GH = [], []
    for n in range(it):
        out, mu = step(phi)
        res = out - phi
        r = np.abs(res).max()
        if r < 1e-12:
            break
        PH.append(phi.ravel().copy())
        GH.append(res.ravel().copy())
        if len(PH) > 8:
            PH.pop(0)
            GH.pop(0)
        if len(PH) == 1:
            phi = phi + res
        else:
            dG = np.array([GH[-1] - q for q in GH[:-1]]).T
            dP = np.array([PH[-1] - q for q in PH[:-1]]).T
            c = np.linalg.lstsq(dG, GH[-1], rcond=None)[0]
            phi = (PH[-1] + GH[-1] - (dP + dG) @ c).reshape(phi.shape)
    psi = e + phi
    f = psi - g(psi)
    return psi, mu, n, r, g, f, np.sqrt(np.mean((mult(psi, K) - lam_e * mu * f + b * sig) ** 2))


print("    s       b      grid       iter  step      mu-1     |phi|_oo  |psi^e|_oo/b   lam_0    (a-lam_0)/sqrt(s)   max|V+a sin y|/(a sin y)")
keep = None
for s, b, n1 in ((0.1, .004, 192), (0.05, .004, 192), (0.02, .004, 192), (0.02, .001, 192), (0.02, .001, 384), (0.01, .001, 384), (0.005, .001, 384),
                 (0.005, .0005, 768), (0.0025, .0005, 768), (0.00125, .0002, 1536)):
    grid(n1, 2 * n1)
    psi, mu, n, r, g, f, res = solve(s, b)
    psie, psio = 0.5 * (psi + refl(psi)), 0.5 * (psi - refl(psi))
    V = -Fi(1j * KX * F(psio))[0, :]            # the odd part is smooth near the grid
    sel = (Y[0] > 0.1) & (Y[0] < np.pi - 0.1)
    dev = np.abs(V[sel] + a * np.sin(Y[0][sel])) / (a * np.sin(Y[0][sel]))
    l0 = -V[1] / np.sin(Y[0][1])
    print("  %.5f  %.4f  %4dx%-4d  %3d  %.1e  %.5f   %.4f     %.3f       %.4f      %.3f               %.4f" %
          (s, b, nx, ny, n, r, mu - 1, np.abs(psi - e).max(), np.abs(psie).max() / b, l0, (a - l0) / np.sqrt(s), dev.max()))
    if s == 0.05:
        keep = (s, b, psi, mu, g, n1)

# Lemma 5.1(i): A(F) - A(Theta_b) = G(F) + Q(F - Theta_b), exact for the discrete solution up to its residual
s, b, psi, mu, g, n1 = keep
grid(n1, 2 * n1)
Tb = -mult(psi, K)
Lam1 = lambda q: mult(q, invK)
A = lambda q: mean(s * np.abs(q - b * sig) + (q - b * sig) ** 2 / (2 * lam_e * mu)) - 0.5 * mean(q * Lam1(q))
Q = lambda q: mean(q * q) / (2 * lam_e * mu) - 0.5 * mean(q * Lam1(q))
G = lambda q: mean(s * np.abs(q - b * sig) + g(psi) * (q - b * sig))
rng = np.random.default_rng(1)
worst = 0
for _ in range(20):
    h = np.zeros_like(e)
    for j in range(4):
        for k in range(1, 6):
            h += rng.normal() * np.cos(j * a * X) * np.sin((2 * k - 1) * Y / 2) + rng.normal() * np.sin((j + 1) * a * X) * np.sin(k * Y)
    q = Tb + 0.3 * rng.random() * h
    worst = max(worst, abs(A(q) - A(Tb) - G(q) - Q(q - Tb)) / abs(Q(q - Tb)))
print("Lemma 5.1(i): largest relative error over 20 random F: %.1e" % worst)
