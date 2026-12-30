# Curated by Paata Ivanisvili
# Controls for n121_sec95_integer.py (tests, not a proof): (1) the box bounds against exact values at random points; (2) negative controls.
import random, sys, math
sys.path.insert(0, '.')
import n121_sec95_integer as M
import mpmath as mp
mp.mp.dps = 30
ONE = M.ONE
def lamf(D): return (mp.pi/3)/(mp.sqrt(D*D-1)/2 + D*D/2*mp.asin(1/mp.mpf(D)))
def Psi(V, t): return t*mp.atan(V/t) if t > 0 else mp.mpf(0)
def Phi(m, l):
    c = mp.sqrt(1/l-1) if l < 1 else mp.mpf(0); X = max(m, c); return mp.atan(X)-l*X
def E911(D, m, V, t): l = lamf(D); return Phi(m, l)+Psi(V, t)-Psi(V+m, 1-t)-l*(t*t*V-(1-t*t)*m)-mp.pi/3*(D-1)
def E912(m, V, t): return Psi(V, t)-Psi(V+m, 1-t)+mp.atan(m)-t*t*(V+m)-mp.pi/3*(mp.sqrt(1+m*m)-1)
def Lam(V, t): return mp.atan(t*t*V)+Psi(V, 1-t)-Psi(V, t)
random.seed(7)
f = lambda X: mp.mpf(X)/ONE
# (1) a box for which the program says True must not contain a point that violates the inequality; test many small random boxes
def rbox(lims, w):
    b = []
    for lo, hi in lims:
        a = lo + (hi-lo)*random.random(); c = min(hi, a + w*(hi-lo)*random.random()+1e-6)
        b += [int(a*ONE), int(c*ONE)]
    return tuple(b)
stat = {}
for name, bound, lims, E in [("911", M.bound911, [(1.2, 3), (0, 2.9), (0, 20), (0, 1)], E911), ("912", M.bound912, [(0, 0.664), (0, 10), (0, 1)], E912),
                             ("Lam", M.boundLam, [(0.0469, 0.9), (0.5, 0.9)], lambda V, t: -Lam(V, t))]:
    viol = tested = true = 0
    for _ in range(6000):
        b = rbox(lims, 10**random.uniform(-3, 0)); r = bound(b)
        if r is not True: continue
        true += 1
        for _ in range(4):
            p = [f(random.randint(b[2*i], b[2*i+1])) for i in range(len(b)//2)]
            if name == "911" and p[1]**2 > p[0]**2-1: continue
            tested += 1
            if E(*p) >= 0: viol += 1
    print(name, "boxes accepted:", true, "points:", tested, "violations:", viol)
# (2) negative controls: right side multiplied by 1-eps / shifted must fail
best = (-9, None)
for _ in range(60000):
    D = 1.2+1.8*random.random()**3; m = math.sqrt(D*D-1)*random.random(); V = 6*random.random()**2; t = random.random()
    e = float(E911(D, m, V, t))
    if e > best[0]: best = (e, (D, m, V, t))
print("largest value of (left-right) of (9.11) in random points:", best)
# negative controls: with a right side that is too small the branch and bound must end with FAILED
orig = M.PI3_lo
Q = M.Q
D12 = 12*ONE//10
for shift in (0.09, 0.11):
    M.PI3_lo = lambda x, s=shift: orig(x) - int(s*ONE)
    print("(9.11) with the right side reduced by", shift, end=": "); M.prove("control", M.bound911, [(D12, Q(5, 4), 0, Q(3), 0, Q(20), 0, ONE)], [lambda b: 1]*4, 400000)
M.PI3_lo = lambda x: orig(x)*9//10
print("(9.12) in the box m in [1/64,85/128] with 0.9*pi/3:", end=" "); M.prove("control", M.bound912, [(Q(1, 64), Q(85, 128), 0, Q(10), 0, ONE)], [lambda b: 1]*3, 400000)
M.PI3_lo = lambda x: -orig(x)
print("(9.12) with the sign of the right side changed:", end=" "); M.prove("control", M.bound912, [(Q(1, 64), Q(85, 128), 0, Q(10), 0, ONE)], [lambda b: 1]*3, 400000)
M.PI3_lo = orig
