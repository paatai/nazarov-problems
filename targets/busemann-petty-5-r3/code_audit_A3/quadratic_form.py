# Curated by Paata Ivanisvili
# Audit of constructor_A3.md: E_{nu°} w - E_nu w for smooth bodies of revolution in R^n near the ball, against the quadratic form sum (1+m_k)(L_k-2n)|phi_k|^2 (floating point).
import numpy as np
from scipy.special import roots_gegenbauer, eval_gegenbauer, roots_chebyt
def lam(n, k):
    v = 1.
    for j in range(1, k//2 + 1): v *= -(2*j - 1)/(n + 2*j - 3)
    return v
class Body:
    def __init__(s, n, coef, M=600):
        s.n, s.coef = n, coef; al = (n - 2)/2; x, w = roots_gegenbauer(M, al) ; s.x, s.W = x, w/w.sum(); s.al = al               # weight (1-x^2)^((n-3)/2)
        z, g = (roots_chebyt(400) if n == 3 else roots_gegenbauer(400, (n - 3)/2)); s.z, s.g = z, g/g.sum()                     # weight (1-z^2)^((n-4)/2) on S^(n-2)
    def phi(s, x): return sum(c*eval_gegenbauer(k, s.al, x)/eval_gegenbauer(k, s.al, 1.) for k, c in s.coef.items())
    def dphi(s, x): return sum(c*2*s.al*eval_gegenbauer(k - 1, s.al + 1, x)/eval_gegenbauer(k, s.al, 1.) for k, c in s.coef.items())  # d/dx
    def pb(s, b): return -np.sin(b)*s.dphi(np.cos(b))                                                                           # d/d beta
    def logh(s, g):
        b = g.copy()
        for _ in range(400):
            nb = g + np.arctan(s.pb(b))
            if np.abs(nb - b).max() < 1e-15: break
            b = nb
        return s.phi(np.cos(b)) + np.log(np.cos(b - g))
    def w(s, g): return s.logh(g) + np.log(np.exp((s.n - 1)*s.phi(np.sin(g)[:, None]*s.z[None, :]))@s.g)
    def diff(s):
        n = s.n; b = np.arccos(s.x); lh = s.logh(b); wo = np.exp(-n*lh)*s.W; E0 = np.sum(wo*s.w(b))/wo.sum()
        g = b - np.arctan(s.pb(b)); wn = np.exp(n*s.phi(s.x))*s.W; return E0 - np.sum(wn*s.w(g))/wn.sum()
    def form(s):
        n = s.n; return sum((1 + (n - 1)*lam(n, k))*(k*(k + n - 2) - 2*n)*np.sum(s.W*(c*eval_gegenbauer(k, s.al, s.x)/eval_gegenbauer(k, s.al, 1.))**2) for k, c in s.coef.items())
if __name__ == "__main__":
  for n in (3, 4, 5, 7, 12):
      for coef in ({4: 1.}, {6: 1.}, {8: 1.}, {4: .5, 6: -1., 10: .3}):
          out = []
          for a in (3e-3, 1e-3, 3e-4):
              B = Body(n, {k: a*c for k, c in coef.items()}); out.append(B.diff()/B.form())
          print('n = %2d, degrees %-12s quotient (I)/form at amplitude 3e-3, 1e-3, 3e-4: %.5f %.5f %.5f' % (n, list(coef), *out))
      print('n = %2d, degree 2: difference/amplitude^2 at 1e-2, 1e-3: %.2e %.2e' % (n, Body(n, {2: 1e-2}).diff()/1e-4, Body(n, {2: 1e-3}).diff()/1e-6))
