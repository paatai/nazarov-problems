# Hostile auditor H -- evidence only (not proof).
# Radial finite-volume (Scharfetter-Gummel, implicit Euler) solver for the coupled system
#   d_t rho1 - Lap rho1 + chi div(rho1 grad (-Lap)^{-1} rho2) = -eps rho1 rho2,   d_t rho2 = -eps rho1 rho2,
# rho2(0) = theta*eta (eta = 1 on B_1, smooth cutoff on [1, 1.2]); rho1(0) a ring of mass M0 centred at |x| = L - 1.
# Unknown n = 2 pi r rho1; flux F = -(n' - n V'), V = log r + Phi, Phi' = -chi A / r, A(r) = int_0^r rho2 s ds.
# Along the computed solution it tests, with D(t) = ||rho1(0)||_1 - ||rho1(t)||_1 and M(1/2,t) = mass of rho1 in B_{1/2}:
#   Prop 3.3(c): D(t+w) - D(t) >= (3/(2 gamma)) (1 - e^{-eps theta w}) M(1/2,t),   w = gamma/4,  t + w <= tau_C;
#   Prop 3.6:    D(t+1) - D(t) >= 0.0396 (1 - e^{-eps theta}) M(1/2,t) / (gamma (1 + log(25 gamma))),  t + 1 <= tau_C.
# Printed ratios are (left side)/(right side); the claims say every ratio is >= 1.
import sys
import numpy as np
from scipy.linalg import solve_banded


def bern(x):
    out = np.ones_like(x)
    m = np.abs(x) > 1e-10
    out[m] = x[m] / np.expm1(x[m])
    return out


def run(gamma, theta, eps, M0, L, h=0.004, R=12.0, dt=0.004, Tmax=200.0, rec=0.02, extra=None):
    chi = gamma / theta
    N = int(round(R / h))
    r = (np.arange(N) + 0.5) * h
    rf = np.arange(1, N) * h
    s = np.clip((r - 1.0) / 0.2, 0.0, 1.0)
    with np.errstate(divide="ignore", over="ignore"):
        eta = np.where(r <= 1.0, 1.0, np.where(s >= 1.0, 0.0, np.exp(1.0 - 1.0 / np.maximum(1.0 - s * s, 1e-300))))
    g = np.exp(-0.5 * ((r - (L - 1.0)) / 0.3) ** 2)
    n = M0 * g / (g.sum() * h)
    I = np.zeros(N)
    rho2 = theta * eta.copy()
    m2_0 = (rho2 * 2 * np.pi * r).sum() * h
    dlogr = np.log(r[1:] / r[:-1])
    half = r < 0.5
    D = 0.0
    tauC = None
    k_rec = max(1, int(round(rec / dt)))
    steps = int(round(Tmax / dt))
    T, DD, MH, M1, D2 = [0.0], [0.0], [n[half].sum() * h], [n.sum() * h], [0.0]
    stop_at = None
    for k in range(steps):
        A = np.cumsum(rho2 * r)[:-1] * h
        dV = dlogr - chi * A / rf * h
        a = bern(-dV)
        c = bern(dV)
        kill = eps * rho2
        ab = np.zeros((3, N))
        diag = 1.0 + dt * kill
        diag[:-1] += dt * a / h ** 2
        diag[1:] += dt * c / h ** 2
        ab[1] = diag
        ab[0, 1:] = -dt * c / h ** 2
        ab[2, :-1] = -dt * a / h ** 2
        n = solve_banded((1, 1), ab, n)
        D += dt * (kill * n).sum() * h
        I += dt * n / (2 * np.pi * r)
        rho2 = theta * eta * np.exp(-eps * I)
        t = (k + 1) * dt
        if tauC is None and D >= np.pi * theta / 2:
            tauC = t
            stop_at = t + 0.1
        if (k + 1) % k_rec == 0:
            T.append(t)
            DD.append(D)
            MH.append(n[half].sum() * h)
            M1.append(n.sum() * h)
            D2.append(m2_0 - (rho2 * 2 * np.pi * r).sum() * h)
        if stop_at is not None and t >= stop_at:
            break
    T, DD, MH, M1, D2 = map(np.array, (T, DD, MH, M1, D2))
    return dict(T=T, D=DD, MH=MH, M1=M1, D2=D2, tauC=tauC, r=r, rho2=rho2, n=n, eta=eta, theta=theta)


def window_ratios(out, gamma, theta, eps, w, const):
    T, D, MH = out["T"], out["D"], out["MH"]
    tC = out["tauC"] if out["tauC"] is not None else T[-1]
    rec = T[1] - T[0]
    kw = int(round(w / rec))
    idx = np.where(T + w <= tC + 1e-12)[0]
    idx = idx[idx + kw < len(T)]
    idx = idx[MH[idx] > 1e-8 * MH.max()]
    if len(idx) == 0:
        return None
    inc = D[idx + kw] - D[idx]
    rhs = const * (1.0 - np.exp(-eps * theta * w)) * MH[idx]
    ratio = inc / rhs
    j = np.argmin(ratio)
    dens = inc / (eps * w * MH[idx]) / (theta / gamma)
    return ratio.min(), T[idx[j]], dens.min(), len(idx)


def report(name, gamma, theta, eps, M0, L, **kw):
    out = run(gamma, theta, eps, M0, L, **kw)
    T, D, M1, D2 = out["T"], out["D"], out["M1"], out["D2"]
    tC = out["tauC"]
    w = gamma / 4.0
    c33 = 3.0 / (2.0 * gamma)
    c36 = 0.0396 / (gamma * (1.0 + np.log(25.0 * gamma)))
    r33 = window_ratios(out, gamma, theta, eps, w, c33)
    r36 = window_ratios(out, gamma, theta, eps, 1.0, c36)
    mass_err = np.max(np.abs(M1 + D - M0)) / M0
    cons_err = np.max(np.abs(D2 - D)) / max(D.max(), 1e-300)
    print(f"[{name}] gamma={gamma:g} theta={theta:g} eps={eps:g} M0={M0:g} L={L:g} h={kw.get('h',0.004)} dt={kw.get('dt',0.004)}: "
          f"tau_C={'%.3f' % tC if tC is not None else 'not reached by T=%.0f' % T[-1]};  max M(1/2,t)/M0={out['MH'].max()/M0:.3f}; "
          f"mass balance err {mass_err:.1e}; |D(kill)-D(rho2)|/maxD {cons_err:.1e}")
    if r33 is not None:
        print(f"    Prop 3.3(c), w=gamma/4={w:g}: min ratio {r33[0]:.3g} at t={r33[1]:.2f} ({r33[3]} windows); "
              f"min (D-increment)/(eps w M(1/2,t)) = {r33[2]:.3g} theta/gamma (claim: >= 0.94 when eps theta w <= 1)")
    else:
        print(f"    Prop 3.3(c), w={w:g}: no admissible window (tau_C too small)")
    if r36 is not None:
        print(f"    Prop 3.6, w=1: min ratio {r36[0]:.3g} at t={r36[1]:.2f} ({r36[3]} windows); "
              f"min (D-increment)/(eps M(1/2,t)) = {r36[2]:.3g} theta/gamma")
    # depletion profile at the end of the run (tau_C if reached)
    r, rho2, eta, n = out["r"], out["rho2"], out["eta"], out["n"]
    q = rho2 / np.maximum(theta * eta, 1e-300)
    probe = [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]
    prof = ", ".join(f"{p:g}:{q[min(int(p / (r[1]-r[0])), len(r)-1)]:.2f}" for p in probe)
    print(f"    rho2/(theta eta) at the end, at radii {prof};  E|X|^2 of rho1 at the end = {(r**2*n).sum()/n.sum():.3f}")
    sys.stdout.flush()
    return out


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "a"):
        report("A", 100.0, 1.0, 1e-2, 30.0, 8.0)
        report("A-fine", 100.0, 1.0, 1e-2, 30.0, 8.0, h=0.002, dt=0.002)
        report("B", 100.0, 1.0, 1e-3, 100.0, 8.0, Tmax=400.0)
        report("C", 100.0, 1.0, 3e-3, 15.0, 16.0, Tmax=400.0)
    if which in ("all", "b"):
        report("D", 400.0, 1.0, 2e-3, 40.0, 8.0, h=0.0025, dt=0.004, Tmax=600.0)
        report("E (tau_C infinite, eps theta = 1)", 100.0, 1.0, 1.0, 1.2, 8.0, Tmax=80.0)
        report("F (tau_C infinite, eps theta = 10)", 100.0, 1.0, 10.0, 1.2, 8.0, Tmax=80.0, dt=0.002)
