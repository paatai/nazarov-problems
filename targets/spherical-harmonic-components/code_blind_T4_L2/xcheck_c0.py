"""Independent (scipy) cross-check of theta_1, sigma_1 and c_0(1/28)."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
sig = lambda u: np.sqrt(max(0.0, 1/(4*np.sin(u)**2) - 1))
S = lambda th: quad(sig, th, np.pi/6, limit=200, epsabs=1e-14, epsrel=1e-14)[0]
th1 = brentq(lambda th: S(th) - np.log(2), 0.05, 0.2, xtol=1e-15)
mu = 1/28
I0 = quad(lambda th: np.sqrt(max(0.0, 1 - mu**2/np.sin(th)**2)), np.arcsin(mu), th1, limit=200, epsabs=1e-14)[0]
print("theta_1 =", repr(th1), " sigma_1 =", repr(sig(th1)))
print("I(0) =", repr(I0), " c0(1/28) = I(0)/(14 pi) =", repr(I0/(14*np.pi)), " 1/4 + c0 =", repr(0.25 + I0/(14*np.pi)))
