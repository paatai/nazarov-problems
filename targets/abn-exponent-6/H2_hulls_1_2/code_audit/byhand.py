# Curated by Paata Ivanisvili
# HULLS_12_E.md, "(N2) for e <= 1e-14 by hand": all constants, evaluated with 30 digits; true size of Psi(.12;e) for very small e (elliptic integrals).
from mpmath import mp, mpf, sqrt, log, pi, quad, ellipk, ellipf, asin
mp.dps = 40; E = mpf(10)**-14
print('(i) 2*1.01/pi =', mp.nstr(2*1.01/pi, 5), ', 2*1.02/pi =', mp.nstr(2*1.02/pi, 5), '<= .66')
for e in (E, E/10**6, E/10**20):
    w = 2*e*(1+mpf('.66')*sqrt(1+mpf(2)/100)/sqrt(100*e)); print('(ii) e=%s: w/sqrt(e) = %s <= .14; P/sqrt(e) = %s <= .64; 2u-1 <= %s e' % (mp.nstr(e, 3), mp.nstr(w/sqrt(e), 5), mp.nstr(2/pi, 5), mp.nstr(-1+2*mpf('.14')*mpf('.64'), 4)))
m = 2*E; print('(iii) .77*4 = 3.08 <= 3.1; 2*(.66/sqrt(.77)(1+..)+mu^(1/3))/.6944 =', mp.nstr(2*(mpf('.66')/sqrt(mpf('.77'))*(1+m**(mpf(1)/3)/mpf('.77'))+m**(mpf(1)/3))/mpf('.6944'), 6), '<= 2.31; 201 e^(1/3)+3.1*2^(2/3) =', mp.nstr(201*E**(mpf(1)/3)+mpf('3.1')*2**(mpf(2)/3), 6), '<= 8')
Gz = lambda z, t: log((1-z*t+sqrt((1-z*z)*(1-t*t)))/abs(z-t))/pi
print('(iv) pi G(-.44,.76)/pi =', mp.nstr(Gz(mpf('-.44'), mpf('.76')), 6), '> .149; numerator inside Z: log(.8448/2) =', mp.nstr(log(mpf('.4224')), 5), '<= .01; .149 pi =', mp.nstr(mpf('.149')*pi, 5), '> .46; 2*.46*.32 =', 2*.46*.32, '> .29')
f = lambda e: e**(mpf(2)/3)*(log(2/e)+mpf('1.01')); print('     e^(2/3)(ln(2/e)+1.01) at 1e-14 =', mp.nstr(f(E), 5), '< 2e-8; 8 times this =', mp.nstr(8*f(E), 4), '< .29')
# true Psi(.12;e): two intervals [0,.88],[.88+e,1+e]; h' = (x-c1)(x-c2)/sqrt(R)
def Psi(e, m=mpf('.12')):
    a1, b1, a2, b2 = mpf(0), 1-m, 1-m+e, 1+e
    def I(i, k):   # int over block i of x^k/sqrt|R|, x = a+L sin^2
        L = b1-a1 if i == 1 else b2-a2
        def g(ph):
            s, c = mp.sin(ph)**2, mp.cos(ph)**2
            if i == 1: x = L*s; r = (L*c+e)*(L*c+e+m)
            else: x = a2+L*s; r = (L*s+e)*(L*s+e+1-m)
            return 2*x**k/sqrt(r)
        z = sqrt(e); p = []; x = z
        while x < pi/4: p.append(x); x *= 30
        P = [mpf(0)]+p+[pi/4, pi/2] if i == 2 else [mpf(0), pi/4]+[pi/2-y for y in p[::-1]]+[pi/2]
        return quad(g, P)
    A = mp.matrix([[I(1, 1), I(1, 0)], [I(2, 1), I(2, 0)]]); B = mp.matrix([-I(1, 2), -I(2, 2)]); q = mp.lu_solve(A, B); c = (-q[0]-sqrt(q[0]**2-4*q[1]))/2; ph0 = asin(sqrt(c/(1-m))); L = 1-m
    val = quad(lambda ph: 2*((L*mp.sin(ph)**2)**2+q[0]*L*mp.sin(ph)**2+q[1])/sqrt((L*mp.cos(ph)**2+e)*(L*mp.cos(ph)**2+e+m)), [0, ph0/2, ph0]); return 1-2*abs(val)
for e in (mpf(10)**-14, mpf(10)**-20, mpf(10)**-40): mp.dps = 90; p = Psi(e); print('Psi(.12;%s) = %s; lower bound (iv): %s; Psi (ln(2/e)+1.01) = %s' % (mp.nstr(e, 2), mp.nstr(p, 6), mp.nstr(mpf('.29')/(log(2/e)+mpf('1.01'))-e, 6), mp.nstr(p*(log(2/e)+mpf('1.01')), 5)))
C = 2*sqrt(mpf('.12')*mpf('.88'))*log((1+sqrt(1-mpf('.76')**2))/mpf('.76')); print('limit of Psi(.12;e) ln(1/e), e -> 0: C = 2 u_I(z) pi G_I(centre,z) =', mp.nstr(C, 6), '; Phi_0 = .000933256: Xi(e) >= Phi_0 for every e > 0 with the step function Phi, so (N2) fails as soon as ln(1/e) > C/Phi_0 =', mp.nstr(C/mpf('.000933256'), 5), ', e < 10^-', mp.nstr(C/mpf('.000933256')/log(10), 5))
