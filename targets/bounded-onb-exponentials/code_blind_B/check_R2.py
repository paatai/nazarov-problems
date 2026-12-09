"""Evidence for R2: |A_{a,b}(phi)| <= a(delta) under the hypothesis
Lam sin(psi) >= max{0,-a,-(b+1)} on [phi-delta, phi+delta].
Also compares with the sharper bound a~(delta) = (2/pi) log cot(delta/4) + N(delta),
N(delta) = (1/pi) int_0^pi delta dtau / |1 - exp(i delta e^{i tau})| (semicircle contour).
"""
import numpy as np
from scipy.special import jv
from scipy.integrate import quad

rng = np.random.default_rng(12345)


def a_claim(d):
    return (2 / np.pi) * (np.log(1 / np.tan(d / 4)) + d + np.sqrt(2 * d / np.sin(d / 2)))


def N_semi(d):
    f = lambda tau: d / abs(1 - np.exp(1j * d * np.exp(1j * tau)))
    return quad(f, 0, np.pi, epsabs=1e-13, epsrel=1e-13)[0] / np.pi


def a_sharp(d):
    return (2 / np.pi) * np.log(1 / np.tan(d / 4)) + N_semi(d)


def A(a, b, Lam, phi):
    ks = np.arange(a, b + 1)
    J = jv(np.abs(ks), Lam) * np.where((ks < 0) & (ks % 2 == 1), -1.0, 1.0)
    return np.sum((1j) ** (ks % 4) * J * np.exp(1j * ks * phi))


def min_sin(phi, d):
    lo, hi = phi - d, phi + d
    return min(np.sin(lo), np.sin(hi)) if not (lo <= np.pi / 2 <= hi) else min(np.sin(lo), np.sin(hi))


if __name__ == "__main__":
    for d in [0.05, 0.1, 0.2, 0.4, 0.625, 0.8, 1.0, 1.2, 1.5]:
        print(f"delta={d:5.3f}  a(delta)={a_claim(d):.4f}  a~(delta)={a_sharp(d):.4f}  N={N_semi(d):.4f}  claimed near part={(2/np.pi)*(d+np.sqrt(2*d/np.sin(d/2))):.4f}")
    worst_ratio = 0
    worst = None
    for trial in range(40000):
        d = rng.uniform(0.02, 1.5)
        phi = rng.uniform(d + 1e-9, np.pi - d - 1e-9)
        Lam = 10 ** rng.uniform(-0.5, 2.7)
        s = min_sin(phi, d)
        thr = Lam * s  # need max(0,-a,-(b+1)) <= thr  ->  a >= -thr
        amin = int(np.ceil(-thr))
        mode = rng.integers(0, 3)
        if mode == 0:
            a = amin  # window edge at the critical frequency
        elif mode == 1:
            a = amin + rng.integers(0, 5)
        else:
            a = rng.integers(amin, amin + int(Lam) + 3)
        b = a + rng.integers(0, int(2.5 * Lam) + 10)
        val = abs(A(a, b, Lam, phi))
        bound = a_sharp(d) if trial % 50 == 0 else None
        ac = a_claim(d)
        if val / ac > worst_ratio:
            worst_ratio = val / ac
            worst = (val, ac, d, phi, Lam, a, b)
    print("max |A|/a(delta) over random admissible instances:", worst_ratio)
    print("worst instance (|A|, a(delta), delta, phi, Lam, a, b):", worst)
