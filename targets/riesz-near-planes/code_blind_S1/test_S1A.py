# Curated by Paata Ivanisvili
# Check of S1-A for s=2, M=2, f = indicator of the disc of radius R, p = 1-exp(-R^2/2) = 1/2.
import numpy as np
from math import gamma, pi, log, sqrt
R = sqrt(2*log(2)); p = 0.5; s = 2; c = 1/(2**1.5*gamma(1.5))
rng = np.random.default_rng(3)
# left side by Monte Carlo from the antisymmetrized formula (1.1)
n = 4_000_000; tot = []
for rep in range(5):
    def disc(n):
        r = R*np.sqrt(rng.random(n)); a = 2*pi*rng.random(n); return np.stack([r*np.cos(a), r*np.sin(a)])
    x, y = disc(n), disc(n); area = pi*R*R
    fx, fy = np.exp(-(x**2).sum(0)/2), np.exp(-(y**2).sum(0)/2)
    d = x-y; D = np.sqrt((d**2).sum(0))
    same = 2*0.5*(2*pi)**-2*area**2*np.mean(((x*fx-y*fy)*d).sum(0)/D**3)
    r2x, r2y = (x**2).sum(0), (y**2).sum(0)
    diff = 0.5*2*(2*pi)**-2*area**2*np.mean((r2x*fx+r2y*fy)/(r2x+r2y)**1.5)
    tot.append((same, diff))
tot = np.array(tot); print("LHS/c  same, diff, sum:", tot.mean(0)/c, tot.sum(1).mean()/c, "+-", tot.sum(1).std()/c/sqrt(5))
# right side
gx, gw = np.polynomial.legendre.leggauss(400)
r = R*(gx+1)/2; wr = gw*R/2
th = pi*(np.arange(4000)+0.5)/4000
def J(tau):   # E f(N) N.grad P_tau f(N); radial derivative of P_tau f = -(R/tau) e^{-(r^2+R^2)/2tau} I_1(rR/tau)
    ex = np.exp(-(r[:, None]**2+R*R-2*r[:, None]*R*np.cos(th)[None])/(2*tau))
    dP = -(R/tau)*(ex*np.cos(th)[None]).mean(1)
    return np.sum(wr*r*r*np.exp(-r*r/2)*dP)
def Emu(tau): return np.sum(wr*r*np.exp(-r*r/2)*(r*r/tau)*np.exp(-r*r/(2*tau)))/p
rho = lambda tau: (1-np.exp(-R*R/(2*tau)))/p
u, wu = np.polynomial.legendre.leggauss(300); lo, hi = log(1e-5), log(1e7)
U = (hi-lo)/2*u+(hi+lo)/2; W = wu*(hi-lo)/2; T = np.exp(U)
A = -(1/p)*sum(w*t**0.5*J(t) for w, t in zip(W, T)); B = (1-p)*sum(w*t**0.5*Emu(t)*rho(t) for w, t in zip(W, T))
A += -(1/p)*2*1e-5**0.5*J(1e-5)     # tail 0<tau<1e-5, J bounded
print("RHS    same, diff, sum:", A, B, A+B)
