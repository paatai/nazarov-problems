"""Planar s-homogeneous model in R^3: density |x'|^{s-2} g(log|x'|) on the plane R^2 x {0}, g slowly varying.
c(s)  = in-plane field magnitude of the pure homogeneous density (log-scale convolution, absolutely convergent);
c'(s) = normal field above the centre = pi B(s/2,1/2).  Closed forms checked:
  c(s) = 2 pi G((3-s)/2) G(s/2) / (G((s+1)/2) G((2-s)/2)),   rho(s) = c'/c = (sqrt(pi)/2) G(1-s/2)/G((3-s)/2).
Then the compactly supported construction with a trapezoidal g in log-scale (plateau P, ramps W) is evaluated directly."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma, beta
from ringfield import ring_field


def Fr_ring(rho, r, s):
    return float(ring_field(rho, 0.0, r, 0.0, s)[0])


def c_closed(s):
    return 2 * np.pi * gamma((3 - s) / 2) * gamma(s / 2) / (gamma((s + 1) / 2) * gamma((2 - s) / 2))


def rho_closed(s):
    return 0.5 * np.sqrt(np.pi) * gamma(1 - s / 2) / gamma((3 - s) / 2)


def radial_field(r, s, g, umin, umax, brk):
    """radial in-plane field at radius r of the density rho^{s-2} g(log rho) (rings: mass 2 pi rho^{s-1} g drho)."""
    f = lambda u: 2 * np.pi * np.exp(s * u) * g(u) * Fr_ring(np.exp(u), r, s)
    pts = sorted(set([np.log(r)] + list(brk)))
    pts = [p for p in pts if umin < p < umax]
    edges = [umin] + pts + [umax]
    tot = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        tot += quad(f, a, b, limit=400, epsabs=1e-11, epsrel=1e-10)[0]
    return tot


def normal_field(h, s, g, umin, umax, brk):
    f = lambda u: 2 * np.pi * h * np.exp(s * u) * g(u) * (np.exp(2 * u) + h * h) ** (-(s + 1) / 2)
    edges = [umin] + [p for p in sorted(brk) if umin < p < umax] + [umax]
    return sum(quad(f, a, b, limit=400, epsabs=1e-12, epsrel=1e-11)[0] for a, b in zip(edges[:-1], edges[1:]))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "constants":
        for s in (1.0, 1.25, 1.5, 1.75, 1.9):
            one = lambda u: 1.0
            A = 40.0
            c_num = -radial_field(1.0, s, one, -A, A, [0.0])
            cp = np.pi * beta(s / 2, 0.5)
            print(f"s={s}: c numeric={c_num:.8f} closed={c_closed(s):.8f} | c'={cp:.6f} | rho numeric={cp / c_num:.6f} "
                  f"closed={rho_closed(s):.6f}", flush=True)
    else:
        s = float(sys.argv[2]); P = float(sys.argv[3]); W = float(sys.argv[4])
        g = lambda u: float(np.clip((P + W - abs(u)) / W, 0.0, 1.0))
        brk = [-P - W, -P, P, P + W]
        umin, umax = -P - W, P + W
        rs = np.exp(np.linspace(umin - 1.0, umax + 1.0, 241))
        F = np.array([radial_field(r, s, g, umin, umax, brk) for r in rs])
        on_supp = (rs >= np.exp(umin)) & (rs <= np.exp(umax))
        sup_supp = float(np.max(np.abs(F[on_supp])))
        N0 = normal_field(1.0, s, g, umin, umax, brk)
        print(f"s={s} P={P} W={W}: sup_supp|F|={sup_supp:.6f} (c={c_closed(s):.6f}), N(0,1)={N0:.6f} "
              f"(c'={np.pi * beta(s / 2, 0.5):.6f}), ratio={N0 / sup_supp:.4f}, rho(s)={rho_closed(s):.4f}", flush=True)
