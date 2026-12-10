"""Monte Carlo evidence for the pathwise identity (Lemma B) and the R1/R2 exposure bounds
under prescribed time-decreasing radial rho2 (theta = 1, chi = gamma):

  rho2(r,s) = lam(s) on r < a(s),  1 on a(s) <= r < 1,  0 on r >= 1,
  with lam nonincreasing, a nondecreasing, (1-lam) a^2 <= 1/2   (so eaten mass <= pi/2).

Particles: dX = grad Phi(X,s) ds + sqrt(2) dW (Euler-Maruyama, planar), started in B_{1/2}.
Identity:  chi int rho2 = int |grad Phi|^2 + U(X_T,T) - U(X_t,t) - int d_sU + sqrt2 int grad Phi . dW
with U = Phi(0,.) - Phi >= 0 and d_sU <= 0.
Run: python3 mc_identity.py   (single thread, < 10 min)
"""
import sys
import time
import numpy as np

rng = np.random.default_rng(2026)


def make_schedule(kind, gamma, w):
    a_max = 1 / np.sqrt(2)
    if kind == "linear_core":          # core B_{a_max} eaten linearly over the window
        return lambda s: (np.maximum(0.0, 1 - s / w), a_max)
    if kind == "exp_core":             # core eaten fast
        return lambda s: (np.exp(-s), a_max)
    if kind == "static_partial":       # static near-minimiser of the static exposure (R5 numerics)
        lam = min(1.0, 4 * np.log(gamma) / (gamma * a_max ** 2))
        return lambda s: (lam, a_max)
    if kind == "growing_hole":         # hole radius a(s) grows to a_max, lam = 0 inside
        return lambda s: (0.0, a_max * min(1.0, (s + 1e-3) / min(w, 5.0)))
    if kind == "eaten":                # fully eaten core
        return lambda s: (0.0, a_max)
    raise ValueError(kind)


def mu_U(r, lam, a, gamma):
    """mu(r,s) and U(r,s) = int_0^r mu/rho drho for the step profile."""
    inner = r < a
    mid = (r >= a) & (r < 1)
    mu = np.where(inner, lam * r ** 2, np.where(mid, lam * a ** 2 + r ** 2 - a ** 2, lam * a ** 2 + 1 - a ** 2))
    mu = 0.5 * gamma * mu
    rs = np.maximum(r, 1e-300)
    U_in = gamma * lam * r ** 2 / 4
    U_mid = gamma * lam * a ** 2 / 4 + 0.5 * gamma * ((lam * a ** 2 - a ** 2) * np.log(np.maximum(rs, a) / a)
                                                       + (np.minimum(np.maximum(r, a), 1.0) ** 2 - a ** 2) / 2)
    U1 = gamma * lam * a ** 2 / 4 + 0.5 * gamma * ((lam * a ** 2 - a ** 2) * np.log(1 / a) + (1 - a ** 2) / 2)
    U_out = U1 + 0.5 * gamma * (lam * a ** 2 + 1 - a ** 2) * np.log(np.maximum(rs, 1.0))
    U = np.where(inner, U_in, np.where(mid, U_mid, U_out))
    rho2 = np.where(inner, lam, np.where(mid, 1.0, 0.0))
    return mu, U, rho2


def run(gamma, w, kind, start, N, dt):
    sched = make_schedule(kind, gamma, w)
    if start == "uniform":
        rad = 0.5 * np.sqrt(rng.uniform(size=N))
    else:
        rad = np.full(N, float(start))
    ang = rng.uniform(0, 2 * np.pi, N)
    X = np.stack([rad * np.cos(ang), rad * np.sin(ang)])
    nsteps = int(round(w / dt))
    A = np.zeros(N); F = np.zeros(N); J = np.zeros(N); MART = np.zeros(N)
    lam, a = sched(0.0)
    r = np.hypot(X[0], X[1])
    _, U0, _ = mu_U(r, lam, a, gamma)
    sq = np.sqrt(2 * dt)
    for n in range(nsteps):
        s = n * dt
        lam, a = sched(s)
        lam2, a2 = sched(s + dt)
        r = np.hypot(X[0], X[1])
        mu, U, rho2 = mu_U(r, lam, a, gamma)
        _, Unext_t, _ = mu_U(r, lam2, a2, gamma)
        dsU = (Unext_t - U) / dt
        rs = np.maximum(r, 1e-12)
        coef = -mu / rs ** 2                         # grad Phi = coef * X
        g0 = coef * X[0]; g1 = coef * X[1]
        dW0 = rng.standard_normal(N) * sq; dW1 = rng.standard_normal(N) * sq
        A += rho2 * dt
        F += (mu / rs) ** 2 * dt
        J += dsU * dt
        MART += g0 * dW0 + g1 * dW1                  # sqrt2 int gradPhi.dW  (dW already scaled by sqrt2)
        X[0] += g0 * dt + dW0
        X[1] += g1 * dt + dW1
    lamT, aT = sched(w)
    rT = np.hypot(X[0], X[1])
    _, UT, _ = mu_U(rT, lamT, aT, gamma)
    chiA = gamma * A
    resid = chiA - (F + UT - U0 - J + MART)
    return dict(chiA=chiA.mean(), chiA_se=chiA.std() / np.sqrt(N), F=F.mean(), U0=U0.mean(), UT=UT.mean(),
                J=J.mean(), mart=MART.mean(), mart_se=MART.std() / np.sqrt(N), resid=resid.mean(),
                resid_se=resid.std() / np.sqrt(N), EX2T=(rT ** 2).mean(), Jmax=J.max())



def main():
    t0 = time.time()
    print("=== Unit windows (R2 test; proof threshold gamma >= 1e4, here evidence only) ===")
    print("R2 proof bound for chi E int_t^{t+1} rho2 (gamma>=1e4):  2.07/(1+log 2 gamma)")
    for gamma in [200.0, 1000.0]:
        dt = 0.05 / gamma
        for kind in ["linear_core", "exp_core", "static_partial", "growing_hole", "eaten"]:
            for start in [0.0, 0.5, "uniform"]:
                res = run(gamma, 1.0, kind, start, N=3000, dt=dt)
                print(f"gamma={gamma:6.0f} {kind:15s} start={str(start):8s} chi E A={res['chiA']:8.3f}+-{res['chiA_se']:.3f}"
                      f"  E F={res['F']:8.3f} E U0={res['U0']:6.3f} E UT={res['UT']:6.3f} E J={res['J']:8.3f} (max {res['Jmax']:.2e} <=0)"
                      f"  identity resid={res['resid']:+.3f}+-{res['resid_se']:.3f}  mart={res['mart']:+.3f}"
                      f"  2.07/(1+log2g)={2.07 / (1 + np.log(2 * gamma)):.3f}", flush=True)
    print(f"elapsed {time.time() - t0:.1f}s", flush=True)

    print("\n=== Long window w = gamma/4 (R1 test: proved chi E int rho2 >= 1.51 w for gamma>=200, w>=gamma/4) ===")
    gamma = 200.0
    w = gamma / 4
    for kind in ["linear_core", "static_partial", "eaten"]:
        res = run(gamma, w, kind, "uniform", N=1000, dt=0.1 / gamma)
        print(f"gamma={gamma:6.0f} w={w:5.1f} {kind:15s} chi E A / w = {res['chiA'] / w:7.3f}  (proved bound 1.51)  "
              f"E F/w={res['F'] / w:7.3f}  identity resid={res['resid']:+.3f}+-{res['resid_se']:.3f} E|X_T|^2={res['EX2T']:.3f}",
              flush=True)
    print(f"elapsed {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
