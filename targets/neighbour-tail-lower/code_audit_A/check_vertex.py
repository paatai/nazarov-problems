# Curated by Paata Ivanisvili
"""Independent check of Proposition 3, of the inequalities (4.2), (4.3), (4.5) and of Lemma 4.1 (floating point; evidence only)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

rng = np.random.default_rng(1)


def grad(w, r, lam=0., g=np.inf, eta=None):
    c, s, q = np.cos(r * w + 1j * lam), np.sin(r * w + 1j * lam), np.exp(-3 * w)
    if eta is None: G = 4 - (2 * r * s + 3 * q) / (2 * c + q)
    else:
        M = np.exp(w) * (1 + 2 * np.exp(3 * w) * c); dM = np.exp(w) * (1 + np.exp(3 * w) * (8 * c - 2 * r * s)); e, de = eta(w); G = (dM + de) / (M + e)
    return np.conj(G) - (0 if g == np.inf else 2j * np.imag(w) / g ** 2)


for r in (.9, .93303, .97, 1.):
    K = lambda x: 1 + np.exp(3 * x) * (8 * np.cos(r * x) - 2 * r * np.sin(r * x)); N0 = lambda x: 1 + 2 * np.exp(3 * x) * np.cos(r * x)
    x1 = np.arctan(4 / r) / r; xs = brentq(K, x1, np.pi / (2 * r)); xb = brentq(N0, np.pi / (2 * r), np.pi / r)
    X = np.linspace(-6, x1, 20001); assert (K(X) > 0).all(); X = np.linspace(-6, xb - 1e-9, 40001); V = K(X) / N0(X); assert (N0(X) > 0).all() and (V[X < xs - 1e-6] > 0).all() and (V[X > xs + 1e-6] < 0).all()
    E = np.exp(3 * xs) * np.cos(r * xs); Vyy = (7 + (32 + 2 * r * r) * E) / (1 + 2 * E); h = 1e-5; num = -(K(xs + h) / N0(xs + h) - K(xs - h) / N0(xs - h)) / (2 * h)
    # (4.2), (4.3)
    x = xs + 12 * rng.random(400000) ** 2; y = 10 * rng.random(400000) ** 2 + 1e-6; w = x + 1j * y; c = np.cos(r * w); q = np.exp(-3 * w); d = abs(2 * c + q) ** 2; gr = grad(w, r)
    m42 = (gr.imag * d / (np.sinh(r * y) * np.cosh(r * y))).min(); w = xs + 1j * y; c = np.cos(r * w); q = np.exp(-3 * w); m43 = (grad(w, r).real * abs(2 * c + q) ** 2 / np.sinh(r * y) ** 2)[y > 1e-3].min()
    print("r=%.5f x_s=%.4f x_b=%.4f V_yy=%.3f (numerical %.3f); min of (4.2)/(sh ch) = %.3f >= 2.9; min of Q/sh^2 = %.3f >= 14" % (r, xs, xb, Vyy, num, m42, m43))

r = 2 ** -.1; K = lambda x: 1 + np.exp(3 * x) * (8 * np.cos(r * x) - 2 * r * np.sin(r * x)); xs = brentq(K, np.arctan(4 / r) / r, np.pi / (2 * r)); E = np.exp(3 * xs) * np.cos(r * xs); s0 = -(1 + 8 * E) / (r * (1 + 2 * E))


def saddle(lam, g, eta):
    z = np.array([xs, 0.])
    for _ in range(50):
        f = grad(z[0] + 1j * z[1], r, lam, g, eta); h = 1e-6; J = np.array([[(grad(z[0] + h + 1j * z[1], r, lam, g, eta) - grad(z[0] - h + 1j * z[1], r, lam, g, eta)).real, (grad(z[0] + 1j * (z[1] + h), r, lam, g, eta) - grad(z[0] + 1j * (z[1] - h), r, lam, g, eta)).real], [(grad(z[0] + h + 1j * z[1], r, lam, g, eta) - grad(z[0] - h + 1j * z[1], r, lam, g, eta)).imag, (grad(z[0] + 1j * (z[1] + h), r, lam, g, eta) - grad(z[0] + 1j * (z[1] - h), r, lam, g, eta)).imag]]) / (2 * h)
        d = np.linalg.solve(J, [f.real, f.imag]); z = z - d
        if abs(d).max() < 1e-13: break
    ev, U = np.linalg.eigh((J + J.T) / 2); return z[0] + 1j * z[1], ev, U


def flow(z0, sign, stop, lam, g, eta, T=60):
    ev = lambda t, y: stop(y[0] + 1j * y[1]); ev.terminal = True
    f = lambda t, y: (lambda v: [sign * v.real, sign * v.imag])(grad(y[0] + 1j * y[1], r, lam, g, eta))
    return solve_ivp(f, (0, T), [z0.real, z0.imag], method='DOP853', rtol=1e-11, atol=1e-13, events=ev)


X1, Y1 = 3., 3.
bad = 0; slopes = []; tm = []
for trial in range(40):
    lam = rng.uniform(-.01, .01); g = rng.choice([8., 15., 40.]); a = (rng.normal(size=4) + 1j * rng.normal(size=4)) * rng.choice([0, 1e-6, 1e-4]); eta = lambda w: (sum(a[k] * (w / 6) ** k for k in range(4)), sum(k * a[k] * (w / 6) ** (k - 1) / 6 for k in range(1, 4)))
    s, ev, U = saddle(lam, g, eta); es = U[:, 0] * np.sign(U[0, 0]); S = flow(s - 1e-7 * (es[0] + 1j * es[1]), -1, lambda w: w.real + X1, lam, g, eta); yt = S.y[1, -1]
    slopes.append((lam, yt)); up = flow(s + 1e-7 * (es[0] + 1j * es[1]), -1, lambda w: abs(grad(w, r, lam, g, eta)) - 1e4, lam, g, eta); b = up.y[0, -1] + 1j * up.y[1, -1]; bad += not (abs(b - 1.6869) < .1 and abs(s - xs) < .1)
    for d in (1e-2, 1e-4, 1e-7):
        for sg in (1, -1):
            q = flow(-X1 + 1j * (yt + sg * d), 1, lambda w: abs(w.imag) - Y1, lam, g, eta); w = q.y[0, -1] + 1j * q.y[1, -1]; bad += not (w.imag * sg > 0 and w.real >= xs - .1); tm.append((np.log(1 / d), q.t[-1]))
sl = np.array(slopes); print("Lemma 4.1: violations %d in 40 random cases; slope of ytilde in lambda: fit %.3f, (4.4) gives %.3f" % (bad, np.polyfit(sl[:, 0], sl[:, 1], 1)[0], s0))
tm = np.array(tm); print("time in the box against log(1/|y-ytilde|): slope %.4f (<= 1/6 = %.4f; 1/V_yy = %.4f)" % (np.polyfit(tm[:, 0], tm[:, 1], 1)[0], 1 / 6, (1 + 2 * E) / (7 + (32 + 2 * r * r) * E)))
