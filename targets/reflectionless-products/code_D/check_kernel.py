"""Sanity checks (evidence only) for constructor_D.md.

(N1) Mean-value kernel at the centre of I = (x - r, x + r), r = theta*x, in the variable u = y/x:
     p(u) = c_sigma * (theta^2/((u-1)^2 - theta^2))^sigma / |u-1|,  |u-1| > theta,  c_sigma = sin(pi sigma)/pi.
     Phi(lam) = int_0^infty u^(lam-1) p(u) du should equal 1 at lam = sigma and lam = 1 + sigma (sigma = beta/2),
     be < 1 strictly between, and > 1 outside [sigma, 1+sigma] (strict convexity).
(N2) Total mass of the Poisson kernel at the centre: int_{|z|>1} c_sigma (1/(z^2-1))^sigma / |z| dz = 1.
(N3) Full Poisson formula off-centre for rho = x^sigma on (0,inf): for I = (a, b) inside (0, inf) and x in I,
     int_{R minus I} P_I(x,y) y_+^sigma dy = x^sigma; same for y_+^(sigma-1).
(N4) Half-line Poisson kernel: int_{-inf}^0 c_sigma (x/|y|)^sigma/(x-y) dy diverges (no normalisation check), but
     the interval kernels P_(eps,R)(x,y) -> c_sigma (x/|y|)^sigma/(x-y) for y<0 as eps->0, R->inf.
"""
import mpmath as mp

mp.mp.dps = 30


def c_sig(s):
    return mp.sin(mp.pi * s) / mp.pi


def Phi(lam, beta, theta):
    s = beta / 2
    c = c_sig(s)
    f = lambda u: u ** (lam - 1) * c * (theta ** 2 / ((u - 1) ** 2 - theta ** 2)) ** s / abs(u - 1)
    a, b = 1 - theta, 1 + theta
    # integrable endpoint singularities (dist^-sigma) at a and b; tanh-sinh handles them
    left = mp.quad(f, [0, a / 2, a])
    right = mp.quad(f, [b, 2 * b, mp.inf])
    return left + right


def poisson_interval(x, y, a, b, s):
    # P_I(x,y) for I=(a,b), x in I, y outside [a,b]
    return c_sig(s) * (((x - a) * (b - x)) / ((y - a) * (y - b))) ** s / abs(x - y)


def check_offcentre(beta, a, b, x, gam):
    s = beta / 2
    f = lambda y: poisson_interval(x, y, a, b, s) * (y ** gam if y > 0 else 0)
    val = mp.quad(f, [0, a / 2, a]) + mp.quad(f, [b, 2 * b, mp.inf])
    return val, x ** gam


if __name__ == '__main__':
    print('(N1) Phi(lam) = int u^(lam-1) p(u) du; expect 1 at lam = sigma, 1+sigma')
    for beta in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        s = beta / 2
        for theta in [mp.mpf('0.25'), mp.mpf('0.5'), mp.mpf('0.9')]:
            vals = [Phi(lam, beta, theta) for lam in (s, 1 + s)]
            mid = Phi((1 + 2 * s) / 2, beta, theta)
            out1 = Phi(s / 2, beta, theta)
            out2 = Phi(1 + 1.5 * s, beta, theta)
            print(f' beta={mp.nstr(beta,2)} theta={mp.nstr(theta,2)}: Phi(sig)-1={mp.nstr(vals[0]-1,3)}, '
                  f'Phi(1+sig)-1={mp.nstr(vals[1]-1,3)}, Phi(mid)={mp.nstr(mid,8)}, '
                  f'Phi(sig/2)={mp.nstr(out1,8)}, Phi(1+1.5sig)={mp.nstr(out2,8)}')
    print('(N2) total mass of the centre Poisson kernel (expect 1)')
    for beta in [mp.mpf('0.3'), mp.mpf('0.5'), mp.mpf('0.8')]:
        s = beta / 2
        g = lambda z: c_sig(s) * (1 / (z ** 2 - 1)) ** s / z
        print(f' beta={mp.nstr(beta,2)}: 2*int_1^inf = {mp.nstr(2*mp.quad(g,[1,2,mp.inf]),20)}')
    print('(N3) off-centre Poisson formula for y_+^gamma, gamma in {sigma, sigma-1}, I=(a,b), x in I')
    for beta in [mp.mpf('0.3'), mp.mpf('0.7')]:
        s = beta / 2
        for (a, b, x) in [(mp.mpf('0.5'), mp.mpf(2), mp.mpf('0.7')), (mp.mpf(1), mp.mpf(5), mp.mpf('4.2'))]:
            for gam in (s, s - 1):
                v, t = check_offcentre(beta, a, b, x, gam)
                print(f' beta={mp.nstr(beta,2)} I=({mp.nstr(a,2)},{mp.nstr(b,2)}) x={mp.nstr(x,2)} '
                      f'gamma={mp.nstr(gam,3)}: rel.err={mp.nstr((v-t)/t,3)}')
    print('(N4) P_(eps,R)(x,y) vs half-line kernel at x=1.3, y=-0.7')
    s = mp.mpf('0.25')
    x, y = mp.mpf('1.3'), mp.mpf('-0.7')
    lim = c_sig(s) * (x / abs(y)) ** s / (x - y)
    for (eps, R) in [(mp.mpf('1e-2'), mp.mpf(1e2)), (mp.mpf('1e-4'), mp.mpf(1e4)), (mp.mpf('1e-8'), mp.mpf(1e8))]:
        print(f' eps={mp.nstr(eps,2)} R={mp.nstr(R,2)}: ratio={mp.nstr(poisson_interval(x,y,eps,R,s)/lim,15)}')
