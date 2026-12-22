# Curated by Paata Ivanisvili
# Independent checks of the formulas of constructor_A2.md, Section 5 (limiting problem), in 40-digit arithmetic.
# g_* = A log z + sum a_k z^{2k} solves Var_t g(St) = 1/(1-S^2); densities rho_d(t) = c_d (1-t^2)^{(d-4)/2} on [0,1].
from mpmath import mp, mpf, gamma, psi, sqrt, log, quad, linspace, pi, asin
mp.dps = 40
def data(d, K=130):
    h, b = mpf(1)/2, mpf(d-1)/2
    m = [gamma(k+h)*gamma(b)/(gamma(h)*gamma(k+b)) for k in range(K+1)]
    A = 1/sqrt((psi(1,h)-psi(1,b))/4); EL = (psi(0,h)-psi(0,b))/2
    C = [m[k]*((psi(0,k+h)-psi(0,h))-(psi(0,k+b)-psi(0,b)))/2 for k in range(K+1)]
    a = [mpf(0)]*(K+1)
    for n in range(1, K+1):
        s = sum(a[j]*a[n-j]*(m[n]-m[j]*m[n-j]) for j in range(1, n))
        a[n] = (1-s)/(2*A*C[n])
    return A, EL, m, a
def funcs(d):
    A, EL, mom, a = data(d)
    K = len(a)-1
    g  = lambda z: A*log(z)+sum(a[k]*z**(2*k) for k in range(1, K+1))
    G  = lambda z: A+sum(2*k*a[k]*z**(2*k) for k in range(1, K+1))
    m  = lambda S: A*(log(S)+EL)+sum(a[k]*mom[k]*S**(2*k) for k in range(1, K+1))
    v  = lambda S: A+sum(2*k*a[k]*mom[k]*S**(2*k) for k in range(1, K+1))
    q2 = lambda S: sum(S**(2*k)/mom[k] for k in range(0, K+1))
    tq2= lambda S: sum(2*k*S**(2*k)/mom[k] for k in range(0, K+1))
    return g, G, m, v, q2, tq2
k1 = lambda t, s: t*(s*s*(2-s*s))**mpf(-1.5)          # k'(t), t = 1-s^2, 1-t^2 = s^2(2-s^2)
def I(f):   # int_0^1 f(tau) dtau, tau = 1-s^2 (Gauss-Legendre; the logarithm at tau = 0 by a finer division)
    return quad(lambda s: f(1-s*s, s)*2*s, [0, 0.25, 0.5, 0.75, 0.9, 0.97, 0.99, 0.997, 0.999, 0.9997, 0.9999, 1], method='gauss-legendre')
S = mpf(1)/2      # 2^{-260} is far below the printed digits, so the truncation at k = 130 is harmless
# inversion identity int_a^1 k(t)/(t sqrt(t^2-a^2)) dt = asin(a)/a
a0 = mpf(3)/10
val = quad(lambda ph: ((lambda t: (1/sqrt(1-t*t)-1)/(t*sqrt(t*t-a0*a0)))(sqrt(a0*a0+(1-a0*a0)*mp.sin(ph)**2)))*(1-a0*a0)*mp.sin(ph)*mp.cos(ph)/sqrt(a0*a0+(1-a0*a0)*mp.sin(ph)**2), [0, pi/4, pi/2], method='gauss-legendre')
print('inversion identity, a=0.3: %s  %s' % (mp.nstr(val, 12), mp.nstr(asin(a0)/a0, 12)))
g, G, m, v, q2, tq2 = funcs(3)
W = g(S)-m(S); D = lambda t: m(S)-m(S*t)
print('d=3: W = int D k\'        ', mp.nstr(W, 15), mp.nstr(I(lambda t, s: D(t)*k1(t, s)), 15))
print('d=3: W^2 + int D^2 k\'=q2 ', mp.nstr(W**2+I(lambda t, s: D(t)**2*k1(t, s)), 15), mp.nstr(q2(S), 15))
print('d=3: W G = tq2/2 + R     ', mp.nstr(W*G(S), 15), mp.nstr(tq2(S)/2+I(lambda t, s: D(t)*v(S*t)*k1(t, s)), 15))
g, G, m, v, q2, tq2 = funcs(5)
W = g(S)-m(S); D = lambda t: m(S)-m(S*t)
print('d=5: W^2 = q2+3/2 int..  ', mp.nstr(W**2, 15), mp.nstr(q2(S)+mpf(3)/2*I(lambda t, s: t**3*D(t)**2*(s*s*(2-s*s))**mpf(-2.5)), 15))
print('d=5: v^2 <= 4 q3          ', mp.nstr(v(S)**2, 8), mp.nstr(4*(1/(1-S*S)+S*S/(1-S*S)**2), 8))
g, G, m, v, q2, tq2 = funcs(6)
W = g(S)-m(S)
print('d=6: W^2 = q2+2/3 v^2    ', mp.nstr(W**2, 15), mp.nstr(q2(S)+mpf(2)/3*v(S)**2, 15))
g, G, m, v, q2, tq2 = funcs(4)
print('d=4: W^2 = q2            ', mp.nstr((g(S)-m(S))**2, 15), mp.nstr(q2(S), 15))
