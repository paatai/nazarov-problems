# Curated by Paata Ivanisvili
"""Exact check of the table in the proof of Lemma 3.5 (rational arithmetic, standard library only).

  q(t)   = 1 + t + t^2 + t^3 + t^4,   g(t) = 1 + t - q(t)/6,   gamma = 3538/10000,   beta = 983/100,
  psi(t) = 60 gamma - 3 - 2(t-1) - 42 gamma (1 - q(t)/18)^2 - beta [ (9/64)(1+t)^2 + (7/64) g(t)^2 ].

On [t0,t1], 0 < t0 < t1, q is increasing and g is concave.  Hence psi >= T1 - T2 - T3 - T4 there.
Checked: (1) the inequalities for the constants, (2) T1 - T2 - T3 - T4 > 1/2 on five intervals that cover
[1/Q, Q], Q = sqrt(10/3), (3) w < 21 on these intervals (Remark 3.6), (4) the identity 3X - 2Y - Z = E[x^2 psi(rho)]
for random finite distributions of rho with mean 1.
"""
from fractions import Fraction as F
from random import Random

gamma, beta = F(3538, 10000), F(983, 100)
q = lambda t: 1 + t + t**2 + t**3 + t**4
g = lambda t: 1 + t - q(t) / 6
psi = lambda t: (60*gamma - 3 - 2*(t - 1) - 42*gamma*(1 - q(t)/18)**2
                 - beta*(F(9, 64)*(1 + t)**2 + F(7, 64)*g(t)**2))

points = [F(547, 1000), F(3, 4), F(19, 20), F(6, 5), F(8, 5), F(1826, 1000)]

# (1)  gamma <= 1/(1+Q),  beta >= 7 + 2 sqrt 2,  0.547 < 1/Q,  Q < 1.826
assert (1/gamma - 1)**2 >= F(10, 3) and beta > 7 and (beta - 7)**2 >= 8
assert points[0]**2 < F(3, 10) and points[-1]**2 > F(10, 3)
print("constants: ok")

# (2), (3)
print("   t0     t1   |     T1      T2      T3      T4 | T1-T2-T3-T4 |  bound for w")
for t0, t1 in zip(points, points[1:]):
    T1 = 60*gamma - 3 - 2*(t1 - 1)
    T2 = 42*gamma*max((1 - q(t0)/18)**2, (1 - q(t1)/18)**2)
    T3 = F(9, 64)*beta*(1 + t1)**2
    T4 = F(7, 64)*beta*max(min(g(t0), g(t1))**2, (1 + t1 - q(t0)/6)**2)
    low, w = T1 - T2 - T3 - T4, 6 + 2*(t1 - 1) + T3 + T4
    print(f"{float(t0):6.3f} {float(t1):6.3f} | {float(T1):7.3f} {float(T2):7.3f} {float(T3):7.3f} {float(T4):7.3f} |"
          f" {float(low):11.3f} | {float(w):8.3f}")
    assert low > F(1, 2) and w < 21
print("table: psi > 1/2 and w < 21 on [0.547, 1.826]")

# (4)
rng = Random(1)
for _ in range(50):
    m = rng.randint(2, 6)
    p = [F(rng.randint(1, 9)) for _ in range(m)]; p = [x/sum(p) for x in p]
    r = [F(rng.randint(5, 20), 10) for _ in range(m)]
    mean = sum(a*b for a, b in zip(p, r)); r = [x/mean for x in r]
    E = lambda f: sum(a*f(b) for a, b in zip(p, r))
    V = E(lambda t: (t - 1)**2)
    E1 = E(lambda t: ((t - 1)*(1 - q(t)/18))**2)
    E2 = E(lambda t: ((t - 1)*g(t))**2)
    X = V + gamma*(20*V - 14*E1)
    Y = E(lambda t: t**3) - 1
    Z = beta*(F(9, 64)*E(lambda t: (t**2 - 1)**2) + F(7, 64)*E2)
    assert Y == 3*V + E(lambda t: (t - 1)**3)
    assert 3*X - 2*Y - Z == E(lambda t: (t - 1)**2*psi(t))
print("identity 3X - 2Y - Z = E[x^2 psi(rho)]: ok for 50 random distributions")
