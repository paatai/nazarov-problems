# Curated by Paata Ivanisvili
# Section 11 of the D2 text: (i) the bounds (11.3) for e = E'/E on the crest with variable slope; (ii) a full picture with moderate constants:
# F_lambda = A + e^lambda B_+ + e^{-lambda} B_-, ascending curve from the zero a along the crest, saddle and separatrices at the fork,
# and the tuning of lambda such that the inner separatrix of the saddle ends at a while the outer one ends at a zero b, |b-a| >= R.
import numpy as np, sys
from scipy.special import wofz
from scipy.optimize import brentq

r_ = 2**(-0.1)
def Phi(z):
    """Phi_1 for complex z: erfc(-z/sqrt2)/2, stable through the Faddeeva function"""
    z = np.asarray(z, dtype=complex); t = -z/np.sqrt(2)
    a = 0.5*np.exp(-t*t)*wofz(1j*t); b = 1-0.5*np.exp(-t*t)*wofz(-1j*t)
    return np.where(t.real >= 0, a, b)

class Crest:
    def __init__(s, S, R, g, K0, K1, l0):
        s.S, s.R, s.g, s.K0, s.K1, s.l0 = S, R, g, K0, K1, l0
        s.g0 = S*r_; s.g2 = S/r_; s.l = R+2*S; s.p = s.l-S; s.L = s.l+S
        s.v = np.linspace(S-3*s.g2, s.l+S, int((s.l+3*s.g2)*60)|1); s.dv = s.v[1]-s.v[0]
        dphi = np.interp(s.v, [S-3*s.g2, K1, K1+2*S, s.l-K0-2*S, s.l-K0, s.l+S], [S, S, g, g, S, S])
        ph = np.concatenate([[0], np.cumsum((dphi[1:]+dphi[:-1])/2)*s.dv]); s.ph = ph-np.interp(0, s.v, ph)
        s.D = np.interp(s.l, s.v, s.ph); s.wt = np.ones_like(s.v); s.wt[1:-1:2] = 4; s.wt[2:-1:2] = 2; s.wt *= s.dv/3
    def E(s, z):
        """log-scaled: returns (E'/E, log E) at the complex point z"""
        q = -0.5*(s.v-z)**2+s.ph; m = q.real.max(); w = s.wt*np.exp(q-m); I = w.sum()
        return ((s.v-z)*w).sum()/I, np.log(I)+m-0.5*np.log(2*np.pi)
    def field(s, z, lam):
        """grad U_F at z, F = A(1+h), h=(e^lam B_+ + e^-lam B_-)/A, everything through logarithmic derivatives"""
        S, L = s.S, s.L; e, lE = s.E(z)
        lA = -s.D+np.log(z/s.p)+z*z/2+lE; dA = 1/z+z+e; tot = 1.0+0j; dtot = dA
        for sg in (1, -1):
            w = -1j*sg*(z-L)                         # coordinate of the child
            br = Phi(s.l0-w)-Phi(-3*S-w); dbr = (np.exp(-0.5*(-3*S-w)**2)-np.exp(-0.5*(s.l0-w)**2))/np.sqrt(2*np.pi)
            lB = 3.5*S*S-2j*sg*S*s.g0+w*w/2+s.g0*w+z*L-L*L/2+np.log(br)
            dB = (w+s.g0+dbr/br)*(-1j*sg)+L
            f = np.exp(lB-lA+sg*lam); tot = tot+f; dtot = dtot+f*dB
        return np.conj(dtot/tot)-z

if __name__ == "__main__":
    # (i)
    for S, R in ((3.0, 2000.0), (5.0, 1000.0)):
        c = Crest(S, R, R**(-0.6), 100*S if 100*S < R/3 else R/4, 60*S, 3*S)
        xs = np.linspace(0, c.p, 1500); ev = np.array([c.E(x+0j)[0].real for x in xs]); cS = S/8*np.exp(-S*S/2)
        low = c.g+cS*np.exp(-0.5*(c.l-c.K0+1-xs)**2)*(xs <= c.l-c.K0)
        A = (xs >= c.l-c.K0) | (xs <= c.K1/2)
        d = np.diff(ev)/(xs[1]-xs[0])
        print("S", S, "R", R, "min(e-lower bound) %.2e" % (ev-low).min(), "min e/g %.4f" % (ev/c.g).min(), "min e on steep parts / S %.3f" % (ev[A]/S).min(), "max e/S %.3f" % (ev/S).max(), "range of e' %.3f %.3f" % (d.min(), d.max()))
