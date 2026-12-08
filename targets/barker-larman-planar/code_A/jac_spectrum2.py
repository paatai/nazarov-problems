"""Phase 2, evidence only: spectrum of the exact linearisation and of the fold-resolved (augmented) system.

J[m', m] = delta_{m'm} + FT[exp(2 i m' arctan r)](m' - m), targets m' = 2 mod 4 (|m'| <= Nt), unknowns m even (|m| <= 2Nt).
Augmented system (fold resolved):  (h, mu) -> ( DF h - mu e ,  Dc h ),  e = sin 2(theta - x0),
  c(u) = v_u(x0(u)) with x0(u) the zero of w_u near x0;  Dc h = v_h(x0) - (v_u'(x0)/w_u'(x0)) w_h(x0).
Norms: weights (1+|m|)^k on unknowns and targets (k = 0: L^2, k = 1: H^1).
Usage: python jac_spectrum2.py coeffs.npy NG k Nt1 Nt2 ...
"""
import sys
import numpy as np

c = np.load(sys.argv[1]).astype(float)
c[1::2] = 0.0
NG = int(sys.argv[2])
kw = float(sys.argv[3])
Nts = [int(x) for x in sys.argv[4:]]
M = len(c) - 1
mm = np.arange(M + 1)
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
u = r - 1
U = np.fft.fft(u) / NG
k_all = np.fft.fftfreq(NG, 1.0 / NG).astype(int)
Wc = np.where(k_all % 4 == 2, U, 0)
Vc = np.where(k_all % 4 == 0, U, 0)
wfun = lambda x: np.real(np.sum(Wc * np.exp(1j * k_all * x)))
dwfun = lambda x: np.real(np.sum(1j * k_all * Wc * np.exp(1j * k_all * x)))
vfun = lambda x: np.real(np.sum(Vc * np.exp(1j * k_all * x)))
dvfun = lambda x: np.real(np.sum(1j * k_all * Vc * np.exp(1j * k_all * x)))
wg = np.real(np.fft.ifft(Wc * NG))
i0 = np.where((wg[:-1] < 0) & (wg[1:] >= 0))[0][0]
x0 = th[i0]
for _ in range(30):
    x0 -= wfun(x0) / dwfun(x0)
print(f"# file {sys.argv[1]}: max|w| = {np.max(np.abs(wg)):.4f}, crossing x0 = {x0:.10f}, w(x0) = {wfun(x0):.1e}, "
      f"v(x0) = {vfun(x0):.3e}, w'(x0) = {dwfun(x0):.4f}, v'(x0) = {dvfun(x0):.3e}, weight k = {kw}")
sgn = np.sign(wg)
S = np.fft.fft(sgn) / NG

for Nt in Nts:
    Nu = 2 * Nt
    rows = np.array([m for m in range(-Nt, Nt + 1) if m % 4 == 2])
    cols = np.array([m for m in range(-Nu, Nu + 1) if m % 2 == 0])
    J = np.zeros((rows.size, cols.size), complex)
    for i, mp in enumerate(rows):
        E = np.fft.fft(np.exp(2j * mp * np.arctan(r))) / NG
        J[i, :] = E[(mp - cols) % NG]
        J[i, cols == mp] += 1.0
    wr = (1.0 + np.abs(rows)) ** kw
    wc = (1.0 + np.abs(cols)) ** kw
    Jw = (J * wr[:, None]) / wc[None, :]
    sv = np.linalg.svd(Jw, compute_uv=False)
    # augmented system
    ecol = np.zeros(rows.size, complex)
    for i, mp in enumerate(rows):
        if mp == 2:
            ecol[i] = np.exp(-2j * x0) / 2j
        if mp == -2:
            ecol[i] = -np.exp(2j * x0) / 2j
    ratio = dvfun(x0) / dwfun(x0)
    drow = np.where(cols % 4 == 0, 1.0, -ratio) * np.exp(1j * cols * x0)
    A = np.zeros((rows.size + 1, cols.size + 1), complex)
    A[:rows.size, :cols.size] = Jw
    A[:rows.size, cols.size] = -ecol * wr
    A[rows.size, :cols.size] = drow / wc
    sa = np.linalg.svd(A, compute_uv=False)
    sgn_proj = np.array([S[m % NG] for m in rows]) / wr
    sgn_proj /= np.linalg.norm(sgn_proj)
    resid = np.linalg.norm(Jw.conj().T @ sgn_proj)
    print(f"Nt={Nt:5d}  DF: s1={sv[-1]:.3e} s2={sv[-2]:.3e} s3={sv[-3]:.3e}  |DF^* sign(w)|/|sign(w)| = {resid:.3e}"
          f"   augmented: s1={sa[-1]:.3e} s2={sa[-2]:.3e}  largest {sa[0]:.2f}", flush=True)
