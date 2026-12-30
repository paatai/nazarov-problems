# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, proof of Theorem 1.1: numerical check of the identities (1), (2).
# (i) p = C omega Q with the partial fractions; (ii) Q(x) = -2 int e^{xs} W(s) G(s) ds near both ends of the domain |x-b_j| < 2 pi;
# (iii) the version with multiplicities (double point b): Phi = sum_kappa rho_kappa(s)..., tau = -y sum_kappa rho_kappa(s)/(y+zeta_kappa).
import sys, random
sys.path.insert(0, '/tmp/pylib')
import mpmath as mp
mp.mp.dps = 30
rnd = random.Random(7)
def C(): return mp.mpc(rnd.gauss(0, 1), rnd.gauss(0, 1))
worst = 0
for t in range(12):
    k = rnd.choice([2, 3, 4]); N = rnd.choice([1, 2, 3])
    a = sorted(rnd.uniform(.03, .47) for _ in range(k//2))
    K = [-v for v in a]+([0] if k % 2 else [])+a; K = [mp.mpf(v) for v in K]
    b = sorted(rnd.uniform(0.1, 6.1) for _ in range(N))
    c = [[C() for _ in K] for _ in b]
    for row in c: row[-1] = -sum(row[:-1])
    zeta = [mp.expjpi(2*v) for v in K]
    Z = lambda y: mp.re(mp.fprod(y+z for z in zeta))
    pj = lambda j, y: mp.fsum(c[j][i]*mp.fprod(y+zeta[l] for l in range(k) if l != i) for i in range(k))
    Q = lambda x: mp.fsum(c[j][i]*mp.exp(1j*K[i]*(x-b[j]))/mp.sin((x-b[j])/2) for j in range(N) for i in range(k))
    def WG(s):              # W G, for s > 0 in the stable form p_j = -(1/y) sum c zeta prod(y+zeta')
        y = mp.exp(2*mp.pi*s)
        if s <= 0:
            return y/Z(y)*mp.fsum(mp.exp(-b[j]*s)*pj(j, y) for j in range(N))
        return -mp.fsum(mp.exp(-b[j]*s)*mp.fsum(c[j][i]*zeta[i]/(y+zeta[i]) for i in range(k)) for j in range(N))
    for x in (max(b)-2*mp.pi+0.6, mp.mpf('3.3'), min(b)+2*mp.pi-0.6):
        v = -2*mp.quad(lambda s: mp.exp(x*s)*WG(s), [-90, -40, -20, -10, -5, -2, -1, -.5, 0, .5, 1, 2, 5, 10, 20, 40, 90])
        e = abs(v-Q(x))/(1+abs(Q(x))); worst = max(worst, e)
print('single points: largest relative error of Q = -2 int e^{xs} W G ds:', mp.nstr(worst, 5))
# double point at 0:  Phi(u) = sum_kappa e^{i kappa u}(c0 s(u) + c1 s'(u)), s = 1/sin(u/2), analytic at 0 iff sum_kappa rho_kappa = 0
worst = 0
for t in range(8):
    k = rnd.choice([2, 3, 4]); a = sorted(rnd.uniform(.05, .45) for _ in range(k//2))
    K = [mp.mpf(v) for v in [-v for v in a]+([0] if k % 2 else [])+a]
    c0 = [C() for _ in K]; c1 = [C() for _ in K]
    # rho_kappa(s) = 2 c0 - 2 c1 (i kappa - s) = 2 c0 + 2 c1 (s - i kappa); conditions: sum c1 = 0, sum (c0 - i kappa c1) = 0
    c1[-1] = -sum(c1[:-1]); c0[-1] = 0; c0[-1] = -(sum(c0)-1j*sum(K[i]*c1[i] for i in range(k)))
    s_ = lambda u: 1/mp.sin(u/2); ds = lambda u: -mp.cos(u/2)/(2*mp.sin(u/2)**2)
    Phi = lambda u: mp.fsum(mp.exp(1j*K[i]*u)*(c0[i]*s_(u)+c1[i]*ds(u)) for i in range(k))
    def tau(s):
        y = mp.exp(2*mp.pi*s)
        if s <= 0:
            return -y*mp.fsum(2*(c0[i]+c1[i]*(s-1j*K[i]))/(y+mp.expjpi(2*K[i])) for i in range(k))
        return mp.fsum(2*mp.expjpi(2*K[i])*(c0[i]+c1[i]*(s-1j*K[i]))/(y+mp.expjpi(2*K[i])) for i in range(k))
    for u in (mp.mpf('-5.5'), mp.mpf('-1.2'), mp.mpf('0.7'), mp.mpf('5.6')):
        v = mp.quad(lambda s: mp.exp(u*s)*tau(s), [-90, -40, -20, -10, -5, -2, -1, -.5, 0, .5, 1, 2, 5, 10, 20, 40, 90])
        worst = max(worst, abs(v-Phi(u))/(1+abs(Phi(u))))
print('double point: largest relative error of Phi = int e^{us} tau ds:', mp.nstr(worst, 5))
