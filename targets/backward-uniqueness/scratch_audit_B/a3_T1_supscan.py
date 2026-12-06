"""Fine scan of the exact one-parameter Lipschitz ratio of Lemma 3.3 (evidence only):
ratio(h)^2 = delta^2 [ (1-a)^2 ||Gt||^2 + a ||Gt - T_b Gt||^2 ] / [ (1-a)^2 ||psi||^2 + a rho(b) ],  a = e^{-h}, b = delta h.
rho(b) in closed form (Lemma 3.4); R_G(b) = int Gt(w) Gt(w-b) dw by adaptive quadrature."""
import numpy as np
from scipy.integrate import quad


def psi(w):
    return np.cos(np.pi * w / 2)**2 if abs(w) <= 1 else 0.0


def dpsi(w):
    return -(np.pi / 2) * np.sin(np.pi * w) if abs(w) <= 1 else 0.0


def Gt(w, d):
    if abs(w) > 1:
        return 0.0
    e = np.exp(d * w)
    return ((1 - e) / d) * psi(w) + e * dpsi(w)


def RG(b, d):
    if b >= 2:
        return 0.0
    val, _ = quad(lambda w: Gt(w, d) * Gt(w - b, d), b - 1, 1, limit=400, epsabs=1e-15, epsrel=1e-13)
    return val


def rho(b):
    b = abs(b)
    if b >= 2:
        return 1.5
    R = 0.25 * ((2 - b) * (1 + 0.5 * np.cos(np.pi * b)) + 1.5 / np.pi * np.sin(np.pi * b))
    return 2 * (0.75 - R)


for gam in [1.0, 0.25]:
    d = gam / 16
    G0 = RG(0.0, d)
    hs = np.concatenate([np.logspace(-5, 3.5, 3000)])
    best = (0, None)
    for h in hs:
        a = np.exp(-h)
        b = d * h
        if b < 1e-7:
            # use Taylor: ||Gt - T_b Gt||^2 ~ b^2 ||Gt'||^2 ; rho ~ b^2 ||psi'||^2 -- avoid cancellation
            continue
        num = (1 - a)**2 * G0 + a * 2 * (G0 - RG(b, d))
        den = (1 - a)**2 * 0.75 + a * rho(b)
        r = d * np.sqrt(num / den)
        if r > best[0]:
            best = (r, h)
    # h -> 0 limit
    G1sq, _ = quad(lambda w: (np.exp(d * w) * (-psi(w)) + ((1 - np.exp(d * w)) / d) * dpsi(w)
                              + d * np.exp(d * w) * dpsi(w) - np.exp(d * w) * (np.pi**2 / 2) * np.cos(np.pi * w))**2, -1, 1, limit=400)
    lim0 = d * np.sqrt((G0 + d**2 * G1sq) / (0.75 + d**2 * np.pi**2 / 4))
    print(f"gamma={gam}, delta={d}: sup over scanned h = {best[0]:.6f} at h={best[1]:.4g};  h->0 limit = {lim0:.6f}"
          f";  h=inf value = {d * np.sqrt(G0 / 0.75):.6f};  sup/delta = {max(best[0], lim0) / d:.4f}")
