# Curated by Paata Ivanisvili
# Hostile audit, s = 2 (N055): formulas (5), (7), (10) and the bound (4) on a SINGULAR measure, the area measure nu of the unit sphere S^2 in R^3 (s = 2, growth r^2).
# X_h = K_{2-h}*nu = 2 pi 2^h/(1+h) x on the sphere, so ||X_h||^2 = 4 pi (2 pi 2^h/(1+h))^2 -> 16 pi^3 = int |p.v.|^2.
# At x in S^2 only the zonal harmonics occur; the sum of squares (7) has to be Q_x = (2 pi 2^h/(1+h))^2, that is sum_l (2l+1) int beta_l |I_l(h-i xi)|^2 d xi = 4 pi/(1+h)^2.
from mpmath import mp, mpf, mpc, gamma, loggamma, pi, sqrt, quad, exp, im, log
import random, math
mp.dps = 18
def beta_l(l, d, s, xi):
    C1 = pi**(mpf(d)/2)*gamma((d+1-s)/2)/gamma((s-1)/2); z = mpc(0, xi)
    k = exp(loggamma((l+s+z)/2)-loggamma((l+d-s-z)/2)-loggamma((l+d+1+z)/2))*gamma((l-1-z)/2); return C1*xi*im(k)/(2*pi*(s-1))
def I2(l, z): return abs(sqrt(pi)*mpf(2)**(-z)*gamma(z)/(gamma((z+1-l)/2)*gamma((z+l+2)/2)))**2
print('Curated by Paata Ivanisvili')
for h in (mpf('.4'), mpf('.1')):
    tot = mpf(0); part = []
    for l in range(0, 41):
        tot += (2*l+1)*2*quad(lambda x: beta_l(l, 3, 2-h, x)*I2(l, mpc(h, -x)), [1e-8, h/2, h, 3*h, 1, 3, 8, 20, 60, 200])
        if l in (0, 1, 2, 5, 10, 20, 40): part.append((l, mp.nstr(tot, 8)))
    print('h=%s: partial sums over l %s; exact value 4 pi/(1+h)^2 = %s' % (mp.nstr(h, 3), part, mp.nstr(4*pi/(1+h)**2, 8)))
# Step 4: quotient |Sigma| / bound for random triangles, own implementation, d = 4
random.seed(4)
def Sig(P, s, ka):
    def K(u): r = math.sqrt(sum(t*t for t in u)); return [t*r**(-s-1) for t in u], r
    S = 0
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        k1, r1 = K([p-q for p, q in zip(P[a], P[b])]); k2, r2 = K([p-q for p, q in zip(P[a], P[c])]); S += sum(p*q for p, q in zip(k1, k2))*(math.cosh(ka*math.log(r1/r2))-1)
    return S
worst = 0
for t in range(60000):
    h = random.choice([.3, .1, .01, .001]); ka = h*random.uniform(-1, 1); s = 2-h; e = 10**random.uniform(-5, 0); x = [random.gauss(0, 1) for _ in range(4)]; y = [random.gauss(0, 1) for _ in range(4)]; z = [p+e*random.gauss(0, 1) for p in y]
    D = sorted(math.dist(p, q) for p, q in ((x, y), (y, z), (x, z))); m, M = D[0], D[2]
    if abs(ka) > 1e-9: worst = max(worst, abs(Sig((x, y, z), s, ka))/(ka*ka*(1+math.log(M/m))**2*(M/m)**abs(ka)*M**(-s-1)*m**(1-s)))
print('Step 4: largest quotient |Sigma|/(kappa^2 (1+log)^2 (M/m)^|kappa| M^(-sigma-1) m^(1-sigma)) in 60000 triangles: %.3f' % worst)
