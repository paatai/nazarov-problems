"""Evidence only. Per-ray inequalities behind Proposition O (blind reconstruction F').

For a 1-Lipschitz profile g on [0, inf) with g(0) = 1 and first zero u* <= 1/lam, the flow v' = g(v), v(0) = 0,
Q(t) = g(v(t)), s(t) = -g'(v(t)) must satisfy
  (i)  int_0^{2/lam} Q 1{s >= lam/4} dt >= 1/4,
  (ii) for lam >= 4/5 and beta = 1 - 4(1-lam)/lam: int_0^{3/2} Q 1{s >= beta} dt >= 1/4.
Profiles are piecewise linear (slopes in [-1,1]); on a piece with slope a the flow is solved exactly:
g(v(t)) = g_k exp(a (t - t_k)), so int Q dt over the piece = distance travelled in v.
Also checks the 1D Jacobian identity dPhi_t/dv0 = g(Phi_t v0)/g(v0) by finite differences of the exact flow.
"""
import numpy as np

rng = np.random.default_rng(12345)


def random_profile(lam, kind):
    """Breakpoints u_0=0<...<u_m=u* and slopes a_k (|a_k|<=1) with g(0)=1, g>0 on [0,u*), g(u*)=0, u* <= 1/lam."""
    L = 1.0 / lam
    while True:
        m = int(rng.integers(1, 10))
        if kind == 0:
            a = rng.uniform(-1, 1, m)
        elif kind == 1:  # plateaus and steep descents
            a = np.where(rng.random(m) < 0.6, rng.uniform(-0.05, 0.05, m), -1.0)
        else:  # mostly efficient descent with some rises
            a = np.where(rng.random(m) < 0.7, rng.uniform(-1, -0.8, m), rng.uniform(0, 1, m))
        lens = rng.exponential(1.0, m)
        lens *= rng.uniform(0.05, 1.0) * L / lens.sum()
        u = np.concatenate([[0.0], np.cumsum(lens)])
        g = np.concatenate([[1.0], 1.0 + np.cumsum(a * lens)])
        if np.any(g[1:] <= 0):
            k = int(np.argmax(g[1:] <= 0))  # first piece where g reaches 0
            uz = u[k] - g[k] / a[k]
            u = np.concatenate([u[: k + 1], [uz]])
            a = a[: k + 1]
        else:  # close with a slope -1 descent
            u = np.concatenate([u, [u[-1] + g[-1]]])
            a = np.concatenate([a, [-1.0]])
        if u[-1] <= L:
            return u, a


def piece_values(u, a):
    g = np.concatenate([[1.0], 1.0 + np.cumsum(a * np.diff(u))])
    g[-1] = 0.0
    return g


def integral_Q_indicator(u, a, T, thr):
    """int_0^T Q(t) 1{s(t) >= thr} dt for the exact flow started at v=0."""
    g = piece_values(u, a)
    t, acc = 0.0, 0.0
    for k in range(len(a)):
        gk, gk1, ak = g[k], g[k + 1], a[k]
        if gk1 <= 0:  # last piece: infinite time, reaches only the limit
            dt_piece = np.inf
        elif abs(ak) < 1e-14:
            dt_piece = (u[k + 1] - u[k]) / gk
        else:
            dt_piece = np.log(gk1 / gk) / ak
        tau = min(dt_piece, T - t)
        if -ak >= thr and tau > 0:
            acc += gk * tau if abs(ak) < 1e-14 else (gk / ak) * (np.exp(ak * tau) - 1.0)
        t += dt_piece
        if t >= T:
            break
    return acc


def flow_from(v0, T, u, a):
    """Exact flow Phi_T(v0) for v0 in [0,u*)."""
    g = piece_values(u, a)
    k = int(np.searchsorted(u, v0, side="right") - 1)
    gv = g[k] + a[k] * (v0 - u[k])
    v, t = v0, 0.0
    while True:
        gk1, ak = g[k + 1], a[k]
        if gk1 <= 0:
            dt_piece = np.inf
        elif abs(ak) < 1e-14:
            dt_piece = (u[k + 1] - v) / gv
        else:
            dt_piece = np.log(gk1 / gv) / ak
        if t + dt_piece >= T:
            tau = T - t
            return v + (gv * tau if abs(ak) < 1e-14 else (gv / ak) * (np.exp(ak * tau) - 1.0))
        t += dt_piece
        k += 1
        v, gv = u[k], g[k]


def g_at(v, u, a):
    g = piece_values(u, a)
    k = int(np.clip(np.searchsorted(u, v, side="right") - 1, 0, len(a) - 1))
    return g[k] + a[k] * (v - u[k])


def main():
    worst_i, worst_ii, cnt, cnt2 = np.inf, np.inf, 0, 0
    for lam in [0.05, 0.1, 0.25, 0.5, 0.8, 0.9, 0.97, 0.995]:
        for kind in range(3):
            for _ in range(4000):
                u, a = random_profile(lam, kind)
                worst_i = min(worst_i, integral_Q_indicator(u, a, 2.0 / lam, lam / 4.0))
                cnt += 1
                if lam >= 0.8:
                    beta = 1 - 4 * (1 - lam) / lam
                    worst_ii = min(worst_ii, integral_Q_indicator(u, a, 1.5, beta))
                    cnt2 += 1
    print(f"(i)  {cnt} profiles: min int_0^(2/lam) Q 1{{s>=lam/4}} dt = {worst_i:.4f}   (proved: >= 0.25)")
    print(f"(ii) {cnt2} profiles, lam>=0.8: min int_0^(3/2) Q 1{{s>=beta}} dt = {worst_ii:.4f}   (proved: >= 0.25)")
    errs = []
    for _ in range(200):
        u, a = random_profile(0.5, 0)
        v0 = rng.uniform(0, 0.5 * u[-1])
        T = rng.uniform(0.1, 3.0)
        h = 1e-6 * u[-1]
        d = (flow_from(v0 + h, T, u, a) - flow_from(v0 - h, T, u, a)) / (2 * h)
        ratio = g_at(flow_from(v0, T, u, a), u, a) / g_at(v0, u, a)
        errs.append(abs(d - ratio) / ratio)
    errs = np.array(errs)
    print(f"1D Jacobian identity, 200 cases: median rel. error {np.median(errs):.1e}, "
          f"95% quantile {np.quantile(errs, 0.95):.1e} (finite differences straddling a breakpoint give the outliers)")


if __name__ == "__main__":
    main()
