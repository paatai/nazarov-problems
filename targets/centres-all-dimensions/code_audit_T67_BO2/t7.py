# Curated by Paata Ivanisvili
# T67, Theorem 7: independent check in ball arithmetic (python-flint, arb).  The bodies are described by their half-width R(y); area, first moment
# and the Steiner point are computed by rigorous adaptive integration (acb.integral) from the definitions, not from the closed forms of the constructor.
from flint import arb, acb, fmpq, ctx
ctx.prec = 100
q = lambda s: arb(fmpq(*(lambda a, b: (int(a + b), 10 ** len(b)))(*s.split('.')))); one = arb(1); pi = arb.pi(); I = acb(0, 1)


def integ(f, a, b): r = acb.integral(lambda z, an: f(z, an), acb(a), acb(b)); assert r.imag.contains(0); return r.real


def rt(z, an): return z.sqrt(analytic=an)


def report(name, a, H, T, side, mu, arcR, dR, k, D):
    """side: R(y)=a+mu y on [0,T]; arcR on [T,H]; dR(theta) data for the arc"""
    A = 2 * (a * T + mu * T * T / 2 + integ(arcR, T, H)); M = 2 * (a * T * T / 2 + mu * T ** 3 / 3 + integ(lambda z, an: z * arcR(z, an), T, H)); return A, M


# ---- diameter body: R(y) = min(a+mu y, sqrt(1-y^2)-a), 0 <= y <= H = sqrt(1-a^2)
a, mu = q('0.0646'), q('0.5198'); H = (one - a * a).sqrt(); w = one + mu * mu; T = (-2 * a * mu + (4 * a * a * mu * mu + w * (one - 4 * a * a)).sqrt()) / w
print('D: H =', H.str(12), ' T =', T.str(12), ' 2(a+mu T) =', (2 * (a + mu * T)).str(12), ' residual (a+mu T+a)^2+T^2-1 =', ((2 * a + mu * T) ** 2 + T * T - 1).str(5))
# arcs in angles: y = sin(theta), theta from asin T to asin H: x = cos(theta)-a
t0, t1 = T.asin(), H.asin()
A = 2 * (a * T + mu * T * T / 2 + integ(lambda z, an: (z.cos() - a) * z.cos(), t0, t1)); M = 2 * (a * T * T / 2 + mu * T ** 3 / 3 + integ(lambda z, an: (z.cos() - a) * z.cos() * z.sin(), t0, t1))
# Steiner point from the definition s = (1/pi) int h(theta) u(theta) dtheta.  Normals (sin psi, cos psi) [psi measured from the vertical]: pieces of the right half
psi1 = pi / 2 - t1                                                     # normals of the right arc: angle to the horizontal in [t0,t1]
h_top = lambda z: H * z.cos()                                          # support point (0,H) for angle to the vertical in [0, pi/2-t1]
B = (a + mu * T, T); nu = mu.atan()                                    # side: normal direction (1,-mu): angle -atan(mu) to the horizontal
S = integ(lambda z, an: H * z.sin() * z.sin(), t1, pi / 2)             # vertex (0,H), z = angle to the horizontal
S += integ(lambda z, an: (one - a * z.cos()) * z.sin(), t0, t1)        # arc: point (cos z - a, sin z), support value 1 - a cos z
S += integ(lambda z, an: (B[0] * z.cos() + B[1] * z.sin()) * z.sin(), -nu, t0)      # vertex B
S += integ(lambda z, an: (a * z.cos()) * z.sin(), -pi / 2, -nu)        # lower corner (a,0)
s = 2 * S / pi
s2 = H / 2 + (T * mu.atan() - (H * H.asin() + (1 - H * H).sqrt() - T * T.asin() - (1 - T * T).sqrt())) / pi
print('   s from the definition', s.str(12), ' s from the formula of the text', s2.str(12), ' difference contains 0:', (s - s2).contains(0))
l0 = 2 * a; r = lambda k: (6 * M + k * l0 * H * H) / (2 * A + k * l0 * H)
for k in (4, 5, 6, 7, 8): print('   k=%d (s,g: d=%d; s,b: d=%d): r_k = %s, excess over 1/2-1/(k+3): %s' % (k, k + 2, k + 3, r(k).str(9), (s - r(k) / (k + 3) - (arb(1) / 2 - arb(1) / (k + 3))).str(9)))
print('   s-1/2 =', (s - arb(1) / 2).str(9), '  3M-AH =', (3 * M - A * H).str(9))
# diameter: right arc against left arc, points (x,y), (-x',y'): distance^2 <= max over equal heights?  direct: R'(y) on the arcs
print('   slope of the arc at y=T: R\'(T+) = -T/sqrt(1-T^2) =', (-T / (one - T * T).sqrt()).str(9), '  H-T =', (H - T).str(9))
# ---- circumradius body
a, c = q('0.131'), q('0.7543'); h0 = (one - a * a).sqrt(); H = one + h0; T = c + h0; wd = (one - c * c).sqrt(); mu = (wd - a) / T; al, bt = c.asin(), pi / 2
A = 2 * (a * T + mu * T * T / 2 + integ(lambda z, an: z.cos() ** 2, al, bt)); M = 2 * (a * T * T / 2 + mu * T ** 3 / 3 + integ(lambda z, an: (z.sin() + h0) * z.cos() ** 2, al, bt)); nu = mu.atan()
S = integ(lambda z, an: (one + h0 * z.sin()) * z.sin(), al, bt) + integ(lambda z, an: (wd * z.cos() + T * z.sin()) * z.sin(), -nu, al) + integ(lambda z, an: (a * z.cos()) * z.sin(), -pi / 2, -nu); s = 2 * S / pi
s2 = H / 2 + (T * mu.atan() - (one * pi / 2 - c * c.asin() - (1 - c * c).sqrt())) / pi
print('R: H =', H.str(12), ' s from the definition', s.str(12), ' formula', s2.str(12), ' difference contains 0:', (s - s2).contains(0)); l0 = 2 * a; r = lambda k: (6 * M + k * l0 * H * H) / (2 * A + k * l0 * H)
for k in (6, 7, 8, 9, 10): print('   k=%d (s,g: d=%d; s,b: d=%d): r_k = %s, excess over 1-2/(k+3): %s' % (k, k + 2, k + 3, r(k).str(9), (s - r(k) / (k + 3) - (one - arb(2) / (k + 3))).str(9)))
print('   s-1 =', (s - 1).str(9), '  3M-AH =', (3 * M - A * H).str(9), '  side slope mu =', mu.str(9), '  tangent slope of the arc at the junction: -c/w =', (-c / wd).str(6))
