"""Hostile audit F (sixth pass): independent checks of Lemma F3 and Lemma F4.

F3: E_1 tau_{r1} = f(1) = int_{r1}^1 m(y)^{-1} int_y^inf m(z) dz dy, computed here in the swapped order
    f(1) = int_{r1}^inf m(z) * S(min(z,1)) dz,  S(x) := int_{r1}^x dy/m(y),
    with m(r) = r e^{H(r)-H(0)} (normalisation cancels).
F4: D_v(r1, rho) = e^{H(rho)} q_v(r1, rho) via an exact-in-time spectral solution of a conservative
    discretisation of the radial generator L f = m^{-1}(m f')' (cell-centred, conductances m(x_{i+1/2})/h,
    masses m(x_i) h), symmetric in l^2(M); q_v(i,j) = sum_k exp(-lam_k v) psi_k(i) psi_k(j).
Independent of code_F (no shared code).  One thread, run time < 1 min.
"""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal

r1 = 2 ** -0.5


def Hrel(r, g):
    """H(r) - H(0) for the potential (4.11)."""
    r = np.asarray(r, dtype=float)
    out = np.zeros_like(r)
    a = (r >= r1) & (r < 1)
    out[a] = g / 4 * (np.log(r[a]) + 1 - r[a] ** 2) - g / 8 * (1 - np.log(2))
    b = r >= 1
    out[b] = -g / 4 * np.log(r[b]) - g / 8 * (1 - np.log(2))
    return out


def m(r, g):
    return r * np.exp(Hrel(r, g))


def f3(g):
    S = lambda x: quad(lambda y: 1.0 / m(np.array([y]), g)[0], r1, x, limit=400, epsabs=0, epsrel=1e-11)[0]
    # inner: z in [r1, 1]: m(z) S(z); outer tail z >= 1: S(1) * int_1^inf m
    I1 = quad(lambda z: m(np.array([z]), g)[0] * S(z), r1, 1, limit=400, epsabs=0, epsrel=1e-10,
              points=[r1 + k * g ** -0.5 for k in range(1, 6) if r1 + k * g ** -0.5 < 1])[0]
    m1 = m(np.array([1.0]), g)[0]
    tail = m1 * 4.0 / (g - 8.0)  # int_1^inf m = m(1) int_1^inf z^{1-g/4} dz
    return I1 + S(1.0) * tail


print("# Lemma F3: gamma * E_1 tau_{r1}, swapped-order quadrature (independent of code_F)")
print("#   (1/m overflows in double precision for gamma >= 1e5; f3_logspace.py covers gamma = 1e2..1e8)")
print("#   gamma   gamma*E_1tau   /log(gamma)   F3 bound 0.8285 log g + 1.67   used: 2 log g")
for e in range(2, 5):
    g = 10.0 ** e
    v = f3(g) * g
    print(f"  1e{e:d}   {v:10.4f}   {v/np.log(g):8.4f}   {0.8285*np.log(g)+1.67:10.4f}   {2*np.log(g):10.4f}")


def rim_kernel(g, vs, h_fac=0.02, lo=0.40):
    """Return dict v -> (grid x, D_v(r1, x)) for the start r1."""
    hi = r1 + min(0.29, 9.0 * g ** -0.5)
    h = h_fac * min(g ** -0.5, (8.0 / g) ** 0.5)
    n_left = int(np.ceil((r1 - lo) / h))
    x = r1 + h * (np.arange(-n_left, int(np.ceil((hi - r1) / h)) + 1))
    i1 = n_left
    assert abs(x[i1] - r1) < 1e-14
    M = m(x, g) * h
    c = m(0.5 * (x[1:] + x[:-1]), g) / h  # conductances
    # generator matrix A = M^{-1} (conductance Laplacian), symmetrised: S = M^{-1/2} K M^{-1/2}, K = -Lap
    diag = np.zeros_like(x)
    diag[:-1] += c
    diag[1:] += c
    d = diag / M
    e = -c / np.sqrt(M[1:] * M[:-1])
    lam, phi = eigh_tridiagonal(d, e)
    psi = phi / np.sqrt(M)[:, None]  # orthonormal in l^2(M)
    out = {}
    for v in vs:
        w = np.exp(-lam * v)
        q = psi @ (w * psi[i1, :])  # q_v(r1, x_j) w.r.t. M
        D = np.exp(Hrel(x, g)) * q  # H(0) normalisation: D = e^{H(x)} q with m = x e^{H(x)-H(0)}
        out[v] = (x, D)
    return out, h, len(x)


print()
print("# Lemma F4: sqrt(v) D_v(r1, rho); claimed >= 0.112 at rho = r1 (v >= 4/g) and >= 0.1 for rho in [r1 - sqrt(v)/10, r1] (v >= 8/g)")
for g in [2e2, 1e3, 1e4, 1e5]:
    vs = np.geomspace(4.0 / g, 1e-3, 7) if 4.0 / g < 1e-3 else []
    if len(vs) == 0:
        continue
    out, h, n = rim_kernel(g, vs)
    for v in vs:
        x, D = out[v]
        i1 = np.argmin(abs(x - r1))
        win = (x >= r1 - v ** 0.5 / 10 - 1e-15) & (x <= r1 + 1e-15)
        flag = "(v>=8/g)" if v >= 8.0 / g - 1e-15 else "(diag only)"
        print(f"  gamma={g:8.0e}  h={h:.2e} n={n:5d}  v={v:.3e} {flag:11s}  sqrt(v)D(r1,r1)={np.sqrt(v)*D[i1]:.4f}"
              f"  min_window={np.sqrt(v)*D[win].min():.4f} (cells {win.sum()})  mass={np.sum(D*x*h):.6f}")
# convergence check: halve h for one case
g = 1e4
vs = [8.0 / g, 1e-3]
o1, h1, n1 = rim_kernel(g, vs, h_fac=0.02)
o2, h2, n2 = rim_kernel(g, vs, h_fac=0.01)
for v in vs:
    x1, D1 = o1[v]
    x2, D2 = o2[v]
    print(f"  refinement gamma=1e4 v={v:.1e}: sqrt(v)D(r1,r1) = {np.sqrt(v)*D1[np.argmin(abs(x1-r1))]:.5f} (h={h1:.1e}), "
          f"{np.sqrt(v)*D2[np.argmin(abs(x2-r1))]:.5f} (h={h2:.1e})")
print("  reference: free value 1/(r1 sqrt(4 pi v)) * sqrt(v) = %.4f ; reflected value 1/(r1 sqrt(pi v)) * sqrt(v) = %.4f"
      % (1 / (r1 * np.sqrt(4 * np.pi)), 1 / (r1 * np.sqrt(np.pi))))
