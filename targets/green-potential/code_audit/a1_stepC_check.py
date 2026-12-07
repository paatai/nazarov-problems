"""Independent numerical check of (F1) and Step C of constructor_A.md (section 6.3).

Hostile audit, N006.  Single thread.  Output: a1_output.txt (a few kB).

Conventions as in constructor_A.md: unnormalised H mu(x) = int dmu(t)/(x-t) on R,
omega = Cantor measure on [0,1], atoms z in the gaps at the zeros of H omega,
s_k = (2/9)^k, W_N = smeared atoms of levels < N (half-width eps_N = eps 3^-N),
V_N = (3/2)^N chi_{K_N}, Poisson extensions to the upper half plane.

Checks:
  1. u0 with h(-u0) = 3, theta0 = 3 u0, c0 = 1/2 - theta0 (constructor's F1 constants);
     max |z - centre| / |G| over the zeros (must be <= theta0).
  2. (C1), (C2) at random points of the cones S_z (N = 6, eps = eps_*): minimum ratios
     actual / claimed (must be >= 1).
  3. The cone integral B_N(phi) for N = 2..7 (phi = (3/2)^k on level k), divided by N,
     compared with the claimed lower bound c_* N.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq

M_DISC = 16  # generation used to discretise omega (error is second order by symmetry)


def cantor_intervals(n):
    """Left ends of the 2^n generation-n intervals (length 3^-n)."""
    a = np.array([0.0])
    for k in range(n):
        a = np.concatenate([a, a + 2.0 * 3.0 ** (-k - 1)])
    return np.sort(a)


LEFT_M = cantor_intervals(M_DISC)
LEN_M = 3.0 ** (-M_DISC)
DENS_M = 1.5 ** M_DISC


def H_omega(x):
    """H omega(x) = int domega(t)/(x-t), with omega replaced by omega_M (exact log formula)."""
    a = LEFT_M
    b = LEFT_M + LEN_M
    return DENS_M * np.sum(np.log(np.abs((x - a) / (x - b))))


def gaps_upto(N):
    """List of (k, left end of gap, gap length) for levels k < N."""
    out = []
    for k in range(N):
        lefts = cantor_intervals(k)
        for a in lefts:
            g0 = a + 3.0 ** (-k - 1)
            out.append((k, g0, 3.0 ** (-k - 1)))
    return out


def zeros_upto(N):
    res = []
    for (k, g0, glen) in gaps_upto(N):
        # H omega -> +inf at the left end of the gap, -inf at the right end
        lo = g0 + 1e-9 * glen
        hi = g0 + glen - 1e-9 * glen
        z = brentq(H_omega, lo, hi, xtol=1e-15 * glen, rtol=1e-15, maxiter=200)
        res.append((k, z, g0, glen))
    return res


# ---------------- Poisson extensions ----------------
def P_intervals(xi, eta, a, b, h):
    """Poisson extension of sum h_i chi_[a_i,b_i] and its gradient (d/dxi, d/deta).
    xi, eta: arrays (npts,); a, b, h: arrays (nint,)."""
    X = xi[:, None]
    Y = eta[:, None]
    A = a[None, :] - X
    B = b[None, :] - X
    val = (np.arctan(B / Y) - np.arctan(A / Y)) / np.pi
    # d/dxi of arctan((b-xi)/eta) = -eta/((b-xi)^2+eta^2)
    dxi = (-Y / (B ** 2 + Y ** 2) + Y / (A ** 2 + Y ** 2)) / np.pi
    # d/deta of arctan((b-xi)/eta) = -(b-xi)/((b-xi)^2+eta^2)
    deta = (-B / (B ** 2 + Y ** 2) + A / (A ** 2 + Y ** 2)) / np.pi
    return val @ h, dxi @ h, deta @ h


def constants(c0):
    C3 = 99.0 / (5.0 * c0 ** 2)
    rho = min(c0 / 4.0, np.sqrt(27.0 / (80.0 * C3)))
    eps_star = min(c0 / 2.0, rho / 24.0)
    c_star = np.sqrt(2.0) * rho / (675.0 * np.pi ** 2)
    return C3, rho, eps_star, c_star


def setup(N, zeros, eps):
    epsN = eps * 3.0 ** (-N)
    Z = [(k, z) for (k, z, g0, gl) in zeros if k < N]
    zk = np.array([k for k, _ in Z])
    zz = np.array([z for _, z in Z])
    s = (2.0 / 9.0) ** zk
    Wa, Wb, Wh = zz - epsN, zz + epsN, s / (2 * epsN)
    left = cantor_intervals(N)
    Va, Vb, Vh = left, left + 3.0 ** (-N), np.full(left.shape, 1.5 ** N)
    phi = 1.5 ** zk
    return dict(epsN=epsN, zk=zk, zz=zz, s=s, W=(Wa, Wb, Wh), V=(Va, Vb, Vh), phiWh=phi * Wh)


def main():
    lines = []
    out = lines.append
    Nmax = 7
    zeros = zeros_upto(Nmax)
    # 1. u0 and theta0
    h = lambda u: H_omega(0.5 + u)
    u0 = brentq(lambda u: h(-u) - 3.0, 1e-6, 1.0 / 6.0 - 1e-9, xtol=1e-14)
    theta0 = 3 * u0
    c0 = 0.5 - theta0
    C3, rho, eps_star, c_star = constants(c0)
    dev = [abs(z - (g0 + gl / 2)) / gl for (k, z, g0, gl) in zeros]
    out("Discretisation: omega -> omega_M, M = %d" % M_DISC)
    out("1. u0 = %.6f, theta0 = 3u0 = %.6f, c0 = 1/2 - theta0 = %.6f" % (u0, theta0, c0))
    out("   C3 = %.3f, rho = %.6f, eps_* = %.3e, c_* = %.3e" % (C3, rho, eps_star, c_star))
    out("   zeros of levels < %d: %d;  max |z - centre|/|G| = %.6f (F1 bound theta0 = %.6f)"
        % (Nmax, len(zeros), max(dev), theta0))
    for k in range(Nmax):
        dk = [d for (kk, z, g0, gl), d in zip(zeros, dev) if kk == k]
        out("      level %d: max %.6f" % (k, max(dk)))
    mind = min(min(z - g0, g0 + gl - z) / gl for (k, z, g0, gl) in zeros)
    out("   min dist(z, boundary of G_z)/|G_z| = %.6f (F1 claims >= c0 = %.6f)" % (mind, c0))

    # 2. pointwise (C1), (C2) on cones, N = 6, eps = eps_*
    rng = np.random.default_rng(1)
    N = 6
    S = setup(N, zeros, eps_star)
    gap_of = {z: gl for (k, z, g0, gl) in zeros}
    worst = dict(C1grad=np.inf, C1val=np.inf, C2=np.inf)
    for z, k, s in zip(S["zz"], S["zk"], S["s"]):
        gl = gap_of[z]
        rmin, rmax = 4 * S["epsN"], rho * gl
        npts = 400
        r = np.exp(rng.uniform(np.log(rmin), np.log(rmax), npts))
        th = rng.uniform(np.pi / 4, 3 * np.pi / 4, npts)
        xi = z + r * np.cos(th)
        eta = r * np.sin(th)
        Wv, Wx, Wy = P_intervals(xi, eta, *S["W"])
        Vv, Vx, Vy = P_intervals(xi, eta, *S["V"])
        gradW = np.hypot(Wx, Wy)
        worst["C1grad"] = min(worst["C1grad"], np.min(gradW / (s / (2 * np.pi * r ** 2))))
        worst["C1val"] = min(worst["C1val"], np.min((3 * s * eta / (np.pi * r ** 2)) / Wv))
        worst["C2"] = min(worst["C2"], np.min(Vy / (12.0 / (25 * np.pi) * 4.5 ** k)))
    out("2. N = %d, eps = eps_*: min over %d random cone points of" % (N, 400 * len(S["zz"])))
    out("   |grad W_N| / (s/(2 pi r^2))      = %.4f   (C1, must be >= 1)" % worst["C1grad"])
    out("   (3 s eta/(pi r^2)) / W_N          = %.4f   (C1, must be >= 1)" % worst["C1val"])
    out("   d_eta V_N / ((12/(25 pi)) (9/2)^k) = %.4f   (C2, must be >= 1)" % worst["C2"])

    # 3. cone integral B_N(phi) over the union of the cones S_z
    out("3. cone integral B_N(phi) = int_{union S_z} P[phi W_N] |V_N'| |W_N'|/W_N eta dA, eps = eps_*")
    out("   claimed: B_N >= c_* N with c_* = %.3e;  ||phi||^2_{L^2(W_N)} = N" % c_star)
    nr, nt = 48, 24
    xr, wr = np.polynomial.legendre.leggauss(nr)
    xt, wt = np.polynomial.legendre.leggauss(nt)
    for N in range(2, Nmax + 1):
        S = setup(N, zeros, eps_star)
        total = 0.0
        per_level = np.zeros(N)
        for z, k in zip(S["zz"], S["zk"]):
            gl = gap_of[z]
            L0, L1 = np.log(4 * S["epsN"]), np.log(rho * gl)
            lr = 0.5 * (L1 - L0) * xr + 0.5 * (L1 + L0)
            r = np.exp(lr)
            th = 0.5 * (np.pi / 2) * xt + np.pi / 2
            R, TH = np.meshgrid(r, th, indexing="ij")
            WR = np.outer(0.5 * (L1 - L0) * wr * r ** 2, 0.5 * (np.pi / 2) * wt)  # dA = r dr dth = r^2 dlogr dth
            xi = (z + R * np.cos(TH)).ravel()
            eta = (R * np.sin(TH)).ravel()
            Wv, Wx, Wy = P_intervals(xi, eta, *S["W"])
            Vv, Vx, Vy = P_intervals(xi, eta, *S["V"])
            Pf, _, _ = P_intervals(xi, eta, S["W"][0], S["W"][1], S["phiWh"])
            dens = Pf * 0.5 * np.hypot(Vx, Vy) * (0.5 * np.hypot(Wx, Wy) / Wv) * eta
            contrib = float(np.sum(dens * WR.ravel()))
            total += contrib
            per_level[k] += contrib
        out("   N = %d: B_N = %.5f, B_N/N = %.5f, per-level contributions: %s"
            % (N, total, total / N, " ".join("%.4f" % p for p in per_level)))
    return "\n".join(lines)


if __name__ == "__main__":
    import time
    t0 = time.time()
    txt = main()
    txt += "\n(run time %.1f s, single thread)\n" % (time.time() - t0)
    print(txt)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "a1_output.txt"), "w") as fh:
        fh.write(txt)
