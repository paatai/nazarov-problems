"""Paper audit 2: identities and numerical constants used in the proofs of
"One force, one solution in weak disorder" (exact or symbolic where possible)."""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

ok = True
def test(name, cond):
    global ok
    ok &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)

# (2.3) heat kernel under a shear, scalar case
x, y, a, s, t, s0 = sp.symbols('x y a s t s0', real=True)
xh, yh = x - a*(s - s0), y - a*(t - s0)
E1 = -(y - x)**2/(2*(t - s))
E2 = -(yh - xh)**2/(2*(t - s)) - a*(yh - xh) - a**2*(t - s)/2
test("(2.3) shear of the heat kernel", sp.simplify(E1 - E2) == 0)

# Step 2 of (W2): density of the bridge near its ends with respect to two free paths
T, tau, g1, g2 = sp.symbols('T tau g1 g2', positive=True)
lhs = -g1**2/(2*tau) - (g2 - g1)**2/(2*(T - 2*tau)) - g2**2/(2*tau) + g1**2/(2*tau) + g2**2/(2*tau)
test("(W2) Step 2, exponent of the density", sp.simplify(lhs + (g2 - g1)**2/(2*(T - 2*tau))) == 0)

# Lemma 5.4: Gaussian exponent for z = -D0*v
D0, v = sp.symbols('D0 v', positive=True)
lhs = -(y + D0*v)**2/(2*(D0 + t)) + D0*v**2/2
rhs = (-y*v + v**2*t/2)*D0/(D0 + t) - y**2/(2*(D0 + t))
test("Lemma 5.4, Gaussian exponent", sp.simplify(lhs - rhs) == 0)

# (6.1) cross ratio
A1, A2, B1, B2, P1, P2, Q1, Q2, k = sp.symbols('A1 A2 B1 B2 P1 P2 Q1 Q2 k', positive=True)
w1, w2 = 1/(B1*Q1), k/(B2*Q2)
I = lambda F1, F2: w1*F1 + w2*F2
quot = I(A1*P1, A2*P2)*I(B1*Q1, B2*Q2)/(I(A1*Q1, A2*Q2)*I(B1*P1, B2*P2))
al, ze = A2*B1/(A1*B2), P2*Q1/(P1*Q2)
test("(6.1) cross ratio", sp.simplify(quot - (1 + k*al*ze)*(1 + k)/((1 + k*al)*(1 + k*ze))) == 0)
kp, ap, z = sp.symbols('kp ap z', positive=True)      # kappa' = kappa*alpha, alpha' = 1/alpha
q2 = ((1 + k*al*z)*(1 + k)/((1 + k*al)*(1 + k*z))).subs(al, 1/ap)
q2 = ((1 + k*z/ap)*(1 + k)/((1 + k/ap)*(1 + k*z))).subs(k, kp*ap)
test("(6.1) second case", sp.simplify(q2 - (1 + kp*z)*(1 + kp*ap)/((1 + kp)*(1 + kp*ap*z))) == 0)
test("(6.1) lower bound min(alpha,zeta)/4", all(
    (1 + math.sqrt(p*q))*(1 + 1/math.sqrt(p*q))/((1 + math.sqrt(p/q))*(1 + math.sqrt(q/p))) >= min(p, q)/4
    for p in (1, 3, 10, 1e3, 1e6) for q in (1, 2, 50, 1e4)))

# constants
test("Step 7 of Prop. 3.1: 1-exp(-2)-9/30 >= 1/2", 1 - math.exp(-2) - 0.3 >= 0.5)
test("Step 2 of Prop. 4.2: (1+2^(-1/2))^2 <= 3 and 2(1+2^(-1/2)) <= 4", (1 + 2**-.5)**2 <= 3 and 2*(1 + 2**-.5) <= 4)
test("Step 3 of Prop. 4.2: 1/200-(1-1/e)/32 <= -1/100", 1/200 - (1 - math.exp(-1))/32 <= -1/100)
test("Step 3 of Prop. 4.2: 1/200+4/32 <= 1/4", Fr(1, 200) + Fr(4, 32) <= Fr(1, 4))
test("Lemma 5.1: sum of 2^(-i/4) <= 7", 1/(1 - 2**-.25) <= 7)
test("Section 6: 1+2+2 = 5 exceptional parts, 1/2+1/2+1/4+1/4 = 3/2", 1 + 2 + 2 == 5 and Fr(1, 2)*2 + Fr(1, 4)*2 == Fr(3, 2))
for sg in [Fr(i, 20) for i in range(20)]:
    ga = (3 + sg)/4
    assert 2*ga - 1 > sg and ga*(2 - sg) > 1 and 0 < 2*(1 - ga) <= Fr(1, 2)
test("(vi): 2*gamma-1 > sigma, gamma*(2-sigma) > 1, 0 < 2(1-gamma) <= 1/2", True)
for d in range(3, 12):
    p = 1 + Fr(2, d)
    assert p < 3 and Fr(d, 2)*(p - 1) == 1
test("exponent 1+2/d < 3 and chi = 1 at the critical exponent", True)

# Step 4 of Prop. 4.2: total variation bound for two inhomogeneous chains, exact computation
def step4(rng, m, n, conc):
    K = [rng.dirichlet(np.full(m, conc), size=m) for _ in range(n)]
    mu, nu = rng.dirichlet(np.ones(m)), rng.dirichlet(np.ones(m))
    dist = {}
    for i in range(m):
        for j in range(m):
            dist[(i, j, 0.0)] = mu[i]*nu[j]
    M = 200                                                   # overlap sums rounded down to a grid of mesh 1/M
    W = np.zeros((m, m, n*M + 1)); W[:, :, 0] = np.outer(mu, nu)
    for Ki in K:
        o = np.minimum(Ki[:, None, :], Ki[None, :, :]).sum(-1)
        V = np.zeros_like(W)
        for i in range(m):
            for j in range(m):
                sh = int(math.floor(o[i, j]*M))
                u = W[i, j]
                u = np.concatenate([np.zeros(sh), u[:len(u) - sh]]) if sh else u
                V += Ki[i][:, None, None]*Ki[j][None, :, None]*u[None, None, :]
        W = V
        mu, nu = mu @ Ki, nu @ Ki
    tv = 0.5*np.abs(mu - nu).sum()
    law = W.sum((0, 1))
    best = min(math.exp(-(q + 1)/M/8) + math.sqrt(law[:q + 1].sum()) for q in range(0, n*M, 5))
    return tv, best
rng = np.random.default_rng(1)
bad = 0
for conc in (0.05, 0.2, 1.0):
    for _ in range(12):
        tv, b = step4(rng, 4, 6, conc)
        bad += tv > b + 1e-9
test("Step 4 of Prop. 4.2 on 36 random chains", bad == 0)

print("ALL OK" if ok else "SOME TEST FAILED")
