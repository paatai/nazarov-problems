# Curated by Paata Ivanisvili
# Sanity checks for s=1 (no proof depends on them).
# 1. B_x(y,z) = (pq)^{-1} beta(t,c), beta = t sinh t + C - C log(2(C-c)) - sinh^2 t/(C-c), C=cosh t
# 2. beta = sum_n c^n beta_n(t): beta_0 = -g'', g = C log(2C) - t sinh t; beta_1 = C^{-2}; beta_n = C^{-n-1} - (n-1)/n C^{1-n}
# 3. Fourier transforms: hat beta_0 = pi tau^2/((1+tau^2) cosh(pi tau/2)), hat beta_1 = pi tau/sinh(pi tau/2),
#    hat beta_n = tau^2 F_{n-1}(tau)/(n(n-1)), F_nu(tau) = 2^{nu-1}|Gamma((nu+i tau)/2)|^2/Gamma(nu)
# 4. vertex sum of B_x equals the squared Menger curvature: sum = 2 * (c^2/2) = c^2
import mpmath as mp, random
mp.mp.dps = 25
random.seed(3)
def K(u):
    n2 = sum(a*a for a in u); return [a/n2 for a in u]
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def sub(a, b): return [x-y for x, y in zip(a, b)]
def nrm(a): return mp.sqrt(dot(a, a))
def B(x, y, z):
    p, q, r = nrm(sub(y, x)), nrm(sub(z, x)), nrm(sub(z, y))
    return mp.log(q/r)/p**2 + mp.log(p/r)/q**2 + dot(K(sub(y, x)), K(sub(y, z))) + dot(K(sub(z, x)), K(sub(z, y)))
def beta(t, c):
    C = mp.cosh(t); return t*mp.sinh(t) + C - C*mp.log(2*(C-c)) - mp.sinh(t)**2/(C-c)
def bn(n, t):
    C = mp.cosh(t)
    if n == 0: return t*mp.sinh(t) - C*mp.log(2*C) + 1/C
    return C**(-n-1) - mp.mpf(n-1)/n*C**(1-n)
for k in range(4):
    x, y, z = ([mp.mpf(random.uniform(-1, 1)) for _ in range(3)] for _ in range(3))
    p, q = nrm(sub(y, x)), nrm(sub(z, x)); c = dot(sub(y, x), sub(z, x))/(p*q); t = mp.log(p/q)
    ser = mp.nsum(lambda n: c**int(n)*bn(int(n), t), [0, 400], method='d')
    r = nrm(sub(z, y)); s_ = (p+q+r)/2; area = mp.sqrt(s_*(s_-p)*(s_-q)*(s_-r)); curv2 = (4*area/(p*q*r))**2
    print(mp.nstr(B(x, y, z)*p*q, 15), mp.nstr(beta(t, c), 15), mp.nstr(ser, 15), '| vertex sum / c^2 =', mp.nstr((B(x, y, z)+B(y, z, x)+B(z, x, y))/curv2, 12))
def F(nu, tau): return 2**(nu-1)*abs(mp.gamma((nu+1j*tau)/2))**2/mp.gamma(nu)
for tau in (0.3, 1.7, 4.0):
    tau = mp.mpf(tau)
    for n in (0, 1, 2, 5):
        val = 2*mp.quad(lambda t: bn(n, t)*mp.cos(tau*t), [0, 1, 2, 5, 10, 20, 40])
        th = mp.pi*tau**2/((1+tau**2)*mp.cosh(mp.pi*tau/2)) if n == 0 else (mp.pi*tau/mp.sinh(mp.pi*tau/2) if n == 1 else tau**2*F(n-1, tau)/(n*(n-1)))
        print('tau', mp.nstr(tau, 3), 'n', n, mp.nstr(val, 12), mp.nstr(th, 12))
