# Curated by Paata Ivanisvili
# Audit test 1a: Lemma 1 (a)-(f) of constructor_A.md.  (Lemmas 2 and 3: t1b_lemmas23.py.)
# phi_0 and v are evaluated from their definition (principal square root), never from formula (1.1).
# python-flint, 200 bits; the circle means in (b) in double precision with 200000 nodes.
import math
import random
import sys
import numpy as np
from flint import ctx, arb, acb

print("Curated by Paata Ivanisvili")
print("Audit test 1a: Lemma 1")
ctx.prec = 200
random.seed(20261229)
rnd = random.random
uni = random.uniform


def A(x):
    return arb(float(x))


def on_slit(s):
    return s.imag == 0 and (s.real >= 1 or s.real <= -1)


def v(s):
    if on_slit(s):
        return -abs(s.real).log()
    w = (1 - s * s).sqrt()
    return w.real - abs(1 + w).log()


def phi0(s):
    if on_slit(s):
        return arb(0)
    w = (1 - s * s).sqrt()
    return w.real - abs((1 + w) / s).log()


def cis(t):
    return acb(A(math.cos(t)), A(math.sin(t)))


def rpoint():
    """random points, concentrated near the slit, near +-1, near 0, and far away"""
    k = random.randrange(6)
    t = 2 * math.pi * rnd()
    if k == 0:
        return acb(A(uni(-3, 3)), A(uni(-3, 3)))
    if k == 1:
        return acb(random.choice([-1, 1]) * (1 + A(10 ** uni(-6, 1))), random.choice([-1, 1]) * A(10 ** uni(-12, -1)))
    if k == 2:
        return random.choice([-1, 1]) + A(10 ** uni(-10, -0.5)) * cis(t)
    if k == 3:
        return A(10 ** uni(-10, -0.5)) * cis(t)
    if k == 4:
        return A(10 ** uni(0, 4)) * cis(t)
    return acb(A(uni(-1, 1)), A(random.choice([0, 1e-8, -1e-8])))


# (a)
worst = -1.0
for _ in range(100000):
    s = rpoint()
    t = rpoint() if rnd() < .5 else s + A(10 ** uni(-9, 0)) * cis(2 * math.pi * rnd())
    d = abs(s - t)
    if not d > 0:
        continue
    q = float((abs(v(s) - v(t)) / d).mid())
    worst = max(worst, q)
print("(a) sup |v(s)-v(t)|/|s-t| over 100000 pairs: %.15f  (claim <= 1);  v(0)-(1-log 2) = %s"
      % (worst, (v(acb(0)) - (1 - arb(2).log())).str(5)))
worst = 0.0
for _ in range(5000):
    x = random.choice([-1, 1]) * (1 + A(10 ** uni(-6, 2)))
    for sg in (1, -1):
        worst = max(worst, abs(float((v(acb(x, sg * arb('1e-40'))) - v(acb(x))).mid())))
print("(a) jump of v across the slit, height 1e-40: %.3g" % worst)
sys.stdout.flush()

# (c), (d), (e)
wc = -1e9
for _ in range(100000):
    s = rpoint()
    if s == 0:
        continue
    wc = max(wc, float((phi0(s) - abs(s.imag)).mid()))
print("(c) sup of phi_0(s)-|Im s| over 100000 points: %.3g  (claim <= 0)" % wc)
wd = we = -1e9
wval = 0.0
for _ in range(60000):
    eta = A(10 ** uni(-8, 6))
    x1 = A(10 ** uni(-9, 6))
    x2 = x1 * (1 + A(10 ** uni(-6, 2)))
    a, b = phi0(acb(x1, -eta)), phi0(acb(x2, -eta))
    wd = max(wd, float(((a - b) / (1 + abs(a))).mid()))
    f0 = phi0(acb(arb(0), -eta))
    r = (1 + eta * eta).sqrt()
    wval = max(wval, abs(float(((f0 - (r - ((1 + r) / eta).log())) / (1 + abs(f0))).mid())))
    rhs = arb(1).exp() * (eta / (x1 * x1 + eta * eta).sqrt() + eta)
    lhs = (f0 - a).exp()
    we = max(we, float((lhs / rhs).mid()), float(lhs.mid()))
print("(d) sup of (phi_0(x1-i eta)-phi_0(x2-i eta))/(1+|phi_0|), 0<x1<x2, 60000 samples: %.3g  (claim <= 0); formula at x=0, error %.3g" % (wd, wval))
print("(e) sup of lhs/min(1,rhs), 60000 samples: %.12f  (claim <= 1)" % we)
sys.stdout.flush()

# (f), R-1 from 1e-12 to 1e30
ctx.prec = 400
wf = wm = -1e9
for _ in range(20000):
    R = 1 + arb(float(10 ** uni(-12, 30)))
    x0 = 1 / (R * R - 1).sqrt()
    h = lambda x: R * x - phi0(acb(arb(0), -x))
    EE = (R + (R * R - 1).sqrt()).log()
    wm = max(wm, abs(float((h(x0) - EE).mid())))
    th = A(10 ** uni(-6, 1.5))
    wf = max(wf, float(((h(x0 * (1 + th)) - EE - th * th / 2) / (1 + th * th)).mid()))
    x = x0 * A(10 ** uni(-4, 4))
    wm = max(wm, float((EE - h(x)).mid()))
print("(f) max(|h(x_0)-E|, E-h(x)): %.3g;  sup of h(x_0(1+th))-E-th^2/2 (normalised): %.3g  (claims <= 0), R-1 from 1e-12 to 1e30" % (wm, wf))
sys.stdout.flush()


# --- double precision, vectorised ---
def v_np(z):
    w = np.sqrt(1 - z * z)
    return w.real - np.log(np.abs(1 + w))


def phi0_np(z):
    return v_np(z) + np.log(np.abs(z))


# (b) sub-mean value property on circles
wphi = wv = 1e9
m = 200000
th = 2 * np.pi * (np.arange(m) + 0.317) / m
for _ in range(1500):
    k = random.randrange(4)
    if k == 0:
        c = complex(random.choice([-1, 1]) * (1 + 10 ** uni(-3, 1)), 0)
    elif k == 1:
        c = complex(random.choice([-1, 1]), 0)
    elif k == 2:
        t = 2 * math.pi * rnd()
        c = random.choice([-1, 1]) + 10 ** uni(-3, 0) * complex(math.cos(t), math.sin(t))
    else:
        c = complex(uni(-4, 4), uni(-2, 2))
    r = 10 ** uni(-3, 0.7)
    z = c + r * np.exp(1j * th)
    cc = acb(arb(c.real), arb(c.imag))
    wphi = min(wphi, (float(np.mean(phi0_np(z))) - float(phi0(cc).mid())) / r)
    wv = min(wv, (float(np.mean(v_np(z))) - float(v(cc).mid())) / r)
print("(b) min over 1500 circles (centres on the slit, at +-1, near them, elsewhere) of (mean - centre)/radius: phi_0 %.3g, v %.3g  (claim >= 0 up to quadrature error)" % (wphi, wv))
sys.stdout.flush()
