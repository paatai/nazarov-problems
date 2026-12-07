"""Is the first weight w = w0 + |1+t|^2/4 of Theorem C doubling?  For J = {delta <= theta <= 3 delta}, 0 < delta <= 1/8,
check by direct quadrature of w0 = int P_rho dnu(rho), nu(1 - rho <= r) = m(r) = log(e/r)^(-1/2), the bounds proved by hand
in AUDIT_v2_paper_2.md, Section 3:  int_{2J} w dm >= m(delta)/4,  int_J w dm <= 4 delta + 3 m(delta)^3 <= 7 m(delta)^3,
hence  ratio = int_{2J} w / int_J w >= log(e/delta)/28."""
from mpmath import mp, mpf, quad, log, pi, cos, e, atan, tan
mp.dps = 30

def m(r):
    return log(e/r)**mpf(-0.5)

def mprime(s):
    return 1/(2*s)*log(e/s)**mpf(-1.5)

def arc_mass_P(s, a, b):
    """int_a^b P_rho(e^{i theta}) d theta/(2 pi) with rho = 1 - s (closed form)"""
    k = (2 - s)/s
    F = lambda th: atan(k*tan(th/2))/pi
    return F(b) - F(a)

def w0_arc(a, b):
    f = lambda s: arc_mass_P(s, a, b)*mprime(s)
    pts = [mpf(0), min(a, b - a)/100, a/4, a, b, 4*b, mpf(1)]
    pts = sorted(set([p for p in pts if p <= 1]))
    return quad(f, pts)

def tail_arc(a, b):   # int_a^b |1+t|^2/4 dm = int cos^2(theta/2) dtheta/(2pi)
    return quad(lambda th: cos(th/2)**2, [a, b])/(2*pi)

ok = True
for k in range(3, 41, 4):
    d = mpf(2)**-k
    J = w0_arc(d, 3*d) + tail_arc(d, 3*d)
    J2 = w0_arc(mpf(0), 4*d) + tail_arc(mpf(0), 4*d)
    c1 = J2 >= m(d)/4
    c2 = J <= 4*d + 3*m(d)**3 <= 7*m(d)**3
    c3 = J2/J >= log(e/d)/28
    ok = ok and c1 and c2 and c3
    print(f"delta=2^-{k:2d}: w(2J)={float(J2):.5e} (>= m/4: {c1})  w(J)={float(J):.5e} (<= 4d+3m^3 <= 7m^3: {c2})  "
          f"ratio={float(J2/J):7.3f} (>= log(e/d)/28 = {float(log(e/d)/28):.3f}: {c3})")
print("all bounds hold:", ok)
