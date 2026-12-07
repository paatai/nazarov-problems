# Independent numerical sanity checks for referee 1's own derivations (items 2, 3, 6 of STATUS.md).
import numpy as np
from mpmath import mp, mpf, quad, sqrt, pi, beta, cos, sin, inf, gamma as G
mp.dps = 30
B0 = beta(mpf(1)/2, mpf(1)/4)
print("B0 =", B0)
# (1) ab * int_{S^1} h^{-3/2} in [2 pi sqrt b, 2 B0 sqrt b]  (b = 1), and ab^2 int h^{-3} <= 2 pi
for t in [1, 1.5, 2, 4, 16, 100, 1e4]:
    t = mpf(t)
    I32 = quad(lambda s: (t**2*cos(s)**2 + sin(s)**2)**(-mpf(3)/4), [0, pi/2, pi, 3*pi/2, 2*pi])
    I3 = quad(lambda s: (t**2*cos(s)**2 + sin(s)**2)**(-mpf(3)/2), [0, pi/2, pi, 3*pi/2, 2*pi])
    print("a/b=%8s  ab*I_{3/2}=%.10f (2pi=%.6f, 2B0=%.6f)   ab^2*I_3=%.10f (2pi=%.6f, limit 4)" % (str(t), t*I32, 2*pi, 2*B0, t*I3, 2*pi))
# constants of my derivation
print("4sqrt2/pi =", 4*sqrt(2)/pi, " 8B0/(2^(1/4) pi^2) =", 8*B0/(2**(mpf(1)/4)*pi**2))
print("pi/(2sqrt2) =", pi/(2*sqrt(2)), "  my tail coefficient sqrt(pi)/4 =", sqrt(pi)/4)
print("3.5745*sqrt6*pi =", mpf('3.5745')*sqrt(6)*pi)
# (2) gamma for sqrt 2
g = 1/(2*sqrt(2)+mpf(1)/2)
print("gamma(sqrt2) =", g)
q = np.arange(1, 200001, dtype=np.float64)
x = q*np.sqrt(2.0)
d = np.abs(x - np.rint(x))
print("min_{q<=2e5} q||q sqrt2|| =", (q*d).min(), " at q =", int(q[(q*d).argmin()]))
