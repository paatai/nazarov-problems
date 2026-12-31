# Curated by Paata Ivanisvili
"""Random test of the supersolution (8.1) of constructor_A.md (Q near 1, dyadic cubes in R^d), in multiprecision arithmetic.
Tests: (A) midpoint concavity on admissible segments (all scales), (B) diagonal and the line u = 1, (C) with p+ > 0 for admissible
jumps with probability 1/N, N = 2^d;  and the entropy inequality of Lemma 5.
usage: python3 check_near_one.py d eps L nsamples seed [factor]     (kappa = 2^(-L); K is multiplied by factor, default 1)"""
import sys, random
import mpmath as mp
d, eps, L, NS, seed = int(sys.argv[1]), mp.mpf(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
fac = mp.mpf(sys.argv[6]) if len(sys.argv) > 6 else mp.mpf(1); rng = random.Random(seed); N = 2**d; mp.mp.dps = 30
ph0 = lambda x: x*mp.log(x)-x+1; ph2 = lambda x: x-1-mp.log(x); Kd = (N-1)/mp.log(N)
grid = [1+mp.mpf(2)**(j/8.) for j in range(-96, 97)]
J0 = lambda s: ph0(s*s)/N-ph0(1+(s*s-1)/N)-mp.log(N)/N*(s-1)**2; J2 = lambda s: mp.log(1+(s*s-1)/N)-mp.log(s*s)/N
A = max(0, max(-J0(s)/J2(s) for s in grid)); A = mp.mpf(0) if A < mp.mpf(10)**-9 else A*mp.mpf('1.05')
phs = lambda w: w-mp.log(1+w)+A*(mp.log(1+w)-w/(1+w))                      # phi*(1+w)
C2 = max((mp.log(1+w)+A*w/(1+w))**2/phs(w) for w in [mp.mpf(2)**(j/4.) for j in range(-40, 120)])*mp.mpf('1.01'); C1 = 3*C2*Kd
m5 = mp.inf
def solve(q):                                                              # phi*(1+w) = q
    w = mp.sqrt(2*q/(1+A)) if q < 1 else q+mp.log(1+q)
    for _ in range(200):
        dw = (phs(w)-q)/(w/(1+w)*(1+A/(1+w))); w = w-dw if dw < w else w/2
        if abs(dw) < w*mp.mpf(10)**(-int(.55*mp.mp.dps)): break
    return w
for it in range(3000):
    s = 1+mp.mpf(2)**rng.uniform(-12, 12); x = s*s; w = solve((s-1)**2/Kd); om = 1+w; xi = 1+w*rng.choice([0, rng.random(), mp.mpf(2)**-rng.uniform(0, 20), 1])
    f = lambda t: ph0(t)+A*ph2(t); fp = mp.log(om)+A*(1-1/om); m5 = min(m5, (f(x)/N+(1-mp.mpf(1)/N)*(f(om)+fp*(xi-om))-f(x/N+(1-mp.mpf(1)/N)*xi))/(s-1)**2)
print("d=%d N=%d K_d=%s A=%s ; Lemma 5: smallest (left-right)/(s-1)^2 in 3000 samples: %s" % (d, N, mp.nstr(Kd, 6), mp.nstr(A, 5), mp.nstr(m5, 4)), flush=True)
mp.mp.dps = int(L*0.30103*3.2)+60
one = mp.mpf(1); kap = one/mp.mpf(2)**L; l = L*mp.log(2); Kd = (N-1)/mp.log(N); dl = Kd*kap*l; K = (1+eps)*Kd*fac
e = eps/(2+2*eps); Cs = 4/(1-e)+6/(2*e*(1-e)); theta = eps/(2*Cs); r = theta*dl
lam, mu, u0 = (1+eps)**6/(1-eps), (1+eps)**3/(1-eps), eps**2/8; c = lam/12; T = 1+(c+3*eps)*dl**2; mm = 2*mp.log(theta*Kd*l/(1+r))-A
def sig(u): return one if u <= 0 else (1-u*u/(4*e*(1-e)) if u <= 2*e else (1-u)/(1-e))
def Gst(u, nu):
    if 2*nu >= 1: return mp.mpf(0)
    if 2*nu <= u*u: return (u-u**4)/12-u*(1-u)*nu+(1-u)*nu*nu
    z = mp.sqrt(2*nu); return u*(1-z)**3*(1+3*z)/12
def G(u, nu): return lam*Gst(u, nu/mu)+eps/2*(1-u)*max(2/eps*min(u, u0)-nu, 0)**2
def h2(u): return eps*u*u/2+(2/eps*u*u if u <= u0 else 2/eps*u0*u0+4/eps*u0*(u-u0))
def h3(u): return h2(u)-eps/2*(1-u)*(2/eps*min(u, u0))**2
def R(u, v):
    a, b = max(u, v), min(u, v)
    if b >= 0: return -c*a**4-h3(a)-h3(b)
    return G(a, -b/dl)-c*a-h2(a) if a >= 0 else mp.mpf(0)
def B(u, v): a, b = max(u, v), min(u, v); return T*a*b if b >= 0 else T*(a-b)*b/(1-b)
def Phi(x, w):                                                             # x = pi/r^2
    if x >= 1+w: return r*r*(ph0(x)+A*ph2(x))
    return r*r*((mp.log(1+w)+A*w/(1+w))*(x-1)-phs(w))
def y(u, v, w): a, b = max(u, 0), max(v, 0); return B(u, v)+dl**2*R(u, v)+kap*K*sig(u)*sig(v)*(2*l*a*b-Phi((a/r+1)*(b/r+1), w))
def W(p): return mp.mpf(0) if p <= 0 else solve(p/((1-C1*kap)*K*r*r))
def ybar(u, v, w): t = 1-T*abs(u-v); return t if max(u, v) >= 1 else min(y(u, v, w), t)
def P2(x): return mp.mpf(2)**x
def pos():                                                                 # a positive number below 1 at a random scale
    k = rng.randrange(6)
    return [lambda: mp.mpf(rng.random()), lambda: P2(-L*rng.uniform(0, 1.3)), lambda: dl*P2(rng.uniform(-14, 6)), lambda: 1-P2(-rng.uniform(0, 30)), lambda: P2(-rng.uniform(0, 14)), lambda: r*P2(rng.uniform(-6, 6))][k]()
def anyx(): return min(pos(), one) if rng.random() < .65 else -rng.choice([dl*rng.uniform(0, 2), dl*P2(rng.uniform(-14, 4)), pos(), 3*pos()])
bad = dict(A=0, B=0, C=0); mn = dict(A=mp.inf, B=mp.inf, C=mp.inf); nC = 0; tiny = mp.mpf(10)**(-mp.mp.dps+20)
def note(k, val, scale, info):
    t = mp.mpf(0) if abs(val) < tiny else val/scale; mn[k] = min(mn[k], t)
    if t < 0:
        bad[k] += 1
        if bad[k] < 4: print("violation", k, mp.nstr(t, 5), [mp.nstr(x, 6) for x in info])
for it in range(NS):
    p = rng.choice([mp.mpf(0), P2(-L*rng.uniform(0, 2.2)), mp.mpf(rng.random())]); w = W(p); top = 1-P2(-60)
    u1, u2, v1, v2 = [min(anyx(), top) for _ in range(4)]
    if rng.random() < .5: u2, v2 = min(u1+abs(u1)*P2(-rng.uniform(0, 12)), top), v1-abs(v1)*P2(-rng.uniform(0, 12))
    if (u1-u2)*(v1-v2) > 0: v1, v2 = v2, v1
    if rng.random() < .4: u2 = u1
    note('A', 2*y((u1+u2)/2, (v1+v2)/2, w)-y(u1, v1, w)-y(u2, v2, w), dl**2, (u1, v1, u2, v2, p))
    t = min(anyx(), top); note('B', y(t, t, w)-kap*p, kap*p+r**4, (t, p)); note('B', y(one, t, w)-1+T*(1-t), dl**2, (t, p))
    vm, up = min(pos(), top), pos(); up = 1+P2(-rng.uniform(0, L)) if rng.random() < .1 else up
    um = min(up, rng.choice([up*rng.random(), up*P2(-rng.uniform(0, 12)), mp.mpf(0), -anyx(), anyx(), up*(1-P2(-rng.uniform(0, 12))), up*(1-one/N)]))
    vp = vm if rng.random() < .6 else vm*rng.choice([rng.random(), 1-P2(-rng.uniform(0, L))]); pp = ybar(up, vp, mp.mpf(0))
    if pp > 0:
        nC += 1; D = ybar(up/N+(1-one/N)*um, vp/N+(1-one/N)*vm, mp.mpf(0))-pp/N-(1-one/N)*ybar(um, vm, W(pp)); note('C', D, kap*pp, (up, vp, um, vm))
print("  eps=%s L=%d factor=%s digits=%d theta=%s m=%s; samples: %d, (C) with p+>0: %d" % (sys.argv[2], L, mp.nstr(fac, 3), mp.mp.dps, mp.nstr(theta, 3), mp.nstr(mm, 3), NS, nC))
print("  violations:", bad, " smallest normalized margins:", {k: mp.nstr(x, 4) for k, x in mn.items()}, flush=True)
