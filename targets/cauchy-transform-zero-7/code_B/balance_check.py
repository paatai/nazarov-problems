# Curated by Paata Ivanisvili
# Balance condition at an atom: numerical tests on the real line (one atom at x, two arcs).
# F(z)^2 = (z-a1)(z-a2)/((z-x)^2(z-b1)(z-b2)), total mass 1; charges on [a1,b1] (right of x) and [b2,a2] (left of x).
import numpy as np
N = 400
th, wt = np.polynomial.legendre.leggauss(N); th = (th+1)*np.pi/4; wt = wt*np.pi/4

def nodes(x, a1, b1, a2, b2):
    T, G = [], []
    for a, b, a_, b_ in ((a1, b1, a2, b2), (a2, b2, a1, b1)):     # t = a+(b-a) sin^2: density ~ sqrt(t-a)/sqrt(b-t)
        t = a+(b-a)*np.sin(th)**2
        g = np.tan(th)*np.sqrt((t-a_)/(t-b_))/(np.pi*np.abs(t-x))
        T.append(t); G.append(g*wt*abs(b-a)*2*np.sin(th)*np.cos(th))
    return np.concatenate(T), np.concatenate(G)

def test(name, x, a1, b1, a2, b2):
    m1 = np.sqrt((x-a1)*(x-a2)/((x-b1)*(x-b2)))
    t, q = nodes(x, a1, b1, a2, b2)
    c_int = np.sum(q/(x-t)); c_res = m1/2*(1/(x-a1)-1/(x-b1)+1/(x-a2)-1/(x-b2))
    w = lambda z: (z-x)*np.exp(np.sum(q*np.log(1-(z-x)/(t-x)))/m1)          # w = const exp(W/m1), w'(x) = 1
    dw = lambda z: w(z)*(m1/(z-x)+np.sum(q/(z-t)))/m1
    n, rho = 64, 0.2; s = 0; coeff = 0
    for k in range(n):
        tg = rho*np.exp(2j*np.pi*k/n); z = x+tg
        for _ in range(50):
            d = (w(z)-tg)/dw(z); z -= d
            if abs(d) < 1e-15: break
        s += 1/(z-x); coeff += (z-x)*np.exp(-4j*np.pi*k/n)
    beta = coeff/n/rho**2
    eps = 0.05; ph = np.exp(2j*np.pi*(np.arange(n)+0.5)/n)
    mean = np.mean([m1/(eps*p)+np.sum(q/(x+eps*p-t)) for p in ph])
    F2 = lambda z: (z-a1)*(z-a2)/((z-x)**2*(z-b1)*(z-b2)); z0 = 0.3+1.1j
    print(name)
    print("  atom %.12f, total mass %.12f, |F^2 - formula| at a test point %.1e" % (m1, m1+q.sum(), abs((m1/(z0-x)+np.sum(q/(z0-t)))**2-F2(z0))))
    print("  C(nu)(x): integral %.12f | residue of F^2/(2 m1) %.12f" % (c_int, c_res))
    print("  (1/2pi) int dv/(Z-x) over a level curve %.12f | -m1 beta %.12f | mean of F over a circle %.12f" % ((m1*s/n).real, (-m1*beta).real, mean.real))

test("example z^{-1}((z^2-a^2)/(z^2-b^2))^{1/2}, a = 1, b = 2", 0, 1, 2, -1, -2)
test("not symmetric", 0.1, 0.7, 2, -1, -1.6)
# balance by moving one end point: b2 such that c = 0 (x = 0, a1 = 1, b1 = 2, a2 = -1.3)
f = lambda b2: 1/(0-1.)-1/(0-2.)+1/(1.3)-1/(-b2)
lo, hi = -50., -1.3000001
for _ in range(200):
    mid = (lo+hi)/2
    if f(lo)*f(mid) <= 0: hi = mid
    else: lo = mid
test("not symmetric, but balanced: b2 = %.6f" % lo, 0, 1, 2, -1.3, lo)
