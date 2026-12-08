"""Phase 2, evidence only: the fold-free linear problem of Prop 10, in H^k weights.

DF restricted to ker Dc (unknowns tangent to {v(x0)=0}, i.e. the v = w g parametrisation) and projected onto
H_2 = {f : (d^{-1}f)(x0) = 0 = f(x0)} (the targets of the G-form, Q = w^2 G).  Compared with DF on all unknowns.
Matrix of DF as in jac_spectrum2.py.  Usage: python jac_foldfree.py coeffs.npy NG k Nt1 Nt2 ...
"""
import sys
import numpy as np
from scipy.linalg import null_space

c = np.load(sys.argv[1]).astype(float)
c[1::2] = 0.0
NG = int(sys.argv[2])
kw = float(sys.argv[3])
Nts = [int(x) for x in sys.argv[4:]]
mm = np.arange(len(c))
th = 2 * np.pi * np.arange(NG) / NG
rho = lambda p: np.cos(np.outer(p, mm)) @ c
drho = lambda p: -(np.sin(np.outer(p, mm)) * mm) @ c
a = th - np.arccos(1 / c[0])
for _ in range(80):
    g = rho(a) * np.cos(a - th) - 1
    gp = drho(a) * np.cos(a - th) - rho(a) * np.sin(a - th)
    st = g / gp
    a -= st
    if np.max(np.abs(st)) < 1e-15:
        break
r = np.tan(th - a)
U = np.fft.fft(r - 1) / NG
k_all = np.fft.fftfreq(NG, 1.0 / NG).astype(int)
Wc = np.where(k_all % 4 == 2, U, 0)
Vc = np.where(k_all % 4 == 0, U, 0)
ev = lambda C, x, d=0: np.real(np.sum((1j * k_all) ** d * C * np.exp(1j * k_all * x)))
wg = np.real(np.fft.ifft(Wc * NG))
i0 = np.where((wg[:-1] < 0) & (wg[1:] >= 0))[0][0]
x0 = th[i0]
for _ in range(30):
    x0 -= ev(Wc, x0) / ev(Wc, x0, 1)
ratio = ev(Vc, x0, 1) / ev(Wc, x0, 1)
print(f"# {sys.argv[1]}  k={kw}  x0={x0:.6f}  v'(x0)/w'(x0)={ratio:.5f}")

for Nt in Nts:
    rows = np.array([m for m in range(-Nt, Nt + 1) if m % 4 == 2])
    cols = np.array([m for m in range(-2 * Nt, 2 * Nt + 1) if m % 2 == 0])
    J = np.zeros((rows.size, cols.size), complex)
    for i, mp in enumerate(rows):
        E = np.fft.fft(np.exp(2j * mp * np.arctan(r))) / NG
        J[i, :] = E[(mp - cols) % NG]
        J[i, cols == mp] += 1.0
    wr = (1.0 + np.abs(rows)) ** kw
    wc = (1.0 + np.abs(cols)) ** kw
    Jw = J * wr[:, None] / wc[None, :]
    s_full = np.linalg.svd(Jw, compute_uv=False)
    dc = (np.where(cols % 4 == 0, 1.0, -ratio) * np.exp(1j * cols * x0)) / wc
    Qu = null_space(dc[None, :])
    a1 = np.exp(1j * rows * x0) / wr
    a2 = np.exp(1j * rows * x0) / (1j * rows * wr)
    Qt = null_space(np.vstack([a1, a2]))
    Mff = Qt.conj().T @ Jw @ Qu
    s_ff = np.linalg.svd(Mff, compute_uv=False)
    print(f"Nt={Nt:5d}  DF all unknowns -> all targets: smallest {s_full[-1]:.3e} {s_full[-2]:.3e} {s_full[-3]:.3e}"
          f"  | ker Dc -> H_2: smallest {s_ff[-1]:.3e} {s_ff[-2]:.3e} {s_ff[-3]:.3e}  largest {s_ff[0]:.2f}", flush=True)
