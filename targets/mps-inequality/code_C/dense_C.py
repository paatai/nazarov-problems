"""Constructor C: joint optimisation over DENSE 1-separated sets (no dilation possible) and large-N free search.

dense:  gaps g_j = 1 + V * s_j / (s_0 + sum_k s_k), s = exp(x)  =>  g_j >= 1 and sum_j (g_j - 1) < V
        (total twist lam_N - lam_1 - (N-1) < V).  Joint L-BFGS over (x, a), several starts.
free:   gaps in [1, 4], continuation from the stored N=128 optimum (constructor A) to N = 192, 256, 384, 512.
"""
import numpy as np, sys, time, json
sys.path.insert(0, '.')
from ccore import *


def dense_param(N, V):
    def lam_of(x):
        s = np.exp(x - x.max())
        tot = s.sum()
        g = 1.0 + V * s[1:] / tot
        return np.concatenate([[0.0], np.cumsum(g)])

    def dT(x, dl):
        s = np.exp(x - x.max())
        tot = s.sum()
        dg = np.cumsum(dl[::-1])[::-1][1:]          # dR/dg_j, j = 1..N-1
        q = s / tot                                  # q_0 (slack), q_1..q_{N-1}
        # g_j = 1 + V q_j (j>=1);  dq_j/dx_k = q_j (delta_jk - q_k)
        v = np.concatenate([[0.0], dg])
        return V * (q * v - q * np.dot(q, v))

    return lam_of, dT


def exp_dense(Ns, Vs, rng, nst=3):
    out = {}
    for N in Ns:
        rz = best_fixed(np.arange(N, dtype=float), rng, nrand=1)[0]
        for V in Vs:
            lam_of, dT = dense_param(N, V)
            best = (np.inf, None, None, None)
            starts_x = [("uniform", np.zeros(N)), ("slack", np.concatenate([[5.0], np.zeros(N - 1)])),
                        ("random", rng.normal(0, 2, N)), ("lowrank", np.concatenate([[0.0], -0.5 * np.log(np.arange(1, N))])),
                        ("dyadic", np.concatenate([[0.0], np.where((np.arange(1, N) & np.arange(0, N - 1)) == 0, 4.0, -4.0)]))][:nst + 2]
            for nm, x0 in starts_x:
                lam0 = lam_of(x0)
                r0, a0, _ = best_fixed(lam0, rng, nrand=0)
                x, a = opt_joint(lam_of, dT, x0, [(-30, 30)] * N, a0, span_max=N + V + 2, eps_seq=(1e-3, 1e-5), maxiter=2500)
                lam = lam_of(x)
                r = rho_exact(lam, a, graded=False)
                if r < best[0]:
                    best = (r, lam, a, nm)
                print("  N=%d V=%.2f start=%-8s fixed=%.5f joint=%.5f" % (N, V, nm, r0, r), flush=True)
            lam = best[1]
            g = np.diff(lam)
            rg = rho_exact(lam, best[2])
            big = np.argsort(g)[::-1][:8]
            print("N=%d V=%.2f int=%.5f best=%.5f ratio=%.4f start=%s  total twist=%.3f  #gaps>1.01=%d  largest gaps at ranks %s (sizes %s)" %
                  (N, V, rz, rg, rg / rz, best[3], float(lam[-1] - (N - 1)), int(np.sum(g > 1.01)),
                   (np.sort(big) + 1).tolist(), np.round(g[np.sort(big)], 3).tolist()), flush=True)
            out["dense_N%d_V%.2f" % (N, V)] = dict(N=N, V=V, int=rz, best=rg, lam=lam.tolist(),
                                                  a_re=best[2].real.tolist(), a_im=best[2].imag.tolist())
    return out


def exp_free(Ns, rng):
    d = json.load(open('../code_A/cont_N128.json'))
    lam = np.array(d['lam'])
    a = np.array(d['a_re']) + 1j * np.array(d['a_im'])
    out = {}
    for N in Ns:
        t0 = time.time()
        g_old = np.diff(lam)
        x_old = np.linspace(0, 1, len(g_old))
        x_new = np.linspace(0, 1, N - 1)
        g0 = np.interp(x_new, x_old, g_old)
        ja = np.arange(1, len(a) + 1) * a
        ja_new = np.interp(np.linspace(0, 1, N), np.linspace(0, 1, len(a)), ja.real) + 1j * np.interp(
            np.linspace(0, 1, N), np.linspace(0, 1, len(a)), ja.imag)
        a0 = ja_new / np.arange(1, N + 1)
        g, a = opt_joint(lam_from_gaps, gaps_T, g0, [(1.0, 4.0)] * (N - 1), a0, span_max=4 * N, eps_seq=(1e-3, 1e-5), maxiter=3000)
        lam = lam_from_gaps(g)
        rz = best_fixed(np.arange(N, dtype=float), rng, nrand=0)[0]
        rg = rho_exact(lam, a)
        print("free N=%d rho=%.5f int=%.5f ratio=%.4f  gaps min/med/max = %.4f %.4f %.4f  #gaps<1.05: %d  t=%.0fs" %
              (N, rg, rz, rg / rz, g.min(), np.median(g), g.max(), int(np.sum(g < 1.05)), time.time() - t0), flush=True)
        out["free_N%d" % N] = dict(N=N, rho=rg, int=rz, gaps=g.tolist(), a_re=a.real.tolist(), a_im=a.imag.tolist())
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    t0 = time.time()
    which = sys.argv[1]
    if which == "dense":
        out = exp_dense([64, 128, 256], [0.5, 2.0, 8.0], rng)
    else:
        out = exp_free([192, 256, 384, 512], rng)
    json.dump(out, open("out_%s.json" % which, "w"))
    print("total %.0fs" % (time.time() - t0))
