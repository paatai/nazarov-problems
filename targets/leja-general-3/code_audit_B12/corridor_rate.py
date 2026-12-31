# Curated by Paata Ivanisvili
# B12, 1.3: "price of a layer". In the coordinate log z the labyrinth is the strip |theta| < pi (walls = spine)
# with the slits {xi = j*h, alpha <= |theta| <= pi}, h = log X, X = 1+P_0/p, alpha = 2 p^(-1/2).
# Positive harmonic functions which vanish on walls and slits decay by exp(-kappa) per layer.
# Bloch condition u(xi+h) = exp(-kappa) u(xi); with the values g on the opening and the modes
# cos(n theta/2), n odd:   cosh(kappa) = min_g <A g,g>/<B g,g>,
#   A = sum n/2*coth(n h/2) g_n^2,  B = sum n/2/sinh(n h/2) g_n^2.
# Trial space g = sum_j c_j sqrt(1-(theta/alpha)^2) U_{2j}(theta/alpha) (Bessel coefficients).
# Since cosh(kappa) is a minimum, the value is an upper bound for kappa up to the truncation in n (tested).
import numpy as np
from scipy.special import jv
from scipy.linalg import eigh

def kappa(p, P0, J=16, nmax=None):
    h = np.log(1 + P0 / p); al = 2 / np.sqrt(p)
    if nmax is None:
        nmax = int(600 * J / al) | 1
    n = np.arange(1, nmax + 1, 2) * 1.0
    x = n * al / 2
    G = np.array([(-1) ** j * (2 * j + 1) * jv(2 * j + 1, x) / x for j in range(J)])
    t = n * h / 2
    # cosh(kappa)-1 is small: use A-B = n/2*tanh(t/2)
    D = (n / 2) * np.tanh(t / 2)
    with np.errstate(over='ignore'):
        B = (n / 2) / np.sinh(np.minimum(t, 700))
    AmB = (G * D) @ G.T; BB = (G * B) @ G.T
    d = 1 / np.sqrt(np.diag(AmB))
    AmB = AmB * d[:, None] * d[None, :]; BB = BB * d[:, None] * d[None, :]
    # largest eigenvalue of BB g = nu AmB g ; cosh(kappa)-1 = 1/nu
    nu = eigh(BB, AmB, eigvals_only=True)[-1]
    return 2 * np.arcsinh(np.sqrt(1 / nu / 2)), h, al

P0 = 24
print("  p      kappa      kappa*sqrt(p)/P0   (pi/4 = %.4f)   J=8/J=16 rel.diff   nmax half: rel.diff" % (np.pi / 4))
for p in [32, 64, 128, 256, 512, 2048, 8192, 32768, 131072]:
    k, h, al = kappa(p, P0)
    k8, _, _ = kappa(p, P0, J=8, nmax=int(600 * 16 / al) | 1)
    kh, _, _ = kappa(p, P0, J=16, nmax=int(300 * 16 / al) | 1)
    print("%7d  %.6f   %.5f            pi*h/(2 alpha)*sqrt(p)/P0 = %.5f   %.1e   %.1e" % (p, k, k * np.sqrt(p) / P0, np.pi * h / (2 * al) * np.sqrt(p) / P0, k8 / k - 1, kh / k - 1))
