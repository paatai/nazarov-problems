"""Uniform square, h(x) = eta*(1 - c*cos(pi x) + A*sin(2 pi k x)).  Checks admissibility (r0 = h + D h' > 0, so det DPhi < 0
and (a) holds), and compares the exact supremum of mu(B) over Borel B subset U with prefix sparsity along every boundary
Knothe ray,  sup = int Q,  with the target 1 - phi_{1/2,delta}(s).  Q is computed per ray directly (affine rho: far end if
r1 >= r0, delta*w otherwise) and, on sample rays, by an independent LP.  Evidence (the supremum formula is proved in Section 6).
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import linprog


def setup(eta, c, A, k, n=200001):
    x = np.linspace(0, 1, n)
    g = 1 - c * np.cos(np.pi * x) + A * np.sin(2 * np.pi * k * x)
    gp = c * np.pi * np.sin(np.pi * x) + 2 * np.pi * k * A * np.cos(2 * np.pi * k * x)
    h, hp = eta * g, eta * gp
    s = np.trapezoid(1 - h, x)
    T1 = cumulative_trapezoid(1 - h, x, initial=0.0) / s
    T1 = T1 / T1[-1]
    D = T1 - x
    r0 = h + D * hp
    r1 = (1 - h) * h / s
    return x, h, s, r0, r1


def lp_Q(r0, r1, delta, m=400):
    lam = np.linspace(0, 1, m + 1)
    mid = 0.5 * (lam[1:] + lam[:-1])
    rho = r0 + (r1 - r0) * mid
    dl = 1.0 / m
    A_ub = np.tril(np.ones((m, m))) * dl
    res = linprog(-rho * dl, A_ub=A_ub, b_ub=delta * lam[1:], bounds=[(0, 1)] * m, method="highs")
    return -res.fun


def report(eta, c, A, k, deltas=(0.1, 0.3, 0.5, 0.7, 0.9), lpcheck=False):
    x, h, s, r0, r1 = setup(eta, c, A, k)
    ok = (r0.min() > 0) and (h.max() < 1) and (h.min() > 0)
    P = np.trapezoid(np.maximum(r1 - r0, 0), x)
    crit = P / (2 * (1 - np.sqrt(s)) ** 2)
    out = [f"eta={eta} c={c} A={A} k={k}: s={s:.6f} min r0={r0.min():.3e} admissible={ok} "
           f"P/(2(1-sqrt s)^2)={crit:.4f}"]
    for d in deltas:
        w = 0.5 * (r0 + r1)
        far = d * (r1 + 0.5 * d * (r0 - r1))
        Q = np.where(r1 >= r0, far, d * w)
        supB = np.trapezoid(Q, x)
        target = 1 - (d * np.sqrt(s) + 1 - d) ** 2
        out.append(f"   delta={d}: sup mu(B) = {supB:.6e}, 1-phi(s) = {target:.6e}, ratio = {supB/target:.5f}, "
                   f"mu(R_delta) = {np.trapezoid(far, x):.6e}")
    if lpcheck:
        idx = np.linspace(0, len(x) - 1, 7).astype(int)[1:-1]
        diffs = []
        for i in idx:
            for d in (0.3, 0.7):
                q_lp = lp_Q(r0[i], r1[i], d)
                q_f = (d * (r1[i] + 0.5 * d * (r0[i] - r1[i])) if r1[i] >= r0[i] else d * 0.5 * (r0[i] + r1[i]))
                diffs.append(abs(q_lp - q_f) / q_f)
        out.append(f"   LP check of per-ray maxima on sample rays: max rel diff {max(diffs):.1e} (LP grid 400)")
    print("\n".join(out))


if __name__ == "__main__":
    report(0.01, 0.5, 0.4, 20, lpcheck=True)
    report(0.05, 0.5, 0.4, 10)
    report(0.10, 0.5, 0.4, 6)
    report(0.20, 0.5, 0.4, 4)
    report(0.30, 0.6, 0.35, 3)
    report(0.40, 0.6, 0.3, 3)
    report(0.01, 0.5, 0.4, 2)
