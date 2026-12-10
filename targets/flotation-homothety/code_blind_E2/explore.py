"""Exploratory (non-rigorous) numerics for R3: Carlson bounds and actual kernel L1 norms.

Evidence only.  Run: nice -n 10 python3 explore.py
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

def sinc(x):
    return np.sinc(np.asarray(x) / np.pi)

def dsinc(x):
    x = np.asarray(x, dtype=float)
    out = np.where(np.abs(x) < 1e-4, -x / 3.0, (x * np.cos(x) - np.sin(x)) / np.where(x == 0, 1, x) ** 2)
    return out

def model_cosh(mu):
    """model 1/y^2 on |y|>=1, cosh extension on [-1,1]: returns (||phi||^2 ||phi'||^2)^(1/4)."""
    A, B = 2.0 / 3.0, 8.0 / 5.0
    ch2 = np.cosh(mu) ** 2
    a = (1 + np.sinh(2 * mu) / (2 * mu)) / ch2
    b = mu ** 2 * (np.sinh(2 * mu) / (2 * mu) - 1) / ch2
    return ((A + a) * (B + b)) ** 0.25

res = minimize_scalar(model_cosh, bounds=(0.05, 5), method="bounded")
print("model: best cosh mu = %.4f, Carlson factor = %.5f; constant ext = %.5f" % (res.x, res.fun, ((2/3+2)*(8/5))**0.25))

def norms_psi2(kappa, beta0, mu, X=4000.0):
    c, s = np.cos(beta0), beta0 / np.sin(beta0)
    m2 = lambda x: c - s * sinc(x)
    psi = lambda x: 1.0 / m2(x) - 1.0 / c
    dpsi = lambda x: s * dsinc(x) / m2(x) ** 2
    p0 = psi(kappa)
    ch2 = np.cosh(mu) ** 2
    a = (1 + np.sinh(2 * mu) / (2 * mu)) / ch2       # int_{-1}^{1} phi^2
    b = mu ** 2 * (np.sinh(2 * mu) / (2 * mu) - 1) / ch2  # int_{-1}^{1} phi'^2
    pts = np.concatenate([kappa * np.geomspace(1, 10 / kappa, 60), np.arange(10, X, 5.0)])
    I = J = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        I += quad(lambda x: psi(x) ** 2, lo, hi, limit=200)[0]
        J += quad(lambda x: dpsi(x) ** 2, lo, hi, limit=200)[0]
    I = 2 * I + p0 ** 2 * kappa * a + 2 * (1.0 / c ** 2) * (0.5 / X)   # crude tail sin^2/x^2 ~ 1/(2x^2)
    J = 2 * J + p0 ** 2 * b / kappa + 2 * (0.5 / X)
    return I, J, (I * J) ** 0.25, p0

def norms_psi0(beta0, X=4000.0):
    c, s = np.cos(beta0), beta0 / np.sin(beta0)
    m0 = lambda x: c + s * sinc(x)
    psi = lambda x: 1.0 / m0(x) - 1.0 / c
    dpsi = lambda x: -s * dsinc(x) / m0(x) ** 2
    pts = np.concatenate([np.linspace(0, 10, 21), np.arange(15, X, 5.0)])
    I = J = 0.0
    for lo, hi in zip(pts[:-1], pts[1:]):
        I += quad(lambda x: psi(x) ** 2, lo, hi, limit=200)[0]
        J += quad(lambda x: dpsi(x) ** 2, lo, hi, limit=200)[0]
    I = 2 * I + 2 * 0.5 / X
    J = 2 * J + 2 * 0.5 / X
    return I, J, (I * J) ** 0.25

kappa = 0.091
for beta0 in [kappa / 16, kappa / 64, 1e-5]:
    for mu in [0.0001, 1.05, res.x]:
        I, J, B2, p0 = norms_psi2(kappa, beta0, mu)
        print("kappa=%.3f beta0=%.3e mu=%.3f: psi2(kappa)=%.3f  ||psi||^2=%.4e ||psi'||^2=%.4e  B2=%.3f  B2*kappa^2=%.4f"
              % (kappa, beta0, mu, p0, I, J, B2, B2 * kappa ** 2))
    I0, J0, B0 = norms_psi0(beta0)
    print("   class 0: ||psi0||^2=%.4f ||psi0'||^2=%.4f B0=%.4f" % (I0, J0, B0))
print("lower bound 1/(1-sinc(kappa)) =", 1 / (1 - np.sinc(kappa / np.pi)), " 6/kappa^2 =", 6 / kappa ** 2)
