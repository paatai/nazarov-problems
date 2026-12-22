# Curated by Paata Ivanisvili
"""Paper audit 1, own checks written from the printed formulas only (nothing taken from code/ or from the target folder).
Exact part: Proposition 1.4(a) in the squared sides, (2.4)/(2.5), the algebra in Lemma 2.3.
Numerical part (evidence only): Lemma 2.2, Lemma 5.1, Lemma 5.2, the size bounds of Lemma 3.2(a), formula (8.4)."""
import itertools
import mpmath as mp
import numpy as np
import sympy as sp

rng = np.random.default_rng(56)

# ---------------------------------------------------------------- exact: Proposition 1.4(a)
P, Q, R, D2 = sp.symbols("P Q R D2", positive=True)            # D2 = Delta^2 = (2 area)^2
heron = (2*(P*Q+Q*R+R*P)-(P**2+Q**2+R**2))/4


def cosv(a, b, c):                                              # sides with squares a, b at the vertex, c opposite;
    return (a+b-c)/2                                            # returns (product of the two sides) * cosine


# cos(beta-gamma) = cos beta cos gamma + sin beta sin gamma; everything over the common denominators
# cos(alpha) = (P+Q-R)/(2pq), cos(beta) = (P+R-Q)/(2pr), cos(gamma) = (Q+R-P)/(2qr), sin's = Delta/(product of sides)
def B3(P, Q, R, D2):                                            # cos(alpha) cos(beta-gamma)/(pqr)^2 = [..]/(PQR)^2 * R^-1 ...
    ca = cosv(P, Q, R)                                          # pq cos(alpha)
    cbcg = cosv(P, R, Q)*cosv(Q, R, P)                          # (pr)(qr) cos(beta) cos(gamma) = pq R cos cos
    sbsg = D2                                                   # (pr)(qr) sin sin = pq R sin sin = Delta^2
    return ca*(cbcg+sbsg)/(P*Q*R)/(P*Q*R)                       # pq * pq R = PQR


S = B3(P, Q, R, heron)+B3(P, R, Q, heron)+B3(Q, R, P, heron)
T = cosv(P, Q, R)/(P*Q)**2+cosv(P, R, Q)/(P*R)**2+cosv(Q, R, P)/(Q*R)**2      # (pq)^-3 cos = (pq cos)/(PQ)^2
print("Proposition 1.4(a), order 3, exact:", sp.simplify(S-T) == 0)
print("(3.1) exact:", sp.simplify(B3(P, Q, R, heron)-((P+Q)*heron/(P*Q*R)**2-1/(P*Q*R))) == 0)

# ---------------------------------------------------------------- exact: E from the logarithm, d = 4
y = sp.symbols("y1:5", real=True)
z = sp.symbols("z1:5", real=True)
r2 = sum((a-b)**2 for a, b in zip(y, z))
L = sp.log(r2)
inner = sum(b*sp.diff(L, b) for b in z)
E1 = -sum(a*sp.diff(inner, a) for a in y)
yz = sum(a*b for a, b in zip(y, z))
yd = sum(a*(a-b) for a, b in zip(y, z))
zd = sum(b*(a-b) for a, b in zip(y, z))
E2 = 2*yz/r2-4*yd*zd/r2**2
pt = {v: sp.Rational(int(rng.integers(-9, 10)), int(rng.integers(1, 7))) for v in y+z}
print("(2.4) at a random rational point:", sp.simplify((E1-E2).subs(pt)) == 0)
l, d, tau = sp.symbols("l d tau")
print("algebra in Lemma 2.3:", sp.expand((l+d-2)*((l-1)**2+tau**2)+l*((l+d-1)**2+tau**2)-(2*l+d-2)*(tau**2+l*(l+d-2)+1)) == 0)

# ---------------------------------------------------------------- numerical: Lemma 2.2 by quadrature
mp.mp.dps = 20


def Elog(t, c):                                                 # E(t,c) from (2.5): pq = 1, r^2 = 2cosh t - 2c
    r2 = 2*mp.cosh(t)-2*c
    # y = e^{t/2} omega, z = e^{-t/2} e
    y2, z2 = mp.e**t, mp.e**(-t)
    return 2*c/r2-4*(y2-c)*(c-z2)/r2**2


def gegen(l, d, c):
    return mp.gegenbauer(l, mp.mpf(d-2)/2, c)/mp.gegenbauer(l, mp.mpf(d-2)/2, 1)


def Ehat(l, d, tau):
    sph = 2*mp.pi**(mp.mpf(d-1)/2)/mp.gamma(mp.mpf(d-1)/2)       # area of S^{d-2}
    f = lambda t, th: Elog(t, mp.cos(th))*gegen(l, d, mp.cos(th))*mp.sin(th)**(d-2)*mp.cos(tau*t)
    # polar coordinates about (0,0) remove the singularity for |t|<=1
    g = lambda rho, ph: rho*f(rho*mp.sin(ph), rho*mp.cos(ph)) if rho*mp.cos(ph) < mp.pi else mp.mpf(0)
    I1 = mp.quad(lambda ph: mp.quad(lambda rho: g(rho, ph), [0, 1]), [0, mp.pi/2])
    # rest of the strip: theta in (0,pi), t>0, outside the quarter disc
    I2 = mp.quad(lambda t: mp.quad(lambda th: f(t, th), [mp.sqrt(max(0, 1-t*t)), 1, mp.pi]), [0, 0.5, 1])
    I3 = mp.quad(lambda t: mp.quad(lambda th: f(t, th), [0, 1, mp.pi]), [1, 2, 4, 8, 16, 40])
    return 2*sph*(I1+I2+I3)


def Eform(l, d, tau):
    S = 2*mp.pi**(mp.mpf(d)/2)/mp.gamma(mp.mpf(d)/2)
    return 2*mp.pi**d/S*tau**2*abs(mp.gamma((l+1j*tau)/2)/mp.gamma((l+d+1j*tau)/2))**2


mp.mp.dps = 12
for (dd, ll, tt) in [(4, 0, 0.7), (4, 1, 1.3), (5, 2, 0.4), (7, 3, 2.1)]:
    a, b = Ehat(ll, dd, tt), Eform(ll, dd, tt)
    print("Lemma 2.2: d=%d l=%d tau=%.1f  quadrature %s  formula %s" % (dd, ll, tt, mp.nstr(a, 9), mp.nstr(b, 9)))

# ---------------------------------------------------------------- numerical: Lemmas 5.1, 5.2, 3.2(a)
mp.mp.dps = 40


def ck(a, n):
    c = [mp.mpf(1)]
    for k in range(1, n):
        c.append(c[-1]*(a+k-1)/k)
    return c


def G(c, a):
    return 4*c*(1-c*c)**(-a)


def tri(p, q, al):                                              # sides p, q at x with the angle al; r and the angles at y, z
    r = mp.sqrt(p*p+q*q-2*p*q*mp.cos(al))
    be = mp.atan2(q*mp.sin(al), p-q*mp.cos(al))
    ga = mp.pi-al-be
    return r, be, ga


print("Lemma 5.2: sup of |Sigma_G-Sigma_Gn| n^(1/2) (pq)^s (q/p)(sin al)^(s-2) over random triangles with p shortest")
for s in (mp.mpf("3.2"), mp.mpf("4.5"), mp.mpf("7.5"), mp.mpf("15.5")):
    a = (s-3)/2
    row = []
    for n in (1, 4, 16, 64, 256):
        c = ck(a, n)
        best = mp.mpf(0)
        for _ in range(250):
            q = mp.mpf(10)**(rng.uniform(0, 4))
            al = mp.mpf(10)**(-rng.uniform(0, 5))*mp.mpf("1.5")
            if rng.random() < .5:
                al = mp.pi-al
            r, be, ga = tri(mp.mpf(1), q, al)
            if r < 1:
                continue
            Dn = lambda x: G(mp.cos(x), a)-4*mp.cos(x)*mp.polyval(c[::-1], mp.cos(x)**2)
            v = abs(q**(-s)*Dn(al)+r**(-s)*Dn(be)+(q*r)**(-s)*Dn(ga))*mp.sqrt(n)*q**(s+1)*mp.sin(al)**(s-2)
            best = max(best, v)
        row.append(mp.nstr(best, 4))
    print("   s=%s  n=1,4,16,64,256: %s" % (mp.nstr(s, 4), "  ".join(row)))

print("Lemma 3.2(a): sup of |B_x| divided by the printed bounds")
for s in (3.5, 5.5, 12.5):
    b1 = b2 = 0.
    for _ in range(4000):
        q = np.exp(rng.uniform(-8, 8)); al = np.pi*rng.random() if rng.random() < .5 else 10**(-rng.uniform(0, 6))
        r = np.sqrt((1-q)**2+4*q*np.sin(al/2)**2)
        Del = q*np.sin(al)
        be = np.arctan2(q*np.sin(al), 1-q*np.cos(al)); ga = np.arctan2(np.sin(al), q-np.cos(al))
        B = 4*Del**(3-s)*np.cos(al)*np.cos(be-ga)/(q*r)**2
        if np.exp(-1) <= 1/q <= np.e:
            b1 = max(b1, abs(B)/(r**(1-s)*np.sin(be)**(3-s)))
        else:
            b2 = max(b2, abs(B)/(q**(-s)*min(q, 1/q)*np.sin(al)**(3-s)))
    print("   s=%.1f: %.3f  %.3f" % (s, b1, b2))
