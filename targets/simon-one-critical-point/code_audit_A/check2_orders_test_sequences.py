# Curated by Paata Ivanisvili
# Step 2 (test): H^{(r)}(x^eps) = O(eps^{w-1}) for EVERY degree r <= 2m+1 separately.
# circle: kappa=1, w=2m+2, alpha_n = eps * sum_omega exp(-i omega n) phi_omega(eps n), Omega = regular N-gon
# line:   kappa=2, w=4m+4, x_j = eps^2 (phi_0(eps j) + (-1)^j phi_pi(eps j)), A=(4-y^2)^{2m}
# phi = Gaussians times polynomials/phases (complex on the circle).  Printed: H^{(r)}/eps^{w-1} for eps = 0.2,0.1,0.05
# and the local exponent log2(H(eps)/H(eps/2)) - this should tend to a number >= w-1.
from common_A import *
import sys

mp.dps = 70


def phi(k, t):
    # different complex profiles for the different critical points
    t = mpf(t)
    if k % 3 == 0:
        return mpm.exp(-t * t) * (1 + mpc(0, 1) * t * mpf("0.7"))
    if k % 3 == 1:
        return mpm.exp(-(t - mpf("0.4")) ** 2 * mpf("1.3")) * mpm.expj(mpf("0.9") * t)
    return mpc("0.6", "0.5") * mpm.exp(-(t + mpf("0.3")) ** 2) * (1 - t)


def phir(k, t):
    t = mpf(t)
    if k == 0:
        return mpm.exp(-t * t) * (1 + mpf("0.8") * t)
    return mpf("0.9") * mpm.exp(-(t - mpf("0.4")) ** 2 * mpf("1.2")) * (1 - mpf("0.5") * t)


def table(name, w1, res, degs):
    print(name, " (w-1 = %d)" % w1)
    for r in degs:
        v = [res[e][r] for e in res]
        eps = list(res)
        ratios = [mpm.nstr(v[i] / eps[i] ** w1, 8) for i in range(len(eps))]
        ex = [mpm.nstr(mpm.log(abs(v[i] / v[i + 1])) / mpm.log(2), 6) if v[i + 1] != 0 else "-" for i in range(len(eps) - 1)]
        print("   r=%d  H/eps^%d: %s   local exponents: %s" % (r, w1, "  ".join("%14s" % s for s in ratios), " ".join(ex)))
    sys.stdout.flush()


def run_circle(N, m, Omega=None, epss=("0.2", "0.1", "0.05"), Rmax=None):
    pts = [(2 * mpm.pi * l / N, m) for l in range(N)] if Omega is None else [(o, m) for o in Omega]
    W = weight_circle(pts)
    R = 2 * m if Rmax is None else Rmax
    res = {}
    for e in epss:
        eps = mpf(e)
        T = int(mpf(9) / eps)
        al = [eps * mpm.fsum(mpm.expj(-p[0] * n) * phi(k, eps * n) for k, p in enumerate(pts)) for n in range(-T, T + 1)]
        res[eps] = H_circle_deg(al, W, R)
    lab = "circle N=%d m=%d" % (N, m) if Omega is None else "circle Omega=%s m=%d (NOT a regular polygon)" % ([mpm.nstr(o, 4) for o in Omega], m)
    table(lab, 2 * m + 1, res, range(2, R + 1, 2))


def run_line(m, epss=("0.2", "0.1", "0.05"), only=None):
    W = weight_line(poly_from_roots_pow([4, 0, -1], 2 * m))
    R = 2 * m + 1
    res = {}
    for e in epss:
        eps = mpf(e)
        T = int(mpf(9) / eps)
        x = {}
        for j in range(-T, T + 1):
            v = mpf(0)
            if only != 1:
                v += phir(0, eps * j)
            if only != 0:
                v += (-1) ** (j % 2) * phir(1, eps * j)
            x[j] = eps ** 2 * v
        res[eps] = H_line_deg(x, W, R)
    table("line A=(4-y^2)^%d, m=%d, frequencies %s" % (2 * m, m, {None: "0 and pi", 0: "0 only", 1: "pi only"}[only]), 4 * m + 3, res, range(2, R + 1))


if __name__ == "__main__":
    for N, m in ((1, 2), (1, 3), (2, 2), (2, 3), (3, 2), (3, 3), (1, 4)):
        run_circle(N, m)
    run_circle(0, 3, Omega=[mpf(0), mpm.pi / 2])
    run_circle(0, 2, Omega=[mpf(0), mpm.pi / 2])
    run_line(1)
    run_line(2)
    run_line(3)
