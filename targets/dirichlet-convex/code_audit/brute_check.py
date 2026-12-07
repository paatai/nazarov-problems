"""Brute-force validation of direct.py on small ellipses: D on a fine 2D midpoint grid by explicit summation over
lattice points; L~ by explicit 2D quadrature of the Bessel formula."""
import numpy as np
from scipy.special import j1
from direct import L_direct, Ltilde

for (A, B) in [(3.37, 3.37), (7.3, 2.1), (12.37, 3.37)]:
    M = int(np.floor(A))
    pts = [(m, n) for m in range(-M, M + 1) for n in range(-int(B) - 1, int(B) + 2)
           if (m / A) ** 2 + (n / B) ** 2 <= 1]
    pts = np.array(pts, dtype=float)
    g = 256
    x = (np.arange(g) + 0.5) / g - 0.5
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    D = np.zeros_like(X1)
    for (m, n) in pts:
        D += np.cos(2 * np.pi * (m * X1 + n * X2))
    Lb = np.abs(D).mean()
    # L~ brute: 2D midpoint on a fine grid
    gg = 2000
    y = (np.arange(gg) + 0.5) / gg - 0.5
    Y1, Y2 = np.meshgrid(y, y, indexing="ij")
    H = np.sqrt((A * Y1) ** 2 + (B * Y2) ** 2)
    Dt = A * B * j1(2 * np.pi * H) / H
    Ltb = np.abs(Dt).mean()
    L, _ = L_direct(A, B, over=16)
    print(f"A={A} B={B} #pts={len(pts)} (pi A B={np.pi*A*B:.1f})  L brute={Lb:.5f}  L fft={L:.5f}   Lt brute={Ltb:.5f}  Lt radial={Ltilde(A,B):.5f}")
