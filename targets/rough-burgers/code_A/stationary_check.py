"""Numerical evidence for the explicit stationary solution of u_t + u u_x + Lambda u = 0 on T = R/Z.

V(x) = (2/pi) log cot(pi x / 2), 0 < x < 1, extended 1-periodically (odd, mean zero).
Claim: V^2/2 + Hc V = 1/2 a.e., where Hc is the conjugate-function operator (Hc cos = sin, Hc sin = -cos),
so that (V^2/2)_x + Lambda V = 0 in D'(T) because Lambda = d/dx Hc.

Fourier series used (exact): V(x) = (8/pi^2) sum_{n>=1} (O_n/n) sin(2 pi n x), O_n = sum_{m<n} 1/(2m+1).
Checks:
 (1) the Fourier coefficients of V computed by FFT of V on a fine grid agree with (4/pi^2) O_n / n (imaginary part);
 (2) V^2/2 + Hc V computed from the exact series (truncated at N modes) is close to 1/2 away from x = 0;
 (3) the weak form  int (V^2/2) phi_x - V Lambda phi = 0  for trigonometric test functions phi.
"""
import numpy as np
from mpmath import mp, quad, log, cot, pi as mpi, sin as msin, cos as mcos

def O(n):
    return np.cumsum(1.0 / (2 * np.arange(n) + 1))  # O_1..O_n

def V(x):
    x = np.mod(x, 1.0)
    return (2 / np.pi) * np.log(1.0 / np.tan(np.pi * x / 2))

def check_series(N=2**20, nmodes=2**18):
    Ovals = O(nmodes)
    n = np.arange(1, nmodes + 1)
    b = (8 / np.pi**2) * Ovals / n            # sine coefficients
    # exact Fourier sine coefficients b_n = 2 int_0^1 V(x) sin(2 pi n x) dx, compare a few with quadrature
    mp.dps = 30
    res = []
    for k in [1, 2, 3, 10, 50]:
        f = lambda x: 2 * (2 / mpi) * log(cot(mpi * x / 2)) * msin(2 * mpi * k * x)
        val = quad(f, [0, 0.5, 1])
        res.append((k, float(val), b[k - 1]))
    return res

def check_identity(nmodes=2**16, M=2**18):
    Ovals = O(nmodes)
    n = np.arange(1, nmodes + 1)
    b = (8 / np.pi**2) * Ovals / n
    # V = sum b_n sin(2 pi n x);  Hc V = - sum b_n cos(2 pi n x)
    # evaluate by inverse FFT on M points
    coef = np.zeros(M, dtype=complex)
    # sin(2 pi n x) = Im e^{2 pi i n x}; cos = Re
    coef[1:nmodes + 1] = b
    E = np.fft.ifft(coef) * M               # sum b_n e^{2 pi i n x_j}
    x = np.arange(M) / M
    Vs = E.imag
    HV = -E.real
    G = Vs**2 / 2 + HV
    out = {}
    for lo in [0.05, 0.01, 0.001]:
        mask = (x > lo) & (x < 1 - lo)
        out[lo] = (np.max(np.abs(G[mask] - 0.5)), np.max(np.abs(Vs[mask] - V(x[mask]))))
    return out

def check_weak(M=2**20):
    # weak form with phi = cos(2 pi k x) and sin(2 pi k x): int (V^2/2) phi_x dx = int V Lambda phi dx
    x = (np.arange(M) + 0.5) / M          # midpoint rule (integrable log singularities at 0, 1)
    v = V(x)
    out = []
    for k in [1, 2, 3, 7]:
        for name, phi, phix in [("cos", np.cos(2*np.pi*k*x), -2*np.pi*k*np.sin(2*np.pi*k*x)),
                                ("sin", np.sin(2*np.pi*k*x), 2*np.pi*k*np.cos(2*np.pi*k*x))]:
            lhs = np.mean(v**2 / 2 * phix)
            rhs = np.mean(v * 2 * np.pi * k * phi)   # Lambda phi = 2 pi k phi
            out.append((k, name, lhs, rhs, lhs - rhs))
    return out

if __name__ == "__main__":
    print("(1) sine coefficients: k, quadrature, series")
    for r in check_series():
        print("   ", r)
    print("(2) max |V^2/2 + Hc V - 1/2| and max |series - V| on (lo, 1-lo):")
    for lo, (e1, e2) in check_identity().items():
        print("    lo=%g: %.3e  %.3e" % (lo, e1, e2))
    print("(3) weak form residuals int (V^2/2) phi_x - int V Lambda phi:")
    for r in check_weak():
        print("    k=%d %s: %.6f %.6f diff=%.2e" % r)
