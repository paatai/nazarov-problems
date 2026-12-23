# Curated by Paata Ivanisvili
"""Test of the formula C(nu)(x(v)) = -pi g(x(v)) H'(v) (audit, Section 3.3) for a positive density that is NOT a solution,
g(x) = (1+0.6x)(1-x^2)^{1/2} + 0.3 on [-1,1] (+ a second band), by computing Phi along lines y = const -> 0. Evidence only."""
import numpy as np
xs, wq = np.polynomial.legendre.leggauss(4000)
def bands(): return [(-1.0, 1.0, lambda x: (1 + .6 * x) * np.sqrt(1 - x * x) + .3), (1.7, 2.5, lambda x: .5 + 0 * x)]
T, W = [], []
for a, b, g in bands():
    t = (a + b) / 2 + (b - a) / 2 * xs; T.append(t); W.append(wq * (b - a) / 2 * g((2 * t - a - b) / (b - a)) if a == -1.0 else wq * (b - a) / 2 * g(t))
T, W = np.concatenate(T), np.concatenate(W)
def dens(x): return (1 + .6 * x) * np.sqrt(1 - x * x) + .3
def Phi(z): return np.sum(W * np.log(z - T))
def f(z): return np.sum(W / (z - T))
y = 2e-3
for x0 in (-.6, -.1, .35, .7):
    h = .01
    p, q = Phi(x0 + h + 1j * y), Phi(x0 - h + 1j * y)
    slope = (p.real - q.real) / (p.imag - q.imag)                # dH/dv along the boundary curve
    print(f"x={x0:5.2f}  C(nu)={f(x0+1j*y).real:9.5f}   -pi g H'={-np.pi*dens(x0)*slope:9.5f}")
