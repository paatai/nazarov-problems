# Curated by Paata Ivanisvili
# N121, audit 2: own derivation of the three constants from first order conditions (written before the text PLANE_1.md was seen).
# (5): chord D=1 below, upper arc with radius of curvature L/(2 pi)+B/cos^2(theta), |theta|<=phi (J = -1/2 int M^2 cos is concave in the upper normals).
# (1): R=1, o=0, contact points +-(1,0): chord, then a segment from (1,0) to a point P at height 3g/2, then an elastica
#      kappa = lam (y-g), lam = L/(A g), tangent to the unit circle at (sin a, cos a), then the circle.  g = height of the centroid.
from mpmath import mp, mpf, sin, cos, tan, log, pi, quad, findroot, sqrt, asin, acos, diff
mp.dps = 30
def case5(phi):
    G = log((1+sin(phi))/cos(phi))
    # L(1-phi/pi)-2B tan(phi) = 1,  L sin(phi)/pi + 2 B G = 1
    a, b, c, d = 1-phi/pi, -2*tan(phi), sin(phi)/pi, 2*G; det = a*d-b*c; L = (d-b)/det; B = (a-c)/det
    M1 = lambda t: B*tan(t); M2 = lambda t: B*tan(phi)+L*(phi-t)/(2*pi)
    J = -(quad(lambda t: M1(t)**2*cos(t), [0, phi])+quad(lambda t: M2(t)**2*cos(t), [phi, pi/2, pi])); return J/L, L, B
f = lambda p: case5(p)[0]; p = findroot(lambda x: diff(f, x), mpf('1.02')); v, L, B = case5(p)
print('case (5): phi =', p, '=', p*180/pi, 'deg; |s-b|/D =', v, '; twice =', 2*v, '; L/D =', L, ' B =', B)
def body(g, lam, a):
    C = cos(a)-lam*(cos(a)-g)**2/2; yP = 3*g/2; cP = C+lam*(yP-g)**2/2; tP = acos(cP)
    # elastica from Q=(sin a,cos a) down to P: dx = cot(theta) d(-y), cos theta = C+lam (y-g)^2/2
    ct = lambda y: C+lam*(y-g)**2/2
    xP = sin(a)+quad(lambda y: ct(y)/sqrt(1-ct(y)**2), [yP, cos(a)]); xZ = xP+yP*cP/sqrt(1-cP**2)
    ell = yP/sqrt(1-cP**2); Lel = quad(lambda y: 1/sqrt(1-ct(y)**2), [yP, cos(a)]); L = 2+2*(a+Lel+ell)
    # area and moment by horizontal slices: x(y)
    X = lambda y: sin(a)+quad(lambda t: ct(t)/sqrt(1-ct(t)**2), [y, cos(a)])
    Ac = a-sin(a)*cos(a); Mc = 2*sin(a)**3/3
    A = Ac+2*quad(X, [yP, cos(a)])+(xP+xZ)*yP; S = Mc+2*quad(lambda y: y*X(y), [yP, cos(a)])+2*(xP*yP**2/2+(xZ-xP)*yP**2/6)
    return xZ, A, S/A, L, tP, xP, yP
mp.dps = 18
F = lambda g, lam, a: (lambda r: (r[0]-1, r[2]-g, lam-r[3]/(r[1]*g)))(body(g, lam, a))
sol = findroot(F, (mpf('.42'), mpf('8'), mpf('.8')), tol=1e-26, maxsteps=60) if False else None
import itertools
for st in itertools.product((.38, .42, .45), (6., 9., 12.), (.5, .8, 1.0)):
    try:
        sol = findroot(F, tuple(mpf(t) for t in st), tol=1e-24, maxsteps=40); g, lam, a = sol
        if 0 < g < 1 and 0 < a < pi/2:
            r = body(g, lam, a); print('case (1): g =', g, ' lam =', lam, ' a =', a, ' |c-o|/w =', g*pi/r[3], ' L =', r[3], ' A =', r[1], ' P =', r[5], r[6], ' theta_P =', r[4]); break
    except Exception as ex: pass
