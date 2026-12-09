"""Independent check of Prop. 4.2 (cylinder linearisation) through the adjoint operator on functions.

L* f(theta) = int_0^{2pi} f(theta'(theta,phi)) g(theta,phi) dphi,
  g = sqrt(cos^2 th/16 + sin^2 th sin^2 phi/pi^2),  cos theta' = |sin th sin phi| / (pi g).
(derived from L m = T0^{-1} * [2 pi Phi_#(|v x w| unif_E (x) m)], T0 = diag(4,4,pi)).
||L^n|| = sup_theta (L*)^n 1 (theta).  We compute (L*)^n 1 on a theta grid (linear interpolation),
with a phi quadrature refined near phi = 0 (needed near theta = pi/2).
Checks: L*1(0) = pi/2, L*1(pi/2) = 4/pi, monotonicity, and whether max (L*)^2 1 <= 2 (which would give r(L) = sqrt 2)."""
import numpy as np

def phi_nodes(M=4000):
    # nodes on [0, pi/2]: geometric near 0 plus Gauss-Legendre panels; symmetric extension x4
    edges = np.concatenate([[0.0], np.geomspace(1e-9, 0.05, 60), np.linspace(0.05, np.pi / 2, 200)[1:]])
    xg, wg = np.polynomial.legendre.leggauss(16)
    nodes, weights = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        nodes.append(0.5 * (b - a) * xg + 0.5 * (b + a)); weights.append(0.5 * (b - a) * wg)
    return np.concatenate(nodes), 4 * np.concatenate(weights)

phi, wphi = phi_nodes()
th = np.linspace(0, np.pi / 2, 2001)
S, C = np.sin(th)[:, None], np.cos(th)[:, None]
sp = np.sin(phi)[None, :]
g = np.sqrt(C ** 2 / 16 + S ** 2 * sp ** 2 / np.pi ** 2)
costp = np.clip(S * sp / (np.pi * g), 0, 1)
thp = np.arccos(costp)
W = g * wphi[None, :]

def Lstar(f):
    return (np.interp(thp.ravel(), th, f).reshape(thp.shape) * W).sum(axis=1)

f = np.ones_like(th)
L1 = Lstar(f)
print("L*1(0) =", L1[0], " pi/2 =", np.pi / 2)
print("L*1(pi/2) =", L1[-1], " 4/pi =", 4 / np.pi)
print("L*1 monotone decreasing:", bool(np.all(np.diff(L1) <= 1e-12)))
vals = [1.0]
f = np.ones_like(th)
for n in range(1, 41):
    f = Lstar(f)
    vals.append(f.max())
    if n in (1, 2, 3, 4, 6, 10, 20, 30, 40):
        i = int(np.argmax(f))
        print(f"n={n:2d}  max (L*)^n 1 = {f.max():.6f} at theta={th[i]:.4f};  n-th root = {f.max() ** (1 / n):.6f};"
              f"  value at 0 = {f[0]:.6f}, at pi/2 = {f[-1]:.6f}")
f2 = Lstar(Lstar(np.ones_like(th)))
print("max_theta (L*)^2 1 =", f2.max(), " (2 would give r(L)=sqrt2);  argmax theta =", th[np.argmax(f2)])
print("min_theta (L*)^2 1 =", f2.min())
r_est = [vals[n] ** (1 / n) for n in (10, 20, 30, 40)]
ratio = [ (vals[n] / vals[n - 2]) ** 0.5 for n in (20, 30, 40)]
print("n-th root estimates (n=10,20,30,40):", r_est)
print("two-step ratio estimates sqrt(v_n/v_{n-2}) (n=20,30,40):", ratio, " sqrt2 =", np.sqrt(2))
