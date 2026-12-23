# Curated by Paata Ivanisvili
# Sanity check of Proposition 5.1(B) (not part of the proof): the sign of the bracket.
# Measure: density 1 on R, except that on intervals I_j (lengths 2^j/4 at distance 2^j to the right of D, so that they accumulate at D
# at 20 scales) the whole mass |I_j| is put into ONE point (a zero of multiplicity |I_j|).  D* = 1.
# We compute g(x)/pi = (1/pi) int (1/L(t)) b((x-t)/L(t)) dm(t); the proof says g/pi <= 1 + O(eps).
# Here b is the average of beta_M over 1<M<2 with constant weight (explicit formula).
import numpy as np
def b(s):
    s = np.abs(s)
    r = np.zeros_like(s)
    i = (s > 1) & (s <= 2); r[i] = np.sqrt(s[i]**2-1)/s[i]
    i = s > 2; r[i] = 3/(s[i]*(np.sqrt(s[i]**2-1)+np.sqrt(s[i]**2-4)))
    return r
D = 1.0e10
J = np.arange(2, 22)
c = D + 2.0**J; l = 2.0**J/4
for eps, ratio in [(1/4, 40.0), (1/8, 100.0), (1/16, 300.0)]:
    A = 2/eps; A1 = A*ratio
    def L(t):
        t = np.asarray(t, float); r = np.zeros_like(t)
        for cj, lj in zip(c, l):
            r = np.maximum(r, A*lj*(1+np.abs(t-cj)/(A1*lj))**-2 * np.minimum(1, np.abs(t)/cj)**2)
        return 1/eps + r
    def g(x):
        s = np.concatenate([[0.0], np.logspace(-3, np.log10(0.4*D), 200001)])
        tot = 0.0
        for sg in (1, -1):
            t = x + sg*s; Lt = L(t); f = b((x-t)/Lt)/Lt
            for cj, lj in zip(c, l):
                f[np.abs(t-cj) < lj/2] = 0
            tot += np.sum(0.5*(f[1:]+f[:-1])*np.diff(s))
        Lc = L(c)
        tot += np.sum(l*b((x-c)/Lc)/Lc)
        return tot/np.pi
    xs = np.concatenate([[D], D+np.array([1, 3, 10, 50, 300, 1e4, 3e5, 2e6, 3e6]), D-np.array([1, 10, 100, 1e4, 1e6, 1e7]), c+1.5*L(c)])
    v = np.array([g(x) for x in xs])
    print("eps =", eps, " max g/pi =", round(v.max(), 4), " min =", round(v.min(), 4))
