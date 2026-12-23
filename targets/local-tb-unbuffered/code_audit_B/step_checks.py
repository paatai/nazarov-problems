"""Curated by Paata Ivanisvili

One step of T_0 with a genuine convolution kernel (Sections 4.2 and 5.2), d = 1 and d = 2: steps (R) and (E).
Checks T_k 1 = c, T_k* 1 = 0 and T_k*(cos) = 1/2 in the core, the errors O(G 2^(m-n)) in (B3), the dead part, and the size of an intermediate cube.
"""
import numpy as np
from scipy.signal import fftconvolve

def bump(x): return np.where(np.abs(x) < 1, np.exp(-1/np.maximum(1-x**2, 1e-12)), 0.0)

def phi1(M, dim):
    """phi = phi_0 * (uniform measure on {tau e_1, |tau| <= 1/2}) sampled with M points per unit length; supp phi_0 in B(0,1/2)"""
    r = np.arange(-M, M+1)/M
    if dim == 1: f = bump(2*r)
    else: X, Y = np.meshgrid(r, r, indexing='ij'); f = bump(2*np.hypot(X, Y))
    k = np.ones(M+1); k[0] = k[-1] = .5; k = k/k.sum(); k = k if dim == 1 else k[:, None]            # trapezoidal rule on [-1/2,1/2]
    f = fftconvolve(f, k, mode='same'); return f/f.sum()

for dim, m, n in ((1, 7, 13), (1, 7, 16), (2, 4, 8), (2, 4, 9)):
    M = 2**(n-m); size = 2**n; ph = phi1(M, dim); rng = np.random.default_rng(5)                       # P = [0,1)^dim, scale 2^-m, children of side 2^-n = one grid cell of the coarse grid
    sub = 1                                                                                           # functions are constant on children; the kernel is sampled at centres
    x = (np.arange(size)+.5)/size; eta = 2.0**(2-m); dist = np.minimum(x, 1-x); z1 = np.clip((dist-eta/4)/(eta/2), 0, 1); z1 = z1*z1*(3-2*z1)
    zeta = z1 if dim == 1 else np.outer(z1, z1); cos = np.cos(2*np.pi*2**m*x); cos = cos if dim == 1 else np.repeat(cos[:, None], size, 1)
    conv = lambda f: fftconvolve(f, ph, mode='same')
    TR = lambda f: zeta*conv(zeta*f); TE = lambda f: zeta*cos*conv(zeta*f); TEs = lambda f: zeta*conv(zeta*cos*f)
    core = (dist > 1.5*eta) if dim == 1 else np.minimum.outer(dist, dist) > 1.5*eta; one = np.ones_like(zeta)
    print(f"d={dim} m={m} n={n}: R: |T1-1| {abs(TR(one)-1)[core].max():.0e};  E: |T1-cos| {abs(TE(one)-cos)[core].max():.0e}, |T*1| {abs(TEs(one))[core].max():.0e}, |T*cos-1/2| {abs(TEs(cos)-.5)[core].max():.0e};",
          f"mean of cos over P {abs(cos.mean()):.0e}; law of z: mean square {np.mean(cos**2):.4f}; dead part {1-core.mean():.3f} (eta={eta:.3f})", end="; ")
    # a rough function with mean zero on cubes of side 2^-(n-3): error O(G 2^(m-n+3))
    L = 8; f = rng.normal(size=zeta.shape); g = f.reshape((size//L, L) if dim == 1 else (size//L, L, size//L, L)); mean = g.mean(axis=1 if dim == 1 else (1, 3), keepdims=True); f = (g-mean).reshape(zeta.shape)
    print(f"mean-zero part: |T f|/(sup|f| 2^(m-n')) {abs(TR(f)).max()/abs(f).max()/2.0**(m-n+3):.2f}", end="; ")
    q = np.zeros_like(zeta); s = max(1, M//4); c = size//2; q[(slice(c, c+s),)*dim] = 1
    print(f"intermediate cube 2^-n < l(Q) < 2^-m: sup|T 1_Q| {abs(TR(q)).max():.3f}")
