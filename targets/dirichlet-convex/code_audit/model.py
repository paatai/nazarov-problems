"""Model quantities of Theorem B for the axis-parallel ellipse E_{a,1} (b = 1; everything scales like sqrt(b)):
  Lt  = (2/pi) int_Q A,          A(eta) = (a/pi) (a^2 eta_1^2 + eta_2^2)^(-3/4)
  Lam = int_Q E|sum_n A(xi+n) cos 2 pi theta_n| dxi
  S   = int_Q (sum_n A(xi+n)^2)^(1/2) dxi
Method (independent of constructor_A's characteristic-function code):
  Lam - Lt = int_Q g,  g(xi) = E|a_0 cos 2pi theta_0 + Y| - (2/pi) a_0 = E_Y psi(|Y|)   (Y symmetric, independent of theta_0)
  with psi(y) = E max(y - a_0 |cos 2 pi theta_0|, 0) = (2/pi)[ y arcsin m - a_0 (1 - sqrt(1-m^2)) ],  m = min(1, y/a_0).
  Y = sum of the K largest a_n (n != 0) times cos(2 pi theta_n) (exact, Monte Carlo) + Gaussian with the remaining variance.
  The xi-integral uses composite Gauss-Legendre on geometric panels toward xi_1 = 0 and xi_2 = 0 (symmetry: 4 x [0,1/2]^2).
"""
import sys
import numpy as np

rng = np.random.default_rng(12345)


def panels(lo_scale, nodes):
    # geometric panels on [0, 1/2]: [0, s], [s, 2s], ..., [.., 1/2]
    bps = [0.5]
    while bps[-1] > lo_scale:
        bps.append(bps[-1] / 2)
    bps.append(0.0)
    bps = np.array(sorted(bps))
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    lo, hi = bps[:-1], bps[1:]
    x = ((hi - lo) / 2)[:, None] * xg[None, :] + ((hi + lo) / 2)[:, None]
    w = ((hi - lo) / 2)[:, None] * wg[None, :]
    return x.ravel(), w.ravel()


def amplitudes(a, x1, x2, N1=3, N2=150):
    n1 = np.arange(-N1, N1 + 1)
    n2 = np.arange(-N2, N2 + 1)
    e1 = x1 + n1[:, None]
    e2 = x2 + n2[None, :]
    amp = (a / np.pi) * (a * a * e1 ** 2 + e2 ** 2) ** (-0.75)
    var_box = (amp ** 2).sum()
    # tails: |n2| > N2 for |n1| <= N1 (midpoint integral), and |n1| > N1 (sum over n2 ~ 2/alpha^2, alpha >= 2.5a)
    c = N2 + 0.5
    tail = 0.0
    for e in e1[:, 0]:
        al2 = (a * e) ** 2
        for yy in (x2, -x2):
            cc = c + yy
            rt = np.sqrt(al2 + cc * cc)
            tail += 1.0 / (rt * (rt + cc))  # = (1/al2)(1 - cc/rt), stable form
    tail *= (a / np.pi) ** 2
    k = np.arange(N1 + 1, 20000)
    s1 = ((x1 + k) ** -2.0).sum() + ((k - x1) ** -2.0).sum() + 2.0 / 20000
    tail += (a / np.pi) ** 2 * (2.0 / a ** 2) * s1
    return amp, var_box + tail, n1, n2


def g_and_S(a, x1, x2, K=32, M=4000):
    amp, sumsq, n1, n2 = amplitudes(a, x1, x2)
    i0 = (len(n1) // 2, len(n2) // 2)
    a0 = amp[i0]
    flat = amp.copy()
    flat[i0] = 0.0
    flat = flat.ravel()
    idx = np.argpartition(flat, -K)[-K:]
    top = flat[idx]
    rest_var = 0.5 * (sumsq - a0 ** 2 - (top ** 2).sum())
    rest_var = max(rest_var, 0.0)
    th = rng.random((M, K))
    Y = np.cos(2 * np.pi * th) @ top + np.sqrt(rest_var) * rng.standard_normal(M)
    y = np.abs(Y)
    m = np.minimum(1.0, y / a0)
    psi = (2 / np.pi) * (y * np.arcsin(m) - a0 * (1 - np.sqrt(1 - m * m)))
    return psi.mean(), np.sqrt(sumsq), a0


def run(a, nodes=6, K=32, M=4000):
    x1s, w1 = panels(1e-3 / a, nodes)
    x2s, w2 = panels(1e-3, nodes)
    G = 0.0
    S = 0.0
    At = 0.0
    for x1, wa in zip(x1s, w1):
        for x2, wb in zip(x2s, w2):
            g, s, a0 = g_and_S(a, x1, x2, K=K, M=M)
            G += wa * wb * g
            S += wa * wb * s
    # Lt = (2/pi^2) int_{[-a/2,a/2]x[-1/2,1/2]} |z|^{-3/2} dz  (radial formula, r = u^2 substitution)
    xg, wg = np.polynomial.legendre.leggauss(200)
    Rmax = 0.5 * np.hypot(a, 1.0)
    edges = np.unique(np.concatenate([np.linspace(0, np.sqrt(Rmax), 400), [np.sqrt(0.5), np.sqrt(0.5 * a)]]))
    tot = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        u = (hi - lo) / 2 * xg + (hi + lo) / 2
        w = (hi - lo) / 2 * wg
        r = u * u
        th = np.full_like(r, 2 * np.pi)
        m1 = (r > 0.5) & (r <= 0.5 * a)
        th[m1] = 4 * np.arcsin(0.5 / r[m1])
        m2 = r > 0.5 * a
        th[m2] = 4 * (np.arcsin(np.minimum(1, 0.5 / r[m2])) - np.arccos(np.minimum(1, 0.5 * a / r[m2])))
        tot += np.sum(w * 2 * u * r ** -0.5 * th)  # dr = 2u du
    Lt = 2 / np.pi ** 2 * tot
    return Lt, Lt + 4 * G, 4 * S


if __name__ == "__main__":
    nodes = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    M = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    ratios = [float(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [1, 4, 16, 64]
    for a in ratios:
        Lt, Lam, S = run(a, nodes=nodes, M=M)
        print(f"a/b={a:6.0f}  Lt={Lt:.4f}  Lam={Lam:.4f}  Lam/Lt={Lam/Lt:.4f}  S={S:.4f}  S/sqrt6={S/np.sqrt(6):.4f}  S/sqrt2={S/np.sqrt(2):.4f}"
              f"  [nodes={nodes}, M={M}]", flush=True)
