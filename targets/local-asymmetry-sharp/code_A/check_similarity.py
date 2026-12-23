# Curated by Paata Ivanisvili
"""Numerical sanity check (evidence only, not part of any proof) of the representation used in constructor_A.md, section 1.

Model: q = 1/8 (constant), phi = J_0(k r), k = sqrt(1/8), F = sum_j c_j N_j J_j(k r) cos(j t) with N_j J_j(k r) = r^j (1 + O(r^2)),
c_j = Taylor coefficients of exp(exp(R z)) (double exponential, as in the examples of Nazarov-Polterovich-Sodin), c_0 = 0.
  u = F/phi,  v = conjugate function (phi^2 grad u = -J grad v),  g = F + i v/phi,
  s = Cauchy transform of (dbar log phi) conj(g)/g on the unit disc,  G = exp(-s) g.
Checks:
 (1) finite-difference residual of dbar g = (dbar log phi) conj(g);
 (2) sup |s| <= sup |grad log phi| ;
 (3) G is holomorphic: Cauchy integral over |z| = 0.8 reproduces G inside (compare with the same test for g itself);
 (4) {|arg G| < pi/3} is contained in {F > 0};
 (5) area fractions of both sets in |z| < 1/4 and in |z| < 1/2.
Run: nice -n 10 python3 check_similarity.py
"""
import numpy as np
from math import factorial, sqrt, pi
from scipy.special import jv, jvp
from scipy.signal import fftconvolve

kap = sqrt(1/8)
JMAX = 60


def taylor_expexp(R, n):
    # Taylor coefficients of exp(exp(R z)) at 0
    a = np.array([R**j/factorial(j) for j in range(n+1)])
    c = np.zeros(n+1)
    c[0] = np.e
    for m in range(1, n+1):
        c[m] = sum(j*a[j]*c[m-j] for j in range(1, m+1))/m
    c[0] = 0.0
    return c


def fields(z, c):
    r = np.maximum(np.abs(z), 1e-12)
    t = np.angle(z)
    phi = jv(0, kap*r)
    dphi = kap*jvp(0, kap*r)
    F = np.zeros_like(r)
    v = np.zeros_like(r)
    for j in range(1, len(c)):
        nj = factorial(j)*(2/kap)**j
        R = nj*jv(j, kap*r)
        dR = nj*kap*jvp(j, kap*r)
        F += c[j]*R*np.cos(j*t)
        # u_j = R/phi, v = w_j sin(j t), j w_j = phi^2 r u_j'
        v += c[j]*(r*(dR*phi-R*dphi))/j*np.sin(j*t)
    g = F+1j*v/phi
    b = 0.5*np.exp(1j*t)*dphi/phi        # dbar log phi
    return F, g, b


def run(R, n=800):
    c = taylor_expexp(R, JMAX)
    h = 2.0/n
    x = -1+h*(np.arange(n)+0.5)
    X, Y = np.meshgrid(x, x)
    Z = X+1j*Y
    ins = np.abs(Z) < 1
    F, g, b = fields(Z, c)
    # (1) residual of the Vekua equation by central differences
    e = 1e-5
    pts = 0.9*np.sqrt(np.random.default_rng(1).random(400))*np.exp(2j*pi*np.random.default_rng(2).random(400))
    gx = (fields(pts+e, c)[1]-fields(pts-e, c)[1])/(2*e)
    gy = (fields(pts+1j*e, c)[1]-fields(pts-1j*e, c)[1])/(2*e)
    _, g0, b0 = fields(pts, c)
    res = np.max(np.abs((gx+1j*gy)/2-b0*np.conj(g0))/(np.abs(gx)+np.abs(gy)+1e-30))
    # s = Cauchy transform
    b1 = np.where(ins, b*np.conj(g)/np.where(g == 0, 1, g), 0)
    k = np.arange(-n+1, n)*h
    KX, KY = np.meshgrid(k, k)
    W = KX+1j*KY
    ker = np.where(W == 0, 0, 1/(pi*np.where(W == 0, 1, W)))*h*h
    s = fftconvolve(b1, ker, mode='valid') if False else fftconvolve(b1, ker)[n-1:2*n-1, n-1:2*n-1]
    G = np.exp(-s)*g
    A = 2*np.max(np.abs(b[ins]))
    # (3) holomorphy test through the Cauchy integral over |z| = 0.8 (bilinear interpolation of grid values)
    from scipy.interpolate import RectBivariateSpline
    def interp(H):
        a = RectBivariateSpline(x, x, H.real)
        d = RectBivariateSpline(x, x, H.imag)
        return lambda w: a(w.imag, w.real, grid=False)+1j*d(w.imag, w.real, grid=False)
    th = 2*pi*np.arange(4000)/4000
    circ = 0.8*np.exp(1j*th)
    test = 0.6*np.sqrt(np.random.default_rng(3).random(300))*np.exp(2j*pi*np.random.default_rng(4).random(300))
    out = {}
    for name, H in (('g', g), ('G', G)):
        # test the smaller function H/exp(exp(R z)) is not possible; use relative error in sup norm on |z|<=0.6
        I = interp(H)
        val = I(circ)
        rec = np.array([np.mean(val*circ/(circ-w)) for w in test])
        out[name] = np.max(np.abs(rec-I(test)))/np.max(np.abs(I(test)))
    sec = (np.abs(np.angle(G)) < pi/3)
    bad = np.sum(sec & (F <= 0) & (np.abs(Z) < 0.95))
    fr = {}
    for rr in (0.25, 0.5, 1.0):
        d = np.abs(Z) < rr
        fr[rr] = (np.mean(F[d] > 0), np.mean(sec[d]))
    print(f"R={R}: Vekua residual {res:.1e}; sup|s|={np.max(np.abs(s[ins])):.4f} <= A={A:.4f}; "
          f"Cauchy test error: g {out['g']:.1e}, G {out['G']:.1e}; violations of inclusion: {bad}; "
          + "; ".join(f"|z|<{k_}: P(F>0)={v_[0]:.3f}, P(sector)={v_[1]:.3f}" for k_, v_ in fr.items()))


if __name__ == '__main__':
    for R in (1.0, 2.0, 3.0):
        run(R)
