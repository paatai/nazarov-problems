"""Numerical sanity check (evidence only) of the sparse-side bound for n = 2.

f = (f_1, f_2), g = (g_1, g_2), f_j = U(x/P_j) 1_[0,1), g_j = V(x/P_j) 1_[0,1), P_1 = 2^-a, P_2 = 2^-(a+K).
For every interval Q = [i h, j h) on the finest grid h = P_2/8 inside [0,1):
  a_Q  = <<f>>_Q . <<g>>_Q            (Minkowski dot product of the two zonotopes; (1,1) form case)
  A_Q  = avg_{Q x Q} |g(x) . f(y)|     (pointwise case, dual test function g)
M(x) = sup_{Q containing x} (.) on [0,1); outside [0,1) the sup over Q' = Q cap [0,1) of (|Q'|/|Q|)^2 (.)_{Q'}
is integrated in t (Q' restricted to grid intervals, so the outside value is a lower estimate of the sup).
Proof bounds being tested (K large): sup_Q a_Q <= 3/4, int M_form <= 5/4; int M_pw <= 1/2 + 3 sqrt(n)/4.
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np

DESIGNS = {
    "haar":        ([1, -1, 0, 0, 0, 0, 0, 0], [0, 0, 1, -1, 0, 0, 0, 0]),
    "interleaved": ([1, 0, -1, 0, 0, 0, 0, 0], [0, 1, 0, -1, 0, 0, 0, 0]),
}


def build(design, a, K):
    u, v = (np.array(t) for t in DESIGNS[design])
    N = 2 ** (a + K + 3)
    x = np.arange(N)
    vals_f, vals_g = [], []
    for j, Pexp in enumerate((a, a + K)):
        cells_per_eighth = 2 ** (a + K + 3 - Pexp - 3)
        idx = (x // cells_per_eighth) % 8
        vals_f.append(u[idx])
        vals_g.append(v[idx])
    F = np.stack(vals_f, 1)
    Gv = np.stack(vals_g, 1)
    return F, Gv, N


def run(design="interleaved", a=3, K=6):
    F, Gv, N = build(design, a, K)
    gens = np.array([(p, q) for p in (-1, 0, 1) for q in (-1, 0, 1)])
    code = lambda A: (A[:, 0] + 1) * 3 + (A[:, 1] + 1)
    cf, cg = code(F), code(Gv)
    onehot = lambda c: np.eye(9)[c]
    Sf = np.vstack([np.zeros(9), np.cumsum(onehot(cf), 0)])
    Sg = np.vstack([np.zeros(9), np.cumsum(onehot(cg), 0)])
    thetas = np.pi / 8 + np.arange(8) * np.pi / 4
    th = np.stack([np.cos(thetas), np.sin(thetas)], 1)
    sg = np.sign(gens @ th.T)                     # (9, 8)
    absdot = np.abs(gens @ gens.T).astype(float)   # (9, 9) |u . v|
    Mform = np.zeros(N)
    Mpw = np.zeros(N)
    max_a = 0.0
    left_form, left_pw = [], []   # (|Q'|, value) for Q' = [0, b)
    right_form, right_pw = [], []
    for i in range(N):
        wf = (Sf[i + 1:] - Sf[i]) / np.arange(1, N - i + 1)[:, None]   # rows: j = i+1..N
        wg = (Sg[i + 1:] - Sg[i]) / np.arange(1, N - i + 1)[:, None]
        # vertices of Z_g: b_k = sum_u wg_u sgn(theta_k . u) u
        B = np.einsum('ju,uk,ud->jkd', wg, sg, gens)                     # (J, 8, 2)
        hf = np.einsum('jv,jkv->jk', wf, np.abs(np.einsum('vd,jkd->jkv', gens, B)))
        aQ = hf.max(1)
        AQ = np.einsum('ju,uv,jv->j', wg, absdot, wf)
        max_a = max(max_a, aQ.max())
        sa = np.maximum.accumulate(aQ[::-1])[::-1]
        sA = np.maximum.accumulate(AQ[::-1])[::-1]
        Mform[i:] = np.maximum(Mform[i:], sa)
        Mpw[i:] = np.maximum(Mpw[i:], sA)
        if i == 0:
            left_form = (np.arange(1, N + 1) / N, aQ.copy())
            left_pw = (np.arange(1, N + 1) / N, AQ.copy())
        right_form.append(((N - i) / N, aQ[-1]))
        right_pw.append(((N - i) / N, AQ[-1]))

    def outside(pairs):
        L, val = pairs
        L = np.asarray(L)
        val = np.asarray(val)
        t = np.concatenate([np.linspace(0, 1, 4001)[1:], np.geomspace(1, 1e6, 4000)[1:]])
        dt = np.diff(np.concatenate([[0.0], t]))
        tot = 0.0
        for tt, d in zip(t, dt):
            tot += d * np.max((L / (L + tt)) ** 2 * val)
        return tot + np.max(val) / 1e6   # tail ~ max val * int_{1e6}^inf t^-2

    rf = (np.array([p[0] for p in right_form]), np.array([p[1] for p in right_form]))
    rp = (np.array([p[0] for p in right_pw]), np.array([p[1] for p in right_pw]))
    out_form = outside(left_form) + outside(rf)
    out_pw = outside(left_pw) + outside(rp)
    in_form, in_pw = Mform.mean(), Mpw.mean()
    return dict(design=design, a=a, K=K, N=N, max_aQ=max_a, int_in_form=in_form, int_out_form=out_form,
                int_form=in_form + out_form, int_in_pw=in_pw, int_out_pw=out_pw, int_pw=in_pw + out_pw)


if __name__ == "__main__":
    design = sys.argv[1] if len(sys.argv) > 1 else "interleaved"
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    K = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    r = run(design, a, K)
    for k, v in r.items():
        print(f"{k:14s} {v}")
