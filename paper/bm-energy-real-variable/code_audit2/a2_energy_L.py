"""Auditor 2: independent numerical checks of the explicit weight of Theorem A.

Omega(x) = sum_{j>=4} H_j min{1, (4/j) log_+(l_j/|x-x_j|)},  H_j = 2^j j^{-1/2}, x_j = 3*2^{j-1}, l_j = 2^{j-2}.

Checks (evidence only):
 (a) E(psi_L) for psi_L(u) = min(1, L^{-1} log_+(1/|u|)) via the exact formula
     psi_L^(xi) = 2 (Si(xi) - Si(a xi)) / (L xi), a = e^{-L}, E(f) = int |xi| |f^|^2 dxi,
     compared with the upper bound 2 pi^2 / L (Dirichlet principle, radial extension) and with an FFT.
 (b) E(k_j), k_j = spike_j / x, by FFT after rescaling x = x_j + l_j u (E is dilation invariant):
     E(k_j) = (H_j/l_j)^2 E(psi_j(u)/(6+u)), with psi_j = psi_{j/4}.
 (c) L(Omega) = int Omega dP: per-spike integrals and partial sums.
 (d) supports disjoint, Omega = 0 on (-inf, 20], flat-top half-width a_j = l_j e^{-j/4}.
 (e) cost series sum_j H_j^2 4^{-j} = sum 1/j (diverges).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.special import sici
from scipy.integrate import quad


def E_psi_exact(L):
    a = np.exp(-L)
    f = lambda s: (sici(np.exp(s))[0] - sici(a * np.exp(s))[0]) ** 2  # xi = e^s, dxi/xi = ds
    # integrand ~ xi^2 near 0, ~ 1/(a xi)^2 at infinity; integrate over s in [-40, L+40]
    pts = np.linspace(-40.0, L + 40.0, 400)
    tot = 0.0
    for s0, s1 in zip(pts[:-1], pts[1:]):
        tot += quad(f, s0, s1, limit=200)[0]
    return 8.0 / L ** 2 * tot


def E_fft(fvals, dx):
    n = fvals.size
    fh = np.fft.rfft(fvals) * dx  # approximates int f e^{-i x xi} dx
    xi = 2 * np.pi * np.fft.rfftfreq(n, d=dx)
    # E = int_R |xi| |f^|^2 dxi = 2 int_0^inf xi |f^|^2 dxi
    dxi = xi[1] - xi[0]
    return 2.0 * np.sum(xi * np.abs(fh) ** 2) * dxi


def psi(u, L):
    au = np.abs(u)
    out = np.zeros_like(u)
    m = au < 1
    with np.errstate(divide="ignore"):
        out[m] = np.minimum(1.0, np.log(1.0 / au[m]) / L)
    out[au == 0] = 1.0
    return out


if __name__ == "__main__":
    print("(a) E(psi_L): exact (Si formula), FFT, bound 2 pi^2/L, ratio exact/bound")
    for L in [1.0, 2.0, 4.0, 8.0, 16.0]:
        ex = E_psi_exact(L)
        n = 2 ** 22
        x = np.linspace(-8, 8, n, endpoint=False)
        dx = x[1] - x[0]
        ef = E_fft(psi(x, L), dx)
        print(f"  L={L:5.1f}  exact={ex:.6f}  fft={ef:.6f}  bound={2*np.pi**2/L:.6f}  ratio={ex/(2*np.pi**2/L):.4f}")

    print("(b) E(k_j) by FFT: E(k_j) = (H_j/l_j)^2 E(psi_j(u)/(6+u));  j^2 E(k_j)")
    tot = 0.0
    n = 2 ** 22
    x = np.linspace(-8, 8, n, endpoint=False)
    dx = x[1] - x[0]
    Ek = {}
    for j in range(4, 41):
        L = j / 4.0
        g = psi(x, L) / (6.0 + x)
        g[np.abs(x) >= 1] = 0.0
        Eg = E_fft(g, dx)
        Hj, lj = 2.0 ** j / np.sqrt(j), 2.0 ** (j - 2)
        Ek[j] = (Hj / lj) ** 2 * Eg
        tot += Ek[j]
        if j in (4, 5, 6, 8, 10, 15, 20, 25, 30, 35, 40):
            bound = (16.0 / j) * (2 * (1 / 25.0) * 2 * np.pi ** 2 / L)  # crude: 2||m||^2 E(psi) part only
            print(f"  j={j:3d}  E(k_j)={Ek[j]:.5e}  j^2 E(k_j)={j*j*Ek[j]:.4f}  (main-term bound {bound:.4e})")
    print(f"  sum_{{j=4}}^{{40}} E(k_j) = {tot:.4f}; tail beyond 40 ~ c/40 with c=j^2E(k_j)~{40*40*Ek[40]:.2f}: {40*Ek[40]:.4f}")

    print("(c) L(Omega) = int Omega dP")
    Ltot = 0.0
    for j in range(4, 201):
        Hj, xj, lj = 2.0 ** j / np.sqrt(j), 3 * 2.0 ** (j - 1), 2.0 ** (j - 2)
        f = lambda u: psi(np.array([u]), j / 4.0)[0] / (np.pi * (1 + (xj + lj * u) ** 2))
        a = np.exp(-j / 4.0)
        val = 0.0
        for (p, q) in [(-1, -a), (-a, a), (a, 1)]:
            val += quad(f, p, q, limit=200)[0]
        val *= Hj * lj
        Ltot += val
        if j in (4, 5, 10, 20, 50, 100, 200):
            print(f"  j={j:3d}  int spike_j dP = {val:.5e}   j^1.5 * that = {val*j**1.5:.4f}   partial sum = {Ltot:.5f}")

    print("(d) supports, flat tops")
    for j in range(4, 9):
        xj, lj = 3 * 2 ** (j - 1), 2 ** (j - 2)
        print(f"  j={j}: support ({xj-lj}, {xj+lj}), flat-top half-width a_j = {lj*np.exp(-j/4):.4f}")
    for j in (10, 20, 30, 40, 60):
        print(f"  j={j}: a_j = l_j e^(-j/4) = {2.0**(j-2)*np.exp(-j/4):.4e}")
    print("  disjoint: x_j + l_j = 1.75*2^j < x_{j+1} - l_{j+1} = 2.5*2^j for all j: True")

    print("(e) sum_{j=4}^{J} H_j^2 4^{-j} = sum 1/j :")
    for J in (10, 100, 1000, 10 ** 6):
        print(f"  J={J}: {sum(1.0/j for j in range(4, J+1)):.4f}")
