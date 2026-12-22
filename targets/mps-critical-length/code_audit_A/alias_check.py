"""Curated by Paata Ivanisvili

Follow-up to transfer_check.py (A): for "gaps growing" the two sides of (3.7) are ~1e-14 and their relative difference was of order 1.
Is this a discretisation error or a failure of (3.7)?  The left side (quadrature on I_L) uses the discrete G_m, whose negative frequencies are not exactly 0:
|f_m| has corners, its coefficients decay like s^-2, and the FFT completion on M points aliases them (error ~ M^-2).  The right side sums over s >= 0 only.
Test: refine M.  If (3.7) holds, |lhs - rhs| -> 0 like M^-2 while rhs is stable;  lhs_plus uses G_m with its (spurious) negative frequencies removed and must agree with rhs at once.
"""
import numpy as np
from dual_check import setup
from transfer_check import parts, sets, j, N

if __name__ == "__main__":
    lam = sets()["gaps growing"]; L, eps = 1.0, .1
    for M in (2**13, 2**14, 2**15, 2**16, 2**17):
        t, dt, phi, psih, A, B = setup(L, 2**13); t = (np.arange(M)+.5)*L/M-L/2; dt = L/M
        y = np.arange(0, 400)/L; ph = psih(y)**2; phi = (ph[0]+2*np.cos(2*np.pi*np.outer(t, y[1:]))@ph[1:])/L                    # phi from its Fourier series on the circle: same window on every grid
        _, bl, f, G = parts(lam, L, eps, M); out = []
        for k, m in ((4, 0), (8, 1), (16, 2), (32, 3)):
            g = G[m]-1; c = np.fft.fft(g); neg = c.copy(); neg[:M//2] = 0; gp = np.fft.ifft(c-neg); w = np.exp(2j*np.pi*lam[k-1]*t)*f[m]*phi*dt
            s = np.arange(0, 600); gs = np.exp(-2j*np.pi*np.outer(s/L, t))@g*dt/L; rhs = np.sum(gs*sum(psih(lam[k-1]-lam[i]+s/L)**2/j[i] for i in bl[m]))
            out.append(f"({k},{m}): |lhs-rhs| {abs(np.sum(w*g)-rhs):.1e}, |lhs_plus-rhs| {abs(np.sum(w*gp)-rhs):.1e}, |rhs| {abs(rhs):.1e}")
        print(f"M=2^{int(np.log2(M))}  "+";  ".join(out), flush=True)
