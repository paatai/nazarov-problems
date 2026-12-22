"""Curated by Paata Ivanisvili
Lemma 3(b): the integral of p_s V_3^(-(d-s)) over pairs (y,z), modulo dilations, is zero for every s > 1.
On the cylinder (P = e^t, Q = e^-t, R = 2cosh t - 2c) the integral is, up to a positive constant that depends on d,
  I(s) = int_R int_{-1}^1 p_s(t,c) (1-c^2)^((s-3)/2) dc dt        (the dimension d drops out).
Printed: I(s) divided by the integral of the absolute value. Control: the same integral with a wrong power of 1-c^2 is not zero.
"""
import numpy as np
from scipy.integrate import quad
def ps(t, c, s):
    P, Q, R = np.exp(t), np.exp(-t), 2*np.cosh(t)-2*c; k = -(s+1)/2
    # near R = 0 the two singular terms are combined: (Q+R-P)(QR)^k + (P+R-Q)(PR)^k
    return .5*((P+Q-R)*(P*Q)**k+R**(k+1)*(Q**k+P**k)+(P-Q)*R**k*(P**k-Q**k))
def I(s, pw, absval=False):
    f = (lambda x: abs(x)) if absval else (lambda x: x)
    def inner(t):                                  # c = cos(phi), dc (1-c^2)^pw = sin(phi)^(2pw+1) dphi
        g = lambda ph: f(ps(t, np.cos(ph), s))*np.sin(ph)**(2*pw+1)
        a = min(1.0, 5*abs(t)+1e-9); return quad(g, 0, a, limit=400, epsabs=0, epsrel=1e-9)[0]+quad(g, a, np.pi, limit=400, epsabs=0, epsrel=1e-9)[0]
    return 2*sum(quad(inner, u, v, limit=200, epsabs=0, epsrel=1e-8)[0] for u, v in ((0, 1e-3), (1e-3, .05), (.05, .5), (.5, 3), (3, 40)))
import warnings; warnings.filterwarnings('ignore')
for s in (1.5, 2, 2.5, 4, 7.3):
    n = I(s, (s-3)/2, True); print("s=%.1f: I/int|.| = %.1e ; control with the power (s-2)/2: %.3f" % (s, I(s, (s-3)/2)/n, I(s, (s-2)/2)/I(s, (s-2)/2, True)), flush=True)
