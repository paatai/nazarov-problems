"""Log-scaled associated Legendre functions P_n^j(cos theta) (no Condon-Shortley phase),
P_n^j(x) = (1-x^2)^{j/2} d^j/dx^j P_n(x).  Forward recurrence in the degree, vectorised over theta,
with rescaling, returns (sign, log|P|).  Valid for 0 < theta < pi."""
import numpy as np
from scipy.special import gammaln


def logP(n, j, theta):
    theta = np.atleast_1d(np.asarray(theta, dtype=float))
    x = np.cos(theta)
    s2 = np.sin(theta) ** 2
    # P_j^j = (2j-1)!! (1-x^2)^{j/2};  log (2j-1)!! = gammaln(2j+1) - j log 2 - gammaln(j+1)
    logstart = gammaln(2 * j + 1) - j * np.log(2.0) - gammaln(j + 1) + 0.5 * j * np.log(s2)
    if n == j:
        return np.ones_like(theta), logstart
    pm2 = np.ones_like(theta)            # P_j^j / scale
    pm1 = x * (2 * j + 1)                 # P_{j+1}^j / scale
    lsc = logstart.copy()
    for l in range(j + 2, n + 1):
        p = ((2 * l - 1) * x * pm1 - (l + j - 1) * pm2) / (l - j)
        pm2, pm1 = pm1, p
        if (l & 7) == 0:
            sc = np.maximum(np.abs(pm1), np.abs(pm2))
            sc = np.where(sc > 0, sc, 1.0)
            pm1 = pm1 / sc
            pm2 = pm2 / sc
            lsc = lsc + np.log(sc)
    with np.errstate(divide='ignore'):
        la = np.log(np.abs(pm1))
    return np.sign(pm1), la + lsc


if __name__ == "__main__":
    # sanity check against scipy for small parameters
    from scipy.special import lpmv
    th = np.linspace(0.1, 3.0, 7)
    for (n, j) in [(10, 3), (20, 10), (30, 30), (40, 1)]:
        sg, lp = logP(n, j, th)
        ref = lpmv(j, n, np.cos(th)) * (-1) ** j      # scipy includes Condon-Shortley phase
        print(n, j, np.max(np.abs(sg * np.exp(lp) - ref) / np.max(np.abs(ref))))
