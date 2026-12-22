# Curated by Paata Ivanisvili
"""Independent test of Proposition 4.9 (paper audit 1; evidence only, 70 digits).
It does not use formula (4.10) and no series: for K with log rho_K = f(x), x = <u,e>,
   |K| = kappa_n E e^(n f),   |K^o| = kappa_n E h_K^(-n),   h_K(x) = max_y e^(f(y)) (x y + sqrt(1-x^2) sqrt(1-y^2))  (Newton's method in the angle),
   log rho_{K'}(x) = log of the mean of e^((n-1) f(sqrt(1-x^2) y)) with the weight (1-y^2)^((n-4)/2).
gamma_n is computed as the mean over t = +-h of (D(IK_t) - (3/(n+1))^2 D(K_t))/t^4 and compared with the printed formula."""
import mpmath as mp
mp.mp.dps = 70


def jacobi_rule(a, m):                                      # Gauss rule for (1-y^2)^a on [-1,1], total mass 1
    J = mp.zeros(m)
    for k in range(1, m):
        if k == 1:
            b = mp.sqrt(1/(2*a + 3))                        # also for a = -1/2 (Chebyshev)
        else:
            b = mp.sqrt(k*(k + 2*a)/((2*k + 2*a - 1)*(2*k + 2*a + 1)))
        J[k, k-1] = J[k-1, k] = b
    E, Q = mp.eigsy(J)
    return [(E[i], Q[0, i]**2) for i in range(m)]


def deficit(f, n, rule):                                    # f(x, k) = k-th derivative of log rho, k = 0, 1, 2
    vol = mp.fsum(w*mp.exp(n*f(x, 0)) for x, w in rule)
    pol = mp.mpf(0)
    for x, w in rule:
        a = mp.asin(x)
        b = a
        for _ in range(9):                                  # maximum of F(b) = f(sin b) + log cos(b-a)
            s, c = mp.sin(b), mp.cos(b)
            f1, f2 = f(s, 1), f(s, 2)
            T = mp.tan(b - a)
            b -= (f1*c - T)/(f2*c*c - f1*s - 1 - T*T)
        h = mp.exp(f(mp.sin(b), 0))*mp.cos(b - a)
        pol += w*h**(-n)
    return -mp.log(vol) - mp.log(pol)


def primed(f, n, yrule):
    def g(x, k):
        c = mp.sqrt(1 - x*x)
        r = [mp.mpf(0)]*3
        for y, w in yrule:
            z = c*y
            z1, z2 = -x*y/c, -y/c**3
            e = w*mp.exp((n-1)*f(z, 0))
            r[0] += e
            if k:
                d = (n-1)*f(z, 1)*z1
                r[1] += e*d
                if k > 1:
                    r[2] += e*(d*d + (n-1)*(f(z, 2)*z1*z1 + f(z, 1)*z2))
        return mp.log(r[0]) if k == 0 else r[1]/r[0] if k == 1 else r[2]/r[0] - (r[1]/r[0])**2
    return g


p = lambda n: 27*n**10+1676*n**9+31974*n**8+316536*n**7+1807815*n**6+6059684*n**5+11431896*n**4+10201144*n**3+881728*n**2-4087680*n-2150400
print("Curated by Paata Ivanisvili\nOutput of gamma_quadrature.py (evidence only)")
for n in (3, 4, 5, 7, 12, 45, 100):
    beta = -mp.mpf(8*(n*n - 4*n - 7))/((n+1)*(n+12))
    rule = [(x, 2*w) for x, w in jacobi_rule(mp.mpf(n-3)/2, 24) if x > 0]
    yrule = [(y, 2*w) for y, w in jacobi_rule(mp.mpf(n-4)/2, 20) if y > 0]
    vals, quad = [], []
    for t in (mp.mpf(10)**-8, -mp.mpf(10)**-8):
        f = lambda x, k, t=t: t*x**4 + beta*t*t*x**6 if k == 0 else 4*t*x**3 + 6*beta*t*t*x**5 if k == 1 else 12*t*x*x + 30*beta*t*t*x**4
        a, b = deficit(f, n, rule), deficit(primed(f, n, yrule), n, rule)
        vals.append((b - mp.mpf(9)/(n+1)**2*a)/t**4)
        quad.append(a/t**2)
    g = mp.mpf(5184*(n-1)*(n-2)*p(n))/((n+1)**3*(n+2)**4*(n+3)*(n+4)**2*(n+5)*(n+6)**2*(n+8)*(n+10)*(n+12)**2*(n+14))
    q = mp.mpf(24*(n-1)*(n+1))/((n+2)**2*(n+4)*(n+6))
    print("n = %2d: gamma_n by quadrature %s, formula %s, relative difference %s;  coefficient of t^2: relative difference %s"
          % (n, mp.nstr(sum(vals)/2, 12), mp.nstr(g, 12), mp.nstr(sum(vals)/2/g - 1, 2), mp.nstr(sum(quad)/2/q - 1, 2)), flush=True)
