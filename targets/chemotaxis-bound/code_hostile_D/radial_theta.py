"""Hostile audit D, test 2: the angular factor and the origin of gamma^(3/4).

Radial SDE dR = (H'(R) + 1/R) dt + sqrt(2) dW (Euler, dt = 0.05/gamma, reflection at 0).
By Lemma 2.1 (checked independently in skew_product_2d.py), on the ray through the start
    p_t(x, r e^{i theta_x}) = (1/r) d/dr E[ theta(A_t)/2pi ; R_t <= r ]          (exact)
and Theorem D1's first inequality replaces A_t by A_s:
    p_t(x, y) <= (1/r) d/dr E[ theta(A_s)/2pi ; R_t <= r ],  r = |y|          (D1, first bound)
since E[theta(A_s) D_{t-s}(R_s, r)] r dr = E[theta(A_s); R_t in dr] (Markov at s).
We estimate both by weighted histograms in r, together with the radial density D_t(rho, r)
(unweighted histogram / r), E[theta(A_s)] and its bound 12.2 + 1.78 rho/sqrt(s) (Lemma 3.1),
and the tail events of Lemma 4.1. t = 2, s = 1. Numerics are evidence only.
"""
import os
import sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

r1 = 2 ** -0.5


def b(r, g):
    out = 1.0 / r
    m = (r >= r1) & (r <= 1.0)
    out[m] += -g * (r[m] ** 2 - 0.5) / (2 * r[m])
    m = r > 1.0
    out[m] += -g / (4 * r[m])
    return out


def theta_fn(a):
    """vartheta(a) = sum_l exp(-l^2 a), via Poisson summation for small a."""
    a = np.asarray(a, dtype=float)
    out = np.empty_like(a)
    sm = a < 1.0
    asm = a[sm]
    k = np.arange(1, 6)[:, None]
    out[sm] = np.sqrt(np.pi / asm) * (1 + 2 * np.exp(-np.pi ** 2 * k ** 2 / asm).sum(0))
    al = a[~sm]
    l = np.arange(1, 12)[:, None]
    out[~sm] = 1 + 2 * np.exp(-l ** 2 * al).sum(0)
    return out


def run(g, N, t=2.0, s=1.0, seed=7):
    rng = np.random.default_rng(seed)
    nu = g / 2 - 4
    starts = [("plateau", 0.5), ("rho=3", 3.0)]
    for c in (0.85, 0.92, 0.97, 1.0):
        starts.append((f"arrive~{c:.2f}t", np.sqrt(1 + nu * c * t)))
    starts.append(("sqrt(2gt)", np.sqrt(2 * g * t)))
    starts.append(("2sqrt(gt)", 2 * np.sqrt(g * t)))
    S = len(starts)
    rho0 = np.repeat(np.array([v for _, v in starts]), N)
    R = rho0.copy()
    A = np.zeros_like(R)
    Mx = R.copy()
    Mn = R.copy()
    dt = 0.05 / g
    ns = int(round(s / dt))
    nt = int(round(t / dt))
    sq = np.sqrt(2 * dt)
    As = None
    for n in range(1, nt + 1):
        A += dt / (R * R)
        R = R + b(R, g) * dt + sq * rng.standard_normal(R.size)
        R = np.abs(R)
        np.maximum(R, 1e-4, out=R)
        np.maximum(Mx, R, out=Mx)
        np.minimum(Mn, R, out=Mn)
        if n == ns:
            As = A.copy()
    At = A
    ths, tht = theta_fn(As), theta_fn(At)
    h = 0.25 * g ** -0.5
    edges = np.arange(0.30, 1.40 + h, h)
    mids = 0.5 * (edges[1:] + edges[:-1])
    rows = []
    for k, (name, rho) in enumerate(starts):
        sl = slice(k * N, (k + 1) * N)
        Rt, ws, wt = R[sl], ths[sl], tht[sl]
        idx = np.digitize(Rt, edges) - 1
        ok = (idx >= 0) & (idx < mids.size)
        cnt = np.bincount(idx[ok], minlength=mids.size)
        sws = np.bincount(idx[ok], weights=ws[ok], minlength=mids.size)
        swt = np.bincount(idx[ok], weights=wt[ok], minlength=mids.size)
        Dt = cnt / (N * h * mids)
        exact = swt / (2 * np.pi * N * h * mids)
        d1 = sws / (2 * np.pi * N * h * mids)
        j = np.argmax(exact)
        jd = np.argmax(d1)
        jD = np.argmax(Dt)
        Eth = ws.mean()
        bound = 12.2 + 1.78 * rho / np.sqrt(s)
        tail = None
        if name in ("sqrt(2gt)", "2sqrt(gt)"):
            tail = ((Mx[sl] > 2 * rho).mean(), (Mn[sl] < rho / 2).mean(),
                    np.exp(-rho ** 2 / (16 * t)), 2 * np.exp(-rho ** 2 / (256 * t)))
        rows.append(dict(name=name, rho=rho, Eth=Eth, bound=bound,
                         exact_peak=exact[j], exact_r=mids[j], exact_cnt=cnt[j],
                         d1_peak=d1[jd], d1_r=mids[jd], D_peak=Dt[jD], D_r=mids[jD],
                         frac_inside=np.mean(Rt < 1.0), tail=tail))
    return rows


if __name__ == "__main__":
    plan = [(100.0, 50000), (400.0, 25000), (1600.0, 12500)]
    if len(sys.argv) > 1:
        plan = plan[: int(sys.argv[1])]
    lines = ["t=2, s=1; peaks are sup over r in [0.30,1.40] of bin averages (bin width 0.25 gamma^-1/2)",
             "exact = on-ray density p_t(x, r e^{i theta_x}); D1 = first bound of Theorem D1 (A_t -> A_s);",
             "Dpk = sup_r D_t(rho, r) (radial factor); E th = E[theta(A_s)]; bnd = 12.2 + 1.78 rho/sqrt(s)."]
    for g, N in plan:
        rows = run(g, N)
        lines.append(f"\ngamma={g:.0f}  N={N} per start  dt={0.05/g:.2e}  gamma^1/2={g**0.5:.1f} gamma^1/4={g**0.25:.2f} gamma^3/4={g**0.75:.1f}")
        for r in rows:
            lines.append(f" {r['name']:>14s} rho={r['rho']:7.3f}  E th={r['Eth']:8.3f} (bnd {r['bound']:8.2f})  "
                         f"exact={r['exact_peak']:8.3f}@{r['exact_r']:.3f} [n={r['exact_cnt']}]  D1={r['d1_peak']:8.3f}@{r['d1_r']:.3f}  "
                         f"Dpk={r['D_peak']:7.3f}@{r['D_r']:.3f}  P(R_t<1)={r['frac_inside']:.3f}")
            if r["tail"] is not None:
                pm, pt, bm, bt = r["tail"]
                lines.append(f" {'':>14s} Lemma 4.1: P(M_t>2rho)={pm:.2e} (bound {bm:.2e});  P(tau_rho/2<t)={pt:.2e} (bound {bt:.2e})")
        print("\n".join(lines[-len(rows) - 1:]), flush=True)
    with open(os.path.join(os.path.dirname(__file__), "radial_theta_out.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
