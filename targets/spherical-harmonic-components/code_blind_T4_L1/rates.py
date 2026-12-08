import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
# Phi(theta) = int_theta^{pi/6} sqrt(1/(4 sin^2 t) - 1) dt  (decay rate of P_n^{n/2} in the polar cap, per unit nu)
def Phi(th):
    return quad(lambda t: np.sqrt(max(1/(4*np.sin(t)**2)-1,0)), th, np.pi/6, limit=200)[0]
ths = brentq(lambda th: Phi(th)-np.log(2), 1e-3, np.pi/6-1e-9)
print("theta_* (Phi=log2):", ths, "rad =", np.degrees(ths), "deg")
for th in [0.05,0.1,0.15,0.2,0.25,0.3,0.4,0.5]:
    print(th, Phi(th), -np.log(np.sin(th)))
# cap gain for kappa = 1/(4s)
def gain(kappa, thstar):
    a = np.arcsin(kappa)
    if a >= thstar: return 0.0
    I = quad(lambda t: np.sqrt(max(1-kappa**2/np.sin(t)**2,0)), a, thstar, limit=200)[0]
    return 2*kappa/np.pi*I
for s in range(1,12):
    print("s=",s,"kappa=",1/(4*s),"gain c=",gain(1/(4*s),ths))
# unrestricted kappa
from scipy.optimize import minimize_scalar
r = minimize_scalar(lambda k: -gain(k,ths), bounds=(1e-4, np.sin(ths)), method='bounded')
print("best kappa", r.x, "gain", -r.fun)
