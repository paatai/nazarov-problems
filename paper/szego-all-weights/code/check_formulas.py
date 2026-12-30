# Curated by Paata Ivanisvili
# Evidence only; no proof in the paper depends on this program.
# (1) Expansion (6.6) of Psi_A for A = x^2.  (2) Linear part (Theorem 1.3) for A = (x-2)^2, a case with A(2) = 0.
# (3) Psi_W(a) = a/(1+|a|) for W = 1-cos(theta).
import mpmath as mp
mp.mp.dps = 40
def nxt(c, q, p, guess):
    """A = (x-2c)^2, state (q,p): solve the system of Proposition 6.1(b), k = 1, and return (rho data, next pair)."""
    n0, n1, n2 = 1+4*c*c, -4*c, 2+4*c*c           # moments of A*sigma_0
    c1, c2 = q, p*p+q*q
    K = lambda z: (1+4*c*c)*z-4*c*z**2+z**3
    def F(l1, l2):
        l = mp.mpc(l1, l2); z = (l-mp.sqrt(l-2)*mp.sqrt(l+2))/2
        r = n0/(c2-2*l1*c1+abs(l)**2); e = r*(mp.conj(l)-q)-K(z)
        return [e.real, e.imag]
    s = mp.findroot(F, guess, tol=1e-30); l1, l2 = s[0], s[1]
    r = n0/(c2-2*l1*c1+l1**2+l2**2); a = l1**2+l2**2
    c3 = n1/r+2*l1*c2-a*c1; c4 = n2/r+2*l1*c3-a*c2
    q1 = (c3-q**3-2*q*p*p)/p**2
    p2 = mp.sqrt((c4-(q*q+p*p)**2-p*p*(q+q1)**2)/p**2)
    return (l1, l2), q1, p2
print('(1) A = x^2: max over directions of |error|/R^3')
for R in ('0.1', '0.01', '0.001'):
    R = mp.mpf(R); m = [0, 0]
    for i in range(1, 24):
        th = mp.pi*i/12-mp.pi+mp.mpf('0.05'); q, t = R*mp.sin(th), R*mp.cos(th); p = mp.sqrt(1+t)
        (l1, l2), q1, p2 = nxt(mp.mpf(0), q, p, (q/2, (t+R)/2))
        if l2 <= 0: continue
        m[0] = max(m[0], abs(q1+q*(1-R/2))/R**3); m[1] = max(m[1], abs(p2**2-1+t*(1-R/2)-(t*t-q*q)/2)/R**3)
    print('   R =', mp.nstr(R, 3), [mp.nstr(v, 5) for v in m])
print('(2) A = (x-2)^2: |next pair - linear part|/|s-s0| (b = (z-1)^2)')
for th in (4.2, 4.8, 5.4, 6.0, 0.3):             # decreasing data: rho_s has no real zero for small |s-s0|
    e = mp.mpf('1e-2'); g = (2+e**(mp.mpf(1)/3)/9, e**(mp.mpf(1)/3)/3); out = []; n = 0
    while e > mp.mpf('0.9e-6'):
        x1, x2 = e*mp.cos(th), e*mp.sin(th)
        (l1, l2), q1, p2 = nxt(mp.mpf(1), x1, 1+x2/2, g)
        l2 = abs(l2)                             # the conjugate of a solution is a solution
        assert l2 > e
        if n % 10 == 0:
            x3, x4 = q1, 2*(p2-1); out.append(mp.nstr(mp.sqrt((x3-2*x2+x1)**2+(x4-3*x2+2*x1)**2)/e, 3))
        h = mp.mpf(10)**(-mp.mpf(1)/10); k = h**(mp.mpf(1)/3)      # continuation in e
        g = (2+(l1-2)*k, l2*k); e *= h; n += 1
    print('   direction', th, ' |s-s0| = 1e-2,...,1e-6:', out)
print('(3) W = 1-cos: Psi_W(a)-a/(1+|a|)')
for a in (mp.mpc('0.3', '0.4'), mp.mpc('-0.9', '0.1'), mp.mpc('0.01', 0)):
    X = 1/(2*(1-abs(a))); x = mp.sqrt(X); y = -1/(2*x); B = a*x
    f = lambda z: B/(x+y*z)
    err = max(abs(abs(x+y*mp.expj(t))**2-(1-mp.cos(t))-abs(B)**2) for t in (0, 1, 2, 3))
    print('   ', mp.nstr(-B*y/x**2/(1-abs(a)**2)-a/(1+abs(a)), 3), 'factorization error', mp.nstr(err, 3), 'outer:', x >= abs(y))
