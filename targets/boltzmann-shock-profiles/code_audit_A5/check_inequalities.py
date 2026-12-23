# Curated by Paata Ivanisvili
"""Tests of the inequalities of constructor_A5.md (evidence only).

(1) Lemma 5.1, third bound: B(g1,g2)(v) <= C ||g1||_2 ||g2||_2 with C = 2 int_0^1 s^{-2}(s^2/(1-s^2))^{3/4} ds  (density 1/2 of s).
(2) (4.2), first inequality: kappa_3(v*) = int <v>^3 |k(v,v*)| dv / (nu_M(v*) <v*>^3), upper bound (4/5-term + loss term),
    for M_+ and M_- at Mach 1.2, 3, 10; the claim is kappa_3 <= 19/20 for large |v*|.
(3) Lemma 6.1, k=0:  || |k| hat(Q+(g1,g2)) ||^2 against int int (1+|v|^2+|v*|^2) g^2 g1^2 g2^2, for Gaussians.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import erf

rng = np.random.default_rng(3)
C51 = 2 * quad(lambda s: s ** -0.5 * (1 - s * s) ** -0.75, 0, 1)[0]
print(f"(1) constant from the proof: C = {C51:.4f}")


def sphere(n):
    z = rng.normal(size=(n, 3))
    return z / np.linalg.norm(z, axis=1)[:, None]


def B_at(v, g1, g2, L, n=400000):
    """Monte Carlo for int int g1(v')g2(v*') dsigma dv*, v* in the ball |v*-v|<L, uniform."""
    r = L * rng.random(n) ** (1 / 3)
    vs = v + r[:, None] * sphere(n)
    V = (v + vs) / 2
    s = sphere(n)
    a, b = V + r[:, None] / 2 * s, V - r[:, None] / 2 * s
    return (4 / 3 * np.pi * L ** 3) * np.mean(g1(a) * g2(b))


worst = 0
for it in range(60):
    c1, c2 = rng.normal(size=3) * rng.uniform(0, 2), rng.normal(size=3) * rng.uniform(0, 2)
    a1, a2 = 10 ** rng.uniform(-1, 1), 10 ** rng.uniform(-1, 1)
    g1 = lambda v: np.exp(-a1 * ((v - c1) ** 2).sum(1))
    g2 = lambda v: np.exp(-a2 * ((v - c2) ** 2).sum(1))
    n1, n2 = (np.pi / (2 * a1)) ** 0.75, (np.pi / (2 * a2)) ** 0.75
    v = (c1 + c2) / 2 + rng.normal(size=3) * 0.7
    L = 2 * (np.linalg.norm(v - c1) + np.linalg.norm(v - c2) + 5 / np.sqrt(a1) + 5 / np.sqrt(a2))
    worst = max(worst, B_at(v, g1, g2, L) / (n1 * n2))
print(f"    largest quotient B/(||g1|| ||g2||) in 60 random Gaussian pairs: {worst:.4f}")


def states(Ma):
    u, T, rho = Ma * np.sqrt(5 / 3), 1.0, 1.0
    a = u + T / u
    up = 1.25 * a - u
    return (rho, u, T), (rho * u / up, up, up * (a - up))


def kappa3(vs, st, n=200000):
    rho, u, T = st
    v1 = rng.normal(size=(n, 3)) * np.sqrt(T) + np.array([u, 0, 0])      # law M/rho
    g = np.linalg.norm(v1 - vs, axis=1)
    j1, js = np.sqrt(1 + (v1 ** 2).sum(1)), np.sqrt(1 + vs.dot(vs))
    V, s = (v1 + vs) / 2, sphere(n)
    a, b = V + g[:, None] / 2 * s, V - g[:, None] / 2 * s
    ja, jb = np.sqrt(1 + (a ** 2).sum(1)), np.sqrt(1 + (b ** 2).sum(1))
    nu = np.mean(g)
    gain = np.mean(g * (ja ** 3 + jb ** 3))
    gain45 = 0.8 * np.mean(g * (j1 ** 2 + js ** 2) ** 1.5)
    loss = np.mean(g * j1 ** 3)
    return gain / (nu * js ** 3), gain45 / (nu * js ** 3), loss / (nu * js ** 3)


print("(2) int <v>^3|k|dv/(nu <v*>^3): exact gain, bound with 4/5, loss term, sum of the last two; worst of 6 directions")
for Ma in (1.2, 3.0, 10.0):
    for name, st in zip(("M_-", "M_+"), states(Ma)):
        row = []
        for R in (1, 3, 10, 30, 100, 300):
            w = max((kappa3(R * d * np.sqrt(st[2]) + np.array([st[1], 0, 0]), st) for d in sphere(6)), key=lambda t: t[1] + t[2])
            row.append(f"R={R}: {w[0]:.2f} {w[1]:.2f} {w[2]:.2f} {w[1]+w[2]:.3f}")
        print(f"    Mach {Ma:4.1f} {name}: " + " | ".join(row), flush=True)


def lemma61(a1, a2, m=np.array([0.0, 0.0, 0.0]), n=300000):
    """g1=exp(-a1|v|^2), g2=exp(-a2|v-m|^2).  Left side by Monte Carlo in (k,sigma) from Phi; Phi(alpha,beta) by Monte Carlo
    is expensive, so use radial case m=0, a1=a2=a: Q+(g,g)=nu_g g explicitly (local equilibrium)."""
    a = a1
    r = np.linspace(1e-4, 14 / np.sqrt(a), 6000)
    # nu(v)=int |v-v*| e^{-a|v*|^2}dv*
    y = np.sqrt(a) * r
    nu = (np.pi / a) ** 1.5 / np.sqrt(a) * ((y + 1 / (2 * y)) * erf(y) + np.exp(-y * y) / np.sqrt(np.pi))
    q = nu * np.exp(-a * r * r)
    dq = np.gradient(q, r)
    lhs = (2 * np.pi) ** 3 * np.trapezoid(dq ** 2 * 4 * np.pi * r ** 2, r)    # Plancherel: int |k|^2|hat|^2 = (2pi)^3 int |grad|^2
    s = np.sqrt(1 / (4 * a))
    v, vs = rng.normal(size=(n, 3)) * s, rng.normal(size=(n, 3)) * s          # law prop. e^{-2a|v|^2}
    nor = (np.pi / (2 * a)) ** 3
    g2 = ((v - vs) ** 2).sum(1)
    rhs = nor * np.mean((1 + (v ** 2).sum(1) + (vs ** 2).sum(1)) * g2) * (2 * np.pi) ** 3
    return lhs / rhs


print("(3) Lemma 6.1 for g1=g2=exp(-a|v|^2): quotient lhs/rhs for a = 0.01,0.1,1,10,100:", ["%.3f" % lemma61(a, a) for a in (0.01, 0.1, 1, 10, 100)])

# (4) the measure identity in Lemma 6.1, for the kernel 1 instead of g (then Phi = hat g1(alpha) hat g2(beta) is explicit), with
#     hat g1 = exp(-p|alpha|^2), hat g2 = exp(-r|beta|^2):
#     int |k|^2 int |Phi(k+,k-)|^2 dsigma dk  =  (1/pi) int int_{beta perp alpha} |Phi|^2 |alpha+beta|/|alpha| dbeta dalpha
from scipy.integrate import dblquad
print("(4) measure identity in Lemma 6.1 (left, right):")
for p, r in ((1.0, 0.3), (0.2, 2.0), (1.0, 1.0)):
    L = dblquad(lambda c, k: 4 * np.pi * k ** 4 * 0.5 * np.exp(-k * k * (p * (1 + c) + r * (1 - c))), 0, 14, -1, 1)[0]
    Rr = dblquad(lambda b, a: (1 / np.pi) * 4 * np.pi * a * np.exp(-2 * p * a * a) * 2 * np.pi * b * np.exp(-2 * r * b * b) * np.hypot(a, b), 0, 14, 0, 14)[0]
    print(f"    p={p}, r={r}: {L:.8f}  {Rr:.8f}")

# (5) Lemma 5.1: Jacobian of v* -> v' and the relations used for the change of variables, random test
err = 0.0
for it in range(200):
    v, vs, s = rng.normal(size=3), rng.normal(size=3), sphere(1)[0]
    F = lambda w: (v + w) / 2 + np.linalg.norm(v - w) / 2 * s
    J = np.array([(F(vs + 1e-6 * e) - F(vs - 1e-6 * e)) / 2e-6 for e in np.eye(3)]).T
    ct = s.dot(v - vs) / np.linalg.norm(v - vs)
    sn = np.sqrt((1 - ct) / 2)
    d = F(vs) - v
    err = max(err, abs(np.linalg.det(J) - sn ** 2 / 4), abs(d.dot(s) / np.linalg.norm(d) - sn))
print(f"(5) largest error in det = s^2/4 and cos(angle(v'-v,sigma)) = s: {err:.1e}")
