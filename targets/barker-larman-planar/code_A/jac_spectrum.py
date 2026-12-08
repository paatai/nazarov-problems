"""Spectrum of the exact Jacobian of u -> Pi_odd(ell_K) at a stored numerical solution (phase 2, evidence only).

Body: rho(phi) = sum c_m cos(m phi) (stored solution; odd m set to 0). r = r_K(theta) (cw distance), u = r - 1.
Exact Fourier form of the linearisation (Thm A + sigma^{-1} = id - 2 arctan r):
  J[m', m] = delta_{m'm} + FT[ exp(2 i m' arctan r) ](m' - m),   m' = 2 mod 4 (targets), m even (unknowns).
Usage: python jac_spectrum.py coeffs.npy NG Nt1 Nt2 ...   (Nt = max |m'|; unknowns |m| <= 2 Nt)
"""
import sys
import numpy as np

c = np.load(sys.argv[1]).astype(float)
c[1::2] = 0.0
NG = int(sys.argv[2])
Nts = [int(x) for x in sys.argv[3:]]
M = len(c) - 1
mm = np.arange(M + 1)
th = 2 * np.pi * np.arange(NG) / NG


def rho(p):
    return np.cos(np.outer(p, mm)) @ c


def drho(p):
    return -(np.sin(np.outer(p, mm)) * mm) @ c


# r(theta) = tan(theta - a(theta)), a solves rho(a) cos(a - theta) = 1, a in (theta - pi/2, theta)
a = th - np.arccos(1 / c[0])
for _ in range(80):
    g = rho(a) * np.cos(a - th) - 1
    gp = drho(a) * np.cos(a - th) - rho(a) * np.sin(a - th)
    st = g / gp
    a -= st
    if np.max(np.abs(st)) < 1e-15:
        break
r = np.tan(th - a)
b = th + np.arccos(1 / c[0])
for _ in range(80):
    g = rho(b) * np.cos(b - th) - 1
    gp = drho(b) * np.cos(b - th) - rho(b) * np.sin(b - th)
    st = g / gp
    b -= st
    if np.max(np.abs(st)) < 1e-15:
        break
rt = np.tan(b - th)
ell = r + rt
L = np.fft.fft(ell) / NG
odd = [m for m in range(-60, 61) if m % 4 == 2]
print("defect max|ell_m|, m=2 mod 4, |m|<=60:", max(abs(L[m]) for m in odd))
u = r - 1
U = np.fft.fft(u) / NG
wpart = np.real(np.fft.ifft(np.where(np.arange(NG) % 4 == 2, U, 0) * NG))
print("max|w| (R-odd part of u) =", np.max(np.abs(wpart)), " max|u| =", np.max(np.abs(u)))
sgn = np.sign(wpart)

for Nt in Nts:
    Nu = 2 * Nt
    rows = np.array([m for m in range(-Nt, Nt + 1) if m % 4 == 2])
    cols = np.array([m for m in range(-Nu, Nu + 1) if m % 2 == 0])
    J = np.zeros((rows.size, cols.size), complex)
    for i, mp in enumerate(rows):
        E = np.fft.fft(np.exp(2j * mp * np.arctan(r))) / NG
        J[i, :] = E[(mp - cols) % NG]
        J[i, cols == mp] += 1.0
    ev = cols % 4 == 0
    for name, sel in [("full", np.ones(cols.size, bool)), ("v only (R-even cols)", ev), ("w only (R-odd cols)", ~ev)]:
        s = np.linalg.svd(J[:, sel], compute_uv=False)
        print(f"Nt={Nt} {name:22s} rows={rows.size} cols={sel.sum()}  smallest sv: " +
              " ".join(f"{x:.2e}" for x in s[-6:][::-1]) + f"  largest {s[0]:.2f}  #(<1e-2)={np.sum(s<1e-2)}")
    Uf, S, Vh = np.linalg.svd(J)
    lv = Uf[:, -1]
    sv = np.array([np.fft.fft(sgn)[m % NG] / NG for m in rows])
    sv /= np.linalg.norm(sv)
    print(f"   |<left sing. vec of min sv, sign(w) projected>| = {abs(np.vdot(sv, lv)):.4f}")
    offrow = [np.sum(np.abs(J[i, cols != mp])) for i, mp in enumerate(rows)]
    offcol_l1 = [np.sum(np.abs(J[:, j])) - (1 if cols[j] in rows else 0) for j in range(cols.size) if abs(cols[j]) <= Nt]
    print(f"   off-diagonal row l1 norms: max {max(offrow):.2f}; column l1 norms near |m|=Nt: {np.mean(offcol_l1[-8:]):.2f}")
