# Hostile audit G -- evidence only (not proof). Radial solver for system (1.4) of KNRY:
#   d_t rho1 - Lap rho1 + div(rho1 grad Phi) = -eps rho1 rho2,  d_t rho2 = -eps rho1 rho2,
#   Phi = chi (-Lap)^{-1} rho2,  Phi'(r) = -(chi/r) int_0^r rho2(s) s ds.
# n = 2 pi r rho1 (radial mass density), Scharfetter-Gummel fluxes with V = Phi + log r,
# implicit Euler (lagged drift), rho2 = theta eta exp(-eps * int_0^t rho1) (exact in the exposure).
# Reports tau_C (consumed mass pi theta / 2) and compares with the bounds of constructor G
# (Theorem A explicit lower bound; the scales of Theorem B, whose constants are not explicit).
import sys
import numpy as np
from scipy.linalg import solve_banded


def Bfun(x):
    out = np.ones_like(x)
    m = np.abs(x) > 1e-12
    out[m] = x[m] / np.expm1(x[m])
    return out


def eta_fn(r, R_eta=1.1):
    out = np.ones_like(r)
    m = (r > 1) & (r < R_eta)
    s = (r[m] - 1) / (R_eta - 1)
    # smooth step from 1 to 0
    f = lambda x: np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0)
    out[m] = f(1 - s) / (f(1 - s) + f(s))
    out[r >= R_eta] = 0.0
    return out


def solve(gamma, theta, eps, M0, L, h=0.005, dt=2e-4, tmax=40.0, R_extra=10.0, verbose=False):
    chi = gamma / theta
    R = L + R_extra
    N = int(round(R / h))
    r = (np.arange(N) + 0.5) * h
    eta = eta_fn(r)
    omega = (eta * 2 * np.pi * r).sum() * h / np.pi
    rho2_0 = theta * eta
    # rho1(0): uniform planar density on L/2 <= r <= L, mass M0
    p1 = np.where((r >= L / 2) & (r <= L), 1.0, 0.0)
    n = 2 * np.pi * r * p1
    n *= M0 / (n.sum() * h)
    expo = np.zeros(N)
    D = 0.0
    t = 0.0
    tau = None
    logr = np.log(r)
    D_full = (rho2_0 * 2 * np.pi * r).sum() * h
    while t < tmax:
        rho2 = rho2_0 * np.exp(-eps * expo)
        enc = np.cumsum(rho2 * r) * h          # int_0^r rho2 s ds (left-Riemann; fine at h small)
        Phip = -chi * enc / r
        Phi = np.cumsum(Phip) * h
        V = Phi + logr
        dV = np.diff(V)
        up = Bfun(dV) / h ** 2
        lo = Bfun(-dV) / h ** 2
        diag = np.zeros(N)
        diag[:-1] -= lo
        diag[1:] -= up
        ab = np.zeros((3, N))
        ab[0, 1:] = -dt * up
        ab[1, :] = 1 - dt * diag + dt * eps * rho2
        ab[2, :-1] = -dt * lo
        n = solve_banded((1, 1), ab, n)
        p1 = n / (2 * np.pi * r)
        expo += dt * p1
        t += dt
        rho2_new = rho2_0 * np.exp(-eps * expo)
        D = D_full - (rho2_new * 2 * np.pi * r).sum() * h
        if D >= np.pi * theta / 2:
            tau = t
            break
    return tau, omega, n.sum() * h


def bounds(gamma, theta, eps, M0, L, omega):
    lp = lambda x: max(np.log(x), 0.0)
    LamA = max(1.0, gamma, 8 * min(lp(eps * M0 * L ** 2), lp(2 * M0 / theta)))
    lowA = L ** 2 / (16 * (omega + 4) * LamA)
    LamD = max(gamma, 8 * lp(eps * M0 * L ** 2))       # paper's Theorem D(ii)
    lowD = L ** 2 / (16 * (omega + 4) * LamD)
    return lowA, lowD


if __name__ == "__main__":
    cases = [
        # (gamma, theta, eps, M0, L)  -- diffusion-dominated: log(eps M0) >> gamma
        (20.0, 1.0, 1.0, np.exp(15.0), 16.0),
        (20.0, 1.0, 1.0, np.exp(30.0), 16.0),
        (20.0, 1.0, 1.0, np.exp(60.0), 16.0),
        # chemotaxis-dominated: gamma >> log(eps M0)
        (200.0, 1.0, 1.0, np.exp(8.0), 16.0),
        (200.0, 1.0, 1.0, np.exp(15.0), 16.0),
        # second alternative of Theorem A: M0/theta < (pi/4) e^{gamma/8}, eps theta large
        (40.0, 1.0, 100.0, 10.0, 16.0),
        (40.0, 1.0, 1e4, 10.0, 16.0),
    ]
    args = sys.argv[1:]
    fine = "--fine" in args
    args = [a for a in args if a != "--fine"]
    h, dt = (0.0025, 1e-4) if fine else (0.005, 2e-4)
    sel = [int(a) for a in args] if args else range(len(cases))
    print(f"# mesh h={h}, dt={dt}")
    for k in sel:
        g, th, e, M0, L = cases[k]
        tau, omega, m_end = solve(g, th, e, M0, L, h=h, dt=dt)
        lowA, lowD = bounds(g, th, e, M0, L, omega)
        a_diff = np.log(e * M0 / g)
        print(f"case {k}: gamma={g:g} theta={th:g} eps={e:g} log(M0)={np.log(M0):.2f} L={L:g} omega={omega:.3f}")
        print(f"   tau_C(numerical) = {tau:.4f}   (rho1 mass lost by tau_C: {M0 - m_end:.4f}; pi theta/2 = {np.pi*th/2:.4f})")
        print(f"   Theorem A lower bound {lowA:.4g} (paper Thm D(ii): {lowD:.4g});  "
              f"scales: 4L^2/gamma={4*L**2/g:.3g}, L^2/(4 log(eps M0/gamma))={L**2/(4*a_diff) if a_diff>0 else np.inf:.3g}, "
              f"(L/2)^2/(4 log(eps M0/gamma))={(L/2)**2/(4*a_diff) if a_diff>0 else np.inf:.3g}")
        sys.stdout.flush()
