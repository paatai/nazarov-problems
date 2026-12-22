# Curated by Paata Ivanisvili
# Sanity check of Lemma 3.1(d) (not part of the proof).  Family: intervals of lengths l_j = 2^j/4 at distance 2^j to the
# right of the point D (they accumulate geometrically at D), one of the configurations for which
# S(x) = sum_j l_j^2/((x-c_j)^2+l_j^2) is unbounded.  We compute
#   T(x) = (1/pi) int L(t)/(L(t)^2+(x-t)^2) dt      (beta(s)=1/(1+s^2), int beta = pi)
# for the scale function of the lemma (tails with exponent 2) and for a function that is only Lipschitz with a small constant.
import numpy as np
D = 1.0e9
J = np.arange(0, 22)
c = D + 2.0**J; l = 2.0**J/4

def T(L, x):
    # logarithmic grid around x, both sides, up to distance 0.5*D
    s = np.concatenate([[0.0], np.logspace(-3, np.log10(0.5*D), 60001)])
    tot = 0.0
    for sg in (1, -1):
        t = x + sg*s
        Lt = L(t)
        f = Lt/(Lt**2 + s**2)
        tot += np.sum(0.5*(f[1:]+f[:-1])*np.diff(s))
    return tot/np.pi

for (A, A1) in [(1.0, 20.0), (1.0, 200.0), (1.0, 2000.0)]:
    def L(t):
        r = np.ones_like(t)
        for cj, lj in zip(c, l):
            r = np.maximum(r, 1 + A*lj*(1+np.abs(t-cj)/(A1*lj))**-2 * np.minimum(1, np.abs(t)/cj)**2)
        return r
    vals = [T(L, D + y) for y in (0, 1, -1, 3, 10, 100, -1000, 1e4, 1e6)]
    print("tails, A'/A =", A1/A, " max T =", round(max(vals), 4))

for d in (0.05, 0.01):
    for jmax in (8, 15, 22):
        def Lip(t):
            y = t - D
            return np.where((y > 0) & (y < 2.0**jmax), 1 + d*y, np.where(y >= 2.0**jmax, np.maximum(1, 1+d*2.0**jmax - d*(y-2.0**jmax)), 1.0))
        print("only Lipschitz, constant", d, " number of scales", jmax, " T(D) =", round(T(Lip, D), 4))
