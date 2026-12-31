# Curated by Paata Ivanisvili
# Audit test 1b: Lemma 2 and Lemma 3 of constructor_A.md (poles in the closed upper half-plane).
# v_beta is computed by quadrature of its definition, never from the closed formulas in the proof of Lemma 2;
# those formulas are then compared with it.
import math
import random
import sys
import numpy as np
import mpmath as mp
from phi_tools import v_np, phi0_np, average, vbeta, phibeta, Phi, V

print("Curated by Paata Ivanisvili")
print("Audit test 1b: Lemmas 2 and 3")
random.seed(31)
np.seterr(all='ignore')
uni, rnd = random.uniform, random.random

# accuracy of the quadrature, against mpmath on a few points
mp.mp.dps = 25
err = 0.0
for _ in range(6):
    s, beta = complex(uni(-3, 3), random.choice([-1, 1]) * 10 ** uni(-1, 0.5)), 10 ** uni(-1, 1)

    def vm(z):
        w = mp.sqrt(1 - z * z)
        return mp.re(w) - mp.log(abs(1 + w))
    pts = sorted([-mp.pi / 2, mp.pi / 2] + [mp.atan((s.real + t) / beta) for t in (-1, 0, 1)])
    ref = mp.quad(lambda th: vm(mp.mpc(s) - beta * mp.tan(th)), pts) / mp.pi
    err = max(err, abs(float(ref) - vbeta(s, beta)))
print("quadrature check against mpmath: max error %.2g" % err)

wb = wc = -1e9
wform = 0.0
nd = 30000
for _ in range(nd):
    beta = 10 ** uni(-4, 3)
    y = 10 ** uni(-5, 3)
    x = uni(-1, 1) * 10 ** uni(-1, 3)
    up, lo = complex(x, y), complex(x, -y)
    fu, fl = phibeta(up, beta), phibeta(lo, beta)
    sc = 1 + y + math.log(1 + abs(x) + beta)
    wb = max(wb, (fu - y) / sc, (fl - y) / sc)
    f0 = float(phi0_np(np.array([complex(0, -y)]))[0])
    wc = max(wc, (f0 - fl) / sc)
    pl = average(phi0_np, lo, beta)
    pu = average(phi0_np, up, beta)
    wform = max(wform, abs(fl - pl) / sc, abs(fu - (math.log(abs((up - 1j * beta) / (up + 1j * beta))) + pu)) / sc)
print("Lemma 2, formulas of the proof against the definition, both half-planes, %d samples: max relative error %.2g" % (nd, wform))
print("Lemma 2 (b): sup of (phi_beta(s)-|Im s|)/scale: %.2g  (claim <= 0)" % wb)
print("Lemma 2 (c): sup of (phi_0(-i eta)-phi_beta(x-i eta))/scale: %.2g  (claim <= 0)" % wc)
sys.stdout.flush()

# (a) Lipschitz constant of v_beta; sub-mean value property of phi_beta on circles crossing the real line and around i*beta
wl = -1.0
for _ in range(20000):
    beta = 10 ** uni(-3, 2)
    s = complex(uni(-3, 3), uni(-3, 3) * 10 ** uni(-3, 0))
    t = 2 * math.pi * rnd()
    d = 10 ** uni(-3, 0.5)
    wl = max(wl, abs(vbeta(s, beta) - vbeta(s + d * complex(math.cos(t), math.sin(t)), beta)) / d)
wm = 1e9
th = 2 * np.pi * (np.arange(720) + .317) / 720
for _ in range(150):
    beta = 10 ** uni(-2, 1)
    c = complex(uni(-3, 3), uni(-1, 1) * 10 ** uni(-2, 0.3))
    r = 10 ** uni(-1.5, 0.5)
    m = np.mean([phibeta(c + r * complex(math.cos(q), math.sin(q)), beta) for q in th])
    wm = min(wm, (m - phibeta(c, beta)) / r)
print("Lemma 2 (a): sup |v_beta(s)-v_beta(t)|/|s-t| over 20000 pairs: %.9f  (claim <= 1); min (circle mean - centre)/radius of phi_beta over 150 circles: %.2g  (claim >= 0 up to quadrature error ~1e-4)" % (wl, wm))
sys.stdout.flush()

# (c), Jensen part, kappa = 1, 2
wj = -1e9
for _ in range(3000):
    beta = 10 ** uni(-3, 2)
    eta = 10 ** uni(-4, 1.5)
    x = uni(-4, 4)
    fl = phibeta(complex(x, -eta), beta)
    f0 = float(phi0_np(np.array([complex(0, -eta)]))[0])
    for kap in (1, 2):
        rhs = average(lambda z: np.minimum(1.0, math.e * (eta / np.sqrt(z.real ** 2 + eta ** 2) + eta)) ** kap, complex(x, 0), beta)
        wj = max(wj, math.exp(-kap * (fl - f0)) / rhs)
print("Lemma 2 (c), Jensen part, exponent 1 and 2: sup of lhs/rhs over 3000 samples: %.6f  (claim <= 1)" % wj)
sys.stdout.flush()

# Lemma 3
w3b = w3c = wd = wv = -1e9
tight = 1e9
cnt = 0
for trial in range(1500):
    N = random.randint(1, 25)
    scale = 10 ** uni(-2, 2.5)
    kind = trial % 5
    if kind == 0:
        lam = [uni(-1, 1) * scale for _ in range(N)]
    elif kind == 1:
        lam = [complex(uni(-1, 1) * scale, rnd() * scale * (rnd() < .6)) for _ in range(N)]
    elif kind == 2:
        lam = [complex(random.choice([0.0, scale]) + 1e-3 * rnd(), 10 ** uni(-2, 1.5)) for _ in range(N)]
    elif kind == 3:
        lam = [complex(1e-3 * rnd(), 1e-2 * rnd()) for _ in range(N)]
    else:
        lam = [complex(0, scale * 2.0 ** (-j)) for j in range(N)]
    for _ in range(4):
        x = uni(-1.5, 1.5) * scale
        y = N * 10 ** uni(-5, 1.5)
        low = N * float(phi0_np(np.array([complex(0, -y / N)]))[0])
        f1 = Phi(complex(x, -y), lam)
        sc = 1 + abs(low) + y
        w3c = max(w3c, (low - f1) / sc)
        tight = min(tight, (f1 - low) / sc)
        w3b = max(w3b, (f1 - y) / sc, (Phi(complex(x, y), lam) - y) / sc)
        # V Lipschitz, Phi = log|omega| + V
        t, d = 2 * math.pi * rnd(), 10 ** uni(-2, 1)
        s2 = complex(x, -y) + d * complex(math.cos(t), math.sin(t))
        wv = max(wv, abs(V(complex(x, -y), lam) - V(s2, lam)) / d)
        lo = sum(math.log(abs(complex(x, -y) - z)) for z in lam)
        wd = max(wd, abs(f1 - lo - V(complex(x, -y), lam)) / sc)
        cnt += 1
print("Lemma 3 (a): sup |V(s)-V(t)|/|s-t|: %.9f (claim <= 1);  |Phi - log|omega| - V|/scale: %.2g" % (wv, wd))
print("Lemma 3 (b): sup of (Phi(s)-|Im s|)/scale over 1500 frequency sets (N<=25), %d points: %.2g  (claim <= 0)" % (2 * cnt, w3b))
print("Lemma 3 (c): sup of (N phi_0(-iy/N)-Phi(x-iy))/scale over %d points: %.2g  (claim <= 0); smallest margin %.2g" % (cnt, w3c, tight))
