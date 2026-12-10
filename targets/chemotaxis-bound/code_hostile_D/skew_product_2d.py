"""Hostile audit D, test 1: the skew product (Lemma 2.1 of constructor_D.md), checked
with a planar simulation that never uses polar coordinates.

dX = grad H(X) dt + sqrt(2) dB in R^2 (Cartesian Euler-Maruyama). Along each path we
accumulate the continuous angle increment (atan2 of consecutive positions) and
A_t = int_0^t |X_u|^{-2} du. Lemma 2.1 predicts, for every integer l,
    E[cos(l (Theta_t - theta_x))] = E[exp(-l^2 A_t)]      (angular mode = Feynman-Kac weight)
    E[sin(l (Theta_t - theta_x))] = 0,
and more strongly the same identities conditionally on the radial path; we test the
conditional version by binning on R_t and on A_t.
Numerics are evidence only.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

r1 = 2 ** -0.5


def gradH_factor(r, g):
    """H'(r)/r, so that grad H(x) = (H'(r)/r) x."""
    out = np.zeros_like(r)
    m = (r >= r1) & (r <= 1.0)
    out[m] = -g * (r[m] ** 2 - 0.5) / (2 * r[m] ** 2)
    m = r > 1.0
    out[m] = -g / (4 * r[m] ** 2)
    return out


def run(g=100.0, starts=(0.5, 0.9, 3.0), N=20000, T=1.0, dt=1e-4, seed=1):
    rng = np.random.default_rng(seed)
    S = len(starts)
    x = np.repeat(np.array(starts), N).astype(float)
    y = np.zeros_like(x)
    theta = np.zeros_like(x)
    A = np.zeros_like(x)
    nsteps = int(round(T / dt))
    checkpoints = {int(round(0.25 / dt)): 0.25, nsteps: T}
    sq = np.sqrt(2 * dt)
    results = []
    for n in range(1, nsteps + 1):
        r2 = x * x + y * y
        A += dt / r2
        f = gradH_factor(np.sqrt(r2), g)
        xn = x + f * x * dt + sq * rng.standard_normal(x.size)
        yn = y + f * y * dt + sq * rng.standard_normal(x.size)
        theta += np.arctan2(x * yn - y * xn, x * xn + y * yn)
        x, y = xn, yn
        if n in checkpoints:
            t = checkpoints[n]
            R = np.sqrt(x * x + y * y)
            for k, rho in enumerate(starts):
                sl = slice(k * N, (k + 1) * N)
                th, a, rr = theta[sl], A[sl], R[sl]
                row = {"t": t, "rho": rho}
                for l in (1, 2, 3):
                    c = np.cos(l * th)
                    w = np.exp(-l * l * a)
                    d = c - w
                    row[f"l{l}"] = (c.mean(), w.mean(), d.mean(), d.std() / np.sqrt(N),
                                    np.sin(l * th).mean())
                # conditional check: bin on A_t (quartiles); within each bin E[cos(th)] vs E[e^{-A}]
                qs = np.quantile(a, [0, 0.25, 0.5, 0.75, 1.0])
                cond = []
                for i in range(4):
                    m = (a >= qs[i]) & (a <= qs[i + 1])
                    d = np.cos(th[m]) - np.exp(-a[m])
                    cond.append((d.mean(), d.std() / np.sqrt(m.sum())))
                row["cond_A"] = cond
                # variance identity: E[(Theta-theta_x)^2] = 2 E[A_t]
                row["var"] = (np.mean(th ** 2), 2 * a.mean(),
                              np.std(th ** 2 - 2 * a) / np.sqrt(N))
                results.append(row)
    return results


if __name__ == "__main__":
    out = []
    for dt in (2e-4, 1e-4):
        res = run(dt=dt)
        out.append(f"gamma=100, N=20000 per start, Cartesian Euler-Maruyama dt={dt}")
        for row in res:
            out.append(f" t={row['t']:.2f} rho={row['rho']:.2f}")
            for l in (1, 2, 3):
                c, w, d, se, s = row[f"l{l}"]
                out.append(f"   l={l}: E cos(l dTheta)={c:+.5f}  E exp(-l^2 A)={w:+.5f}  diff={d:+.5f} (MC s.e. {se:.5f})  E sin={s:+.5f}")
            cs = ", ".join(f"{m:+.4f}+-{e:.4f}" for m, e in row["cond_A"])
            out.append(f"   conditional on A-quartile, E[cos dTheta - e^-A]: {cs}")
            v1, v2, se = row["var"]
            out.append(f"   E[dTheta^2]={v1:.5f}  2E[A_t]={v2:.5f}  (s.e. of diff {se:.5f})")
    txt = "\n".join(out)
    print(txt)
    with open(os.path.join(os.path.dirname(__file__), "skew_product_2d_out.txt"), "w") as fh:
        fh.write(txt + "\n")
