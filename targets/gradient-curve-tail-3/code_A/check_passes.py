# Curated by Paata Ivanisvili
# Numerical illustration (evidence only, not part of the proof) of Lemma 8 of constructor_A_sharp.md.
# Model: r(z) = z + c((z-3i)/2)^q: for c = 0 the real axis is a ridge (r(x) = conj(x) on it).
# The solutions of r(z) = conj(z) near [-1,1] should sit at the sign changes of Re(c h(x)), h(x) = ((x-3i)/2)^q,
# and the total number of solutions is <= 5q-5 (Khavinson-Neumann).
import numpy as np


def newton(q, c, z):
    for _ in range(80):
        h = ((z - 3j) / 2) ** q
        dh = q / 2 * ((z - 3j) / 2) ** (q - 1)
        F = z + c * h - np.conj(z)
        a = 1 + c * dh                       # dF = a dz - d(conj z)
        det = np.abs(a) ** 2 - 1
        det = np.where(np.abs(det) < 1e-14, 1e-14, det)
        dz = (np.conj(a) * F + np.conj(F)) / det
        step = np.minimum(1.0, 0.3 / np.maximum(np.abs(dz), 1e-300))
        z = z - step * dz
    res = np.abs(z + c * ((z - 3j) / 2) ** q - np.conj(z))
    return z[(res < 1e-10) & np.isfinite(z.real) & np.isfinite(z.imag)]


def uniq(z, tol=1e-6):
    out = []
    for w in z:
        if all(abs(w - v) > tol for v in out):
            out.append(w)
    return np.array(out)


for q in (8, 16, 24):
    c = 1e-3 * 2.0 ** (-q / 2)
    x = np.linspace(-1, 1, 200001)
    s = np.sign((c * ((x - 3j) / 2) ** q).real)
    changes = int(np.sum(s[1:] != s[:-1]))
    X, Y = np.meshgrid(np.linspace(-1.05, 1.05, 400), np.linspace(-0.05, 0.05, 11))
    near = uniq(newton(q, c, (X + 1j * Y).ravel()))
    near = near[(np.abs(near.real) <= 1) & (np.abs(near.imag) < 0.05)]
    G = np.linspace(-9, 9, 121)
    X, Y = np.meshgrid(G, G)
    allz = uniq(np.concatenate([near, newton(q, c, (X + 1j * Y).ravel())]))
    print("q=%2d: sign changes on [-1,1]: %d, solutions near [-1,1]: %d, solutions found in all: %d, bound 5q-5 = %d"
          % (q, changes, near.size, allz.size, 5 * q - 5), flush=True)
