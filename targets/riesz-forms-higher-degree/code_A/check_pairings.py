"""Curated by Paata Ivanisvili
Direct quadrature (no Gamma functions) for the degree-three object built from a dual certificate Phi_c of constructor_A2.md (riesz-null-forms-integer).
k_l(h) = int_S P_l(w.e) Phi_c(e^h, e^-h, 2cosh h - 2 w.e) dsigma(w), l = 0, 1.   Up to one common positive factor:
  E|R_{eps,R} mu(0)|^2 = int_{-T}^{T} (T-|h|) k_1(h) dh,  T = log(R/eps)          (must stay bounded, because int k_1 = 0),
  E|theta(lam r)-theta(r)|^2 = int int b(u) b(u') k_0(u-u') du du', b(u) = e^{su}(lam^-s 1_{u<log lam} - 1_{u<0})   (must be > 0; independent of r).
The last line for each pair describes the l = 0 multiplier psi_0^(tau) = int k_0(h) cos(tau h) dh: position of its maximum and its size at larger tau.
"""
import json, itertools, os
import numpy as np
from fractions import Fraction as F
here = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(here, '../../riesz-null-forms-integer/code_A2/certificates_dual.json')))
x, wx = np.polynomial.legendre.leggauss(900)
for cert in C:
    s, d = int(cert['s']), int(cert['d']); de = d-s; terms = []
    for t, k in cert['kappa'].items():
        idx = tuple(int(v) for v in t.split(',')); eps = 0.5 if len(set(idx)) == 3 else 1.0
        for i in set(itertools.permutations(idx)): terms.append((float(F(k))*eps, [de/3-j for j in i]))       # exponents a_j = delta/3 - i_j (sh = 0)
    amax = max(max(a) for _, a in terms); assert cert.get('sh', 0) == 0 and min(min(a) for _, a in terms) > 0 and amax < de/2
    def k01(h):
        base = (2*np.cosh(h)-2*x); lw = (d-3)/2*np.log1p(-x*x); v = np.zeros_like(x)
        for c, (a1, a2, a3) in terms: v += c*np.exp((a2-a1)*h-a3*np.log(base)+lw)
        return float(np.sum(wx*v)), float(np.sum(wx*x*v))
    hmax = 40/(de-2*amax); h = np.concatenate([np.linspace(0, .6, 601), np.linspace(.6, 2.5, 401)[1:], np.linspace(2.5, max(hmax, 3), 301)[1:]])
    K = np.array([k01(z) for z in h]); k0, k1 = K[:, 0], K[:, 1]; nrm = 2*np.trapezoid(np.abs(k1), h)
    I1 = 2*np.trapezoid(k1, h)/nrm; M1 = -2*np.trapezoid(h*k1, h)/nrm
    er = [2*np.trapezoid(np.where(h < T, (T-h)*k1, 0), h)/nrm for T in (2, 5, 10, 20, 40)]
    def osc(lam):
        u = np.linspace(-30/s, np.log(lam), 1601); du = u[1]-u[0]; b = np.exp(s*u)*(lam**-s-(u < 0)); kk = np.interp(np.arange(len(u))*du, h, k0)
        cor = np.correlate(b, b, 'full')[len(b)-1:]*du; return (2*np.sum(cor*kk)-cor[0]*kk[0])*du/nrm
    print("s=%d d=%d: int k_1 / int |k_1| = %.1e ; E|R|^2 (normalised) for T=2,5,10,20,40: %s ; limit -int|h|k_1 = %.4f ; E|theta(lam r)-theta(r)|^2 (same normalisation) lam=1.1,1.5,2: %s" %
          (s, d, I1, ["%.4f" % e for e in er], M1, ["%.3e" % osc(l) for l in (1.1, 1.5, 2.0)]), flush=True)
    tau = np.linspace(0, 40, 801); ps0 = np.array([2*np.trapezoid(k0*np.cos(z*h), h) for z in tau]); i = int(np.argmax(ps0))
    print("   psi_0^ : minimum on [0,40] relative to maximum %.1e, maximum at tau = %.2f, relative size at tau = 0, 20, 30: %.3f, %.3f, %.4f" % (ps0.min()/ps0[i], tau[i], ps0[0]/ps0[i], ps0[400]/ps0[i], ps0[600]/ps0[i]), flush=True)
