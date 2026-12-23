"""Section 2: the elementary example.  Independent check with mpmath (50 digits).
For random (t,x): the equation u_t=(b d_x)^2 u+q u with q from (2.8), formula (2.7), no zeros."""
import mpmath as mp, random
mp.mp.dps = 50
random.seed(1)
pi = mp.pi

def f(s): return mp.e**(-1/s) if s > 0 else mp.mpf(0)
def h(s): return f(s)/(f(s)+f(1-s))
def zeta(x):                       # even, 1 for |x|<=2pi/3, 0 for |x|>=5pi/6
    return 1-h((abs(x)-2*pi/3)/(pi/6))
def wrap(x):                       # representative in [-pi,pi]
    return x-2*pi*mp.floor((x+pi)/(2*pi))

def setup(kap, tst):
    a = pi**2/kap
    b = lambda x: 1/(1+1j*kap*mp.sin(x))
    Y = lambda x: x+1j*kap*(1-mp.cos(x))
    W = lambda tau, y: tau**(-mp.mpf(1)/2)*mp.e**((y+1j*a)**2/(4*tau))
    def U(t, x):
        x = wrap(x); z = zeta(x)
        return z*W(tst-t, Y(x)) if z != 0 else mp.mpf(0)
    u = lambda t, x: U(t, x)+U(t, pi-x)
    def L(g, x): return b(x)*mp.diff(lambda s: b(s)*mp.diff(g, s), x)
    def q(t, x):
        x = wrap(x); tau = tst-t
        if pi/6 <= abs(x) <= pi/3: return q(t, pi-x)
        if not (2*pi/3 <= abs(x) <= 5*pi/6): return mp.mpf(0)
        xf = wrap(pi-x)
        g = (Y(x)+1j*a)**2-(Y(xf)+1j*a)**2
        E = mp.e**(g/(4*tau))
        beta0 = L(zeta, x); beta1 = b(x)*mp.diff(zeta, x)*(Y(x)+1j*a)
        return -(beta0+beta1/tau)*E/(1+zeta(x)*E)
    return a, b, Y, W, u, q, L

worst = mp.mpf(0); wq = mp.mpf(0)
for kap in (mp.mpf('0.25'), mp.mpf('0.9')):
    tst = mp.mpf('0.5')
    a, b, Y, W, u, q, L = setup(kap, tst)
    for _ in range(25):
        x = mp.mpf(random.uniform(-3.14159, 3.14159)); t = mp.mpf(random.uniform(0, 0.42))
        if _ % 3 == 0: x = mp.mpf(random.choice([-1, 1])*random.uniform(2.12, 2.6))
        lhs = mp.diff(lambda s: u(s, x), t); rhs = L(lambda s: u(t, s), x)+q(t, x)*u(t, x)
        worst = max(worst, abs(lhs-rhs)/(abs(lhs)+abs(rhs)+abs(u(t, x))))
        wq = max(wq, abs(q(t, x)))
    # (2.7) and |E|<1; modulus of u against the larger term
    m = mp.inf; mg = -mp.inf
    for i in range(1, 400):
        s = pi/3*i/400; x = pi/2+s; xf = wrap(pi-x)
        reg = ((Y(x)+1j*a)**2-(Y(xf)+1j*a)**2).real
        assert abs(reg-(2*pi*s-4*kap*(a+kap)*mp.sin(s))) < 1e-30
        mg = max(mg, reg+6*pi*s)
    for i in range(0, 400):
        x = -pi+2*pi*i/400
        for tau in (mp.mpf('0.01'), mp.mpf('0.1'), mp.mpf('0.5'), mp.mpf(5)):
            v = u(tst-tau, x); xf = wrap(pi-x)
            m = min(m, abs(v)/max(abs(W(tau, Y(x)))*zeta(x), abs(W(tau, Y(xf)))*zeta(xf)))
    print("kappa", mp.nstr(kap, 3), " max(Re g+6 pi s) =", mp.nstr(mg, 5), " min |u|/max term =", mp.nstr(m, 5))
print("largest relative residual of the equation:", mp.nstr(worst, 5), "  largest |q| met:", mp.nstr(wq, 5))
