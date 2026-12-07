"""High-precision check of the weak stationary form for V(x) = (2/pi) log cot(pi x/2) on (0,1):
   int_0^1 (V^2/2) phi'(x) dx  ==  int_0^1 V(x) (Lambda phi)(x) dx,  phi = sin(2 pi k x), cos(2 pi k x),
   Lambda e_k = 2 pi |k| e_k.  Also V^2/2 + Hc V = 1/2 at sample points, with Hc V evaluated by the
   principal-value conjugate-function integral  Hc f(x) = p.v. int_0^1 f(y) cot(pi (x - y)) dy."""
from mpmath import mp, quad, log, cot, pi, sin, cos, mpf
mp.dps = 25
V = lambda x: (2/pi)*log(cot(pi*x/2))
for k in [1, 2, 5]:
    for name, phi, dphi in [("sin", lambda x: sin(2*pi*k*x), lambda x: 2*pi*k*cos(2*pi*k*x)),
                            ("cos", lambda x: cos(2*pi*k*x), lambda x: -2*pi*k*sin(2*pi*k*x))]:
        pts = [mpf(j)/(4*k) for j in range(4*k+1)]
        lhs = quad(lambda x: V(x)**2/2*dphi(x), pts)
        rhs = quad(lambda x: V(x)*2*pi*k*phi(x), pts)
        print(k, name, mp.nstr(lhs, 18), mp.nstr(rhs, 18), mp.nstr(lhs-rhs, 3))
# pointwise identity via p.v. integral: Hc f(x) = int_0^1 (f(y)-f(x)) cot(pi(x-y)) dy (p.v. of cot integrates to 0)
def Hc(x):
    g = lambda y: (V(y) - V(x))*cot(pi*(x - y))
    return quad(g, [0, x, 1])
for x in [mpf('0.1'), mpf('0.25'), mpf('0.5'), mpf('0.8'), mpf('0.97')]:
    print("x=", x, " V^2/2 + Hc V =", mp.nstr(V(x)**2/2 + Hc(x), 15))
