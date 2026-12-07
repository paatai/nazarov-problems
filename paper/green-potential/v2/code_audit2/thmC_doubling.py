"""Is the first weight w = w0 + |1+t|^2/4 of Theorem C doubling?  Check, for J = {delta <= theta <= 3 delta},
the bounds  int_{2J} w dm >= m(delta)/4  and  int_J w dm <= 4 delta/pi + 2 m(delta)^3  (derived by hand), by direct
quadrature of w0 = int P_rho dnu(rho), nu(1 - rho <= r) = m(r) = log(e/r)^(-1/2)."""
from mpmath import mp, mpf, quad, log, pi, cos, e, inf
mp.dps = 30

def m(r):
    return log(e/r)**mpf(-0.5)

def mprime(s):
    return 1/(2*s)*log(e/s)**mpf(-1.5)

def arc_mass_P(s, a, b):
    """int_a^b P_rho(e^{i theta}) d theta/(2 pi) with rho = 1 - s, closed form via the conjugate-kernel antiderivative"""
    from mpmath import atan, tan
    k = (2 - s)/s
    F = lambda th: atan(k*tan(th/2))/pi
    return F(b) - F(a)

def w0_arc(a, b):
    # integrate over s = 1 - rho in (0,1], density m'(s); split at the natural scales
    f = lambda s: arc_mass_P(s, a, b)*mprime(s)
    pts = [mpf(0), min(a, b - a)/100, a/4, a, b, 4*b, mpf(1)]
    pts = sorted(set([p for p in pts if p <= 1]))
    return quad(f, pts)

def tail_arc(a, b):   # int_a^b |1+t|^2/4 dm = int cos^2(theta/2) dtheta/(2pi)
    return quad(lambda th: cos(th/2)**2, [a, b])/(2*pi)

for k in range(3, 41, 4):
    d = mpf(2)**-k
    J = w0_arc(d, 3*d) + tail_arc(d, 3*d)
    J2 = w0_arc(mpf(0), 4*d) + tail_arc(mpf(0), 4*d)
    lowJ2 = m(d)/4
    upJ = 4*d/pi + 2*m(d)**3
    print(f"delta=2^-{k:2d}: w(2J)={float(J2):.5e} >= m/4={float(lowJ2):.5e} [{J2 >= lowJ2}]   "
          f"w(J)={float(J):.5e} <= {float(upJ):.5e} [{J <= upJ}]   ratio={float(J2/J):8.3f}   log(e/delta)/14={float(log(e/d)/14):.3f}")
