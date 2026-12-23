# Constants c_d, uniqueness of the root, and the one-dimensional facts used for Theorems 3, 4 and Proposition 6.
from mpmath import mp, mpf, quad, sqrt, pi, gamma, findroot, diff
mp.dps = 25

def psi0(h, d):
    """integral_h^1 (t-g) t^(d-2) sqrt(1-t^2) dt - h^d/((d-1)d(d+1)),  g = d h/(d+1); strictly decreasing in h"""
    g = d*h/(d+1)
    return quad(lambda t: (t-g)*t**(d-2)*sqrt(1-t*t), [h, 1]) - h**d/((d-1)*d*(d+1))

def c(d):
    h = findroot(lambda h: psi0(h, d), (mpf('0.3'), mpf('0.999')), solver='anderson', tol=1e-18)
    return d*h/(d+1)

def half_disc(d):      # e_d = centroid of the density t^(d-2) sqrt(1-t^2) on (0,1)
    return gamma(mpf(d)/2)*gamma(mpf(d+2)/2)/(gamma(mpf(d+3)/2)*gamma(mpf(d-1)/2))

if __name__ == '__main__':
    print(' d   c_d        e_d (half disc)  f_d=(3d^2-2)/((3d+2)(d+1))  sqrt((d-1)/(d+1))  sigma_max=d-(d+1)c_d  (2d+2)/(3d+2)')
    for d in list(range(2, 13)) + [20, 50, 100, 300]:
        cd = c(d); e = half_disc(d); f = mpf(3*d*d-2)/((3*d+2)*(d+1))
        print('%3d  %.7f  %.7f        %.7f                  %.7f          %.6f            %.6f   %s' % (d, cd, e, f, sqrt(mpf(d-1)/(d+1)), d-(d+1)*cd, mpf(2*d+2)/(3*d+2), cd > e > f))
    # Psi(sigma) < 0 and decreasing for 0 < sigma < sigma_max (Theorem 3, Step 5); grid sigma_max*k/20, k = 1..19
    for d in (2, 3, 4, 6, 10, 30):
        cd = c(d); smax = d-(d+1)*cd; vals = []
        for k in range(1, 20):
            s = smax*k/20; h = ((d+1)*cd+s)/d
            v = quad(lambda t: (t-cd)*(t+s)**(d-2)*sqrt(1-t*t), [h, 1]) - sqrt(1-s*s)*(h+s)**d/((d-1)*d*(d+1))
            vals.append(v)
        print('d', d, 'max of Psi(sigma) on the grid:', mp.nstr(max(vals), 5), ' decreasing:', all(a > b for a, b in zip([0]+vals, vals)))
    # Proposition 6: height of the centroid of L_h, d = 3
    G = lambda h: (pi*(1-h*h)/4 + h*h*sqrt(1-h*h)/3)/(2*pi*(1-h)/3 + 2*h*sqrt(1-h*h)/3)
    hs = [mpf(k)/2000 for k in range(1, 2000)]; m = max((G(h), h) for h in hs)
    print('Prop 6: max over a grid of g(L_h) =', mp.nstr(m[0], 8), 'at h =', m[1], '; c_3 =', mp.nstr(c(3), 8), ' 3 pi/16 =', mp.nstr(3*pi/16, 8))
