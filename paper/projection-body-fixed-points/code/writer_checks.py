"""Writer's checks for the paper (projection-body-fixed-points).

(1) Projection lemma (Lemma 4.4 of the paper) on exact zonotopes:
    K = K1 + C with C in the plane n^perp, n = e3:  h_{Pi K}(x) = h_{Pi K1}(x) + 4 h_{K1}(n) h_C(R x)  for x in n^perp.
    Zonotope formula: |Z|u^perp| = 4 sum_{i<j} |det(a_i, a_j, u)| for Z = sum [-a_i, a_i] and unit u.
(2) The cylinder operator L of Proposition 5.5 through its adjoint
       L^* f(theta) = int_0^{2 pi} f(Theta) g dphi,  g = sqrt(cos^2 th/16 + sin^2 th sin^2 phi/pi^2),
       cos Theta = |sin th sin phi| / (pi g),
    on a theta grid with linear interpolation (an implementation independent of adjoint_L.py: different grid and phi rule).
    Prints the endpoint values, max (L^*)^{2k} 1 / 2^k and two-step ratios.
(3) Summary of rev_iterate.json (constructor's normalised iteration): max|h-1| at step 40 for each start.
(4) h_{Pi B^3}(e1), h_{Pi B^3}(e3) in the discretised model of rev_zonoid.py (N = 120, Nphi = 256), exact value pi.
"""
import itertools, json, os
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(2026)

print("(1) projection lemma on zonotopes")
def proj_area(gens, u):
    u = u / np.linalg.norm(u)
    return 4 * sum(abs(np.linalg.det(np.array([a, b, u]))) for a, b in itertools.combinations(gens, 2))
worst = 0.0
for trial in range(5):
    K1 = list(rng.normal(size=(6, 3)))
    C = [np.array([np.cos(t), np.sin(t), 0.0]) * l for t, l in zip(rng.uniform(0, np.pi, 4), rng.uniform(0.2, 1.5, 4))]
    hK1_n = sum(abs(a[2]) for a in K1)
    for _ in range(50):
        phi = rng.uniform(0, 2 * np.pi)
        x = np.array([np.cos(phi), np.sin(phi), 0.0])
        Rx = np.array([-x[1], x[0], 0.0])
        hC = sum(abs(a @ Rx) for a in C)
        lhs = proj_area(K1 + C, x)
        rhs = proj_area(K1, x) + 4 * hK1_n * hC
        worst = max(worst, abs(lhs - rhs) / lhs)
print(f"   5 random pairs (K1: 6 generators, C: 4 generators in e3^perp), 250 directions: max rel. error {worst:.2e}")

print("(2) adjoint of the cylinder operator L")
th = np.linspace(0, np.pi / 2, 3001)
xg, wg = np.polynomial.legendre.leggauss(24)
edges = np.concatenate([[0.0], np.geomspace(1e-10, 0.02, 80), np.linspace(0.02, np.pi / 2, 300)[1:]])
phi = np.concatenate([0.5 * (b - a) * xg + 0.5 * (b + a) for a, b in zip(edges[:-1], edges[1:])])
wphi = 4 * np.concatenate([0.5 * (b - a) * wg for a, b in zip(edges[:-1], edges[1:])])
S, Cc, sp = np.sin(th)[:, None], np.cos(th)[:, None], np.sin(phi)[None, :]
g = np.sqrt(Cc ** 2 / 16 + S ** 2 * sp ** 2 / np.pi ** 2)
Theta = np.arccos(np.clip(S * sp / (np.pi * g), 0, 1))
W = g * wphi[None, :]
def Lstar(f):
    return (np.interp(Theta.ravel(), th, f).reshape(Theta.shape) * W).sum(axis=1)
f = np.ones_like(th)
f1 = Lstar(f)
print(f"   L*1(0) = {f1[0]:.10f} (pi/2 = {np.pi/2:.10f});  L*1(pi/2) = {f1[-1]:.10f} (4/pi = {4/np.pi:.10f})")
print(f"   min L*1 = {f1.min():.10f}, max L*1 = {f1.max():.10f}, monotone decreasing: {bool(np.all(np.diff(f1) <= 1e-12))}")
print(f"   d/dt L*1 at t = sin^2 theta = 0: exact 2(1/pi - pi/8) = {2*(1/np.pi - np.pi/8):.6f}")
vals = {0: 1.0}
for k in range(1, 41):
    f = Lstar(f)
    vals[k] = f.max()
    if k % 10 == 0:
        print(f"   k = {k:2d}: max (L*)^k 1 = {vals[k]:.6e}, divided by 2^(k/2): {vals[k] / 2 ** (k / 2):.4f}, "
              f"two-step ratio sqrt(v_k/v_(k-2)) = {np.sqrt(vals[k] / vals[k - 2]):.6f}, values at the ends: {f[0]:.4f}, {f[-1]:.4f} (2^(k/2) = {2**(k/2):.0f})")
print(f"   sqrt 2 = {np.sqrt(2):.6f}")

print("(3) rev_iterate.json: max|h-1| at step 40")
d = json.load(open(os.path.join(here, "rev_iterate.json")))
floor = 0
for name, rec in d.items():
    dev40 = rec[-1]["dev"]
    floor += dev40 < 1.4e-4
    print(f"   {name:14s} dev(1) = {rec[0]['dev']:.3e}   dev(40) = {dev40:.3e}   singular fraction(40) = {rec[-1]['sing']:.1e}")
print(f"   {floor} of {len(d)} starts are below 1.4e-4 at step 40")
rec = d["cyl+1e-3ball"]
print("   cyl+1e-3ball, singular fraction at steps 10, 16, 20, 22, 25, 28:",
      ", ".join(f"{rec[k - 1]['sing']:.2e}" for k in (10, 16, 20, 22, 25, 28)))

print("(4) discretised Pi of the unit ball")
import sys
sys.path.insert(0, here)
sys.dont_write_bytecode = True
from rev_zonoid import RevGrid, ball_measure
G = RevGrid(N=120, Nphi=256, sub=1)
A, B, m = ball_measure(G)
A2, B2, m2 = G.pi_step(A, B, m)
h1, h3 = G.h_e1_e3(A2, B2, m2)
print(f"   h(e1) = {h1:.7f}, h(e3) = {h3:.7f}, errors {abs(h1-np.pi):.2e}, {abs(h3-np.pi):.2e}")

print("(5) Richardson extrapolation in 1/N of the Perron eigenvalues in cyl_linear.json")
cl = json.load(open(os.path.join(here, "cyl_linear.json")))
lam = {int(k.split("_")[0][1:]): v["perron"] for k, v in cl.items()}
for n1, n2 in [(60, 120), (120, 200)]:
    print(f"   N = {n1}, {n2}: {(n2 * lam[n2] - n1 * lam[n1]) / (n2 - n1):.6f}")
