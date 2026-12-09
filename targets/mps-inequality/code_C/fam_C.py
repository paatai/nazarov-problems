"""Constructor C: structured families with many non-integer gaps.

Usage: python3 fam_C.py <experiment> [args]; prints one line per configuration (rho values from composite GL, 6 panels per
unit frequency, 24 nodes per panel; best configurations re-evaluated by graded quadrature).

All sets are written in rank parametrisation lam_j = j + delta_j; 1-separation <=> delta non-decreasing.
"""
import numpy as np, sys, time, json
sys.path.insert(0, '.')
from ccore import *

OUT = {}


def int_ref(N, rng):
    r, a, _ = best_fixed(np.arange(N, dtype=float), rng, nrand=1)
    return r


def blocks_from_lengths(lengths):
    """base integers and block labels for consecutive runs of the given lengths (unit gaps inside runs)."""
    base, lab = [], []
    s = 0
    for i, L in enumerate(lengths):
        base += list(range(s, s + L))
        lab += [i] * L
        s += L
    return np.array(base, float), np.array(lab, int)


def jumps_param(base, lab):
    """lam = base + cumsum(beta)[lab], beta_i >= 0 = jump at the i-th junction (gap there = 1 + beta_i)."""
    K = lab.max() + 1

    def lam_of(beta):
        d = np.concatenate([[0.0], np.cumsum(beta)])
        return base + d[lab]

    def dT(beta, dl):
        s = np.bincount(lab, weights=dl, minlength=K)
        # d_i = sum_{i'<i} beta_{i'}: dR/dbeta_{i'} = sum_{i > i'} s_i
        return np.cumsum(s[::-1])[::-1][1:]

    return lam_of, dT, K - 1


def run_jump_family(name, lengths, beta_starts, bmax, rng, nrand=1, maxiter=1500, joint=True):
    base, lab = blocks_from_lengths(lengths)
    N = len(base)
    lam_of, dT, P = jumps_param(base, lab)
    best = (np.inf, None, None, None)
    for bname, b0 in beta_starts:
        lam0 = lam_of(b0)
        r0, a0, sn = best_fixed(lam0, rng, nrand=nrand)
        rec = "fixed"
        r, beta, a = r0, b0, a0
        if joint and P > 0:
            beta2, a2 = opt_joint(lam_of, dT, b0, [(0.0, bmax)] * P, a0, span_max=N + bmax * P + 2,
                                  eps_seq=(1e-3, 1e-5), maxiter=maxiter)
            lam2 = lam_of(beta2)
            r2 = rho_exact(lam2, a2, graded=False)
            if r2 < r:
                r, beta, a, rec = r2, beta2, a2, "joint"
        print("  %-10s start=%-8s fixed=%.5f best=%.5f (%s)" % (name, bname, r0, r, rec), flush=True)
        if r < best[0]:
            best = (r, beta, a, bname)
    return best, lam_of


def exp_dyadic(ms, rng):
    print("# dyadic blocks {2^i..2^(i+1)-1}, i=0..m-1 (N=2^m-1), junction jumps beta_i in [0,2] optimised jointly with a")
    for m in ms:
        lengths = [2 ** i for i in range(m)]
        N = sum(lengths)
        t0 = time.time()
        rz = int_ref(N, rng)
        P = m - 1
        starts_b = [("half", np.full(P, 0.5)), ("quarter", np.full(P, 0.25)),
                    ("rand", rng.uniform(0, 1, P)), ("alt", np.array([0.5 if i % 2 == 0 else 1.5 for i in range(P)]))]
        best, lam_of = run_jump_family("dyadic", lengths, starts_b, 2.0, rng)
        lam = lam_of(best[1])
        rg = rho_exact(lam, best[2])
        fr = (best[1] % 1.0)
        print("m=%d N=%d runs<=%d  int=%.5f  best=%.5f (graded %.5f) ratio=%.4f  jumps=%s  t=%.0fs" %
              (m, N, m, rz, best[0], rg, rg / rz, np.round(best[1], 3).tolist(), time.time() - t0), flush=True)
        OUT["dyadic_m%d" % m] = dict(N=N, int=rz, best=rg, jumps=best[1].tolist(), lam=lam.tolist(),
                                     a_re=best[2].real.tolist(), a_im=best[2].imag.tolist())


def exp_equal(L, ks, rng):
    print("# k runs of length %d, junction jumps beta_i in [0,2] optimised jointly with a" % L)
    for k in ks:
        lengths = [L] * k
        N = L * k
        t0 = time.time()
        rz = int_ref(N, rng)
        P = k - 1
        starts_b = [("half", np.full(P, 0.5)), ("rand", rng.uniform(0, 1, P)), ("small", np.full(P, 0.1))]
        best, lam_of = run_jump_family("equal", lengths, starts_b, 2.0, rng)
        lam = lam_of(best[1])
        rg = rho_exact(lam, best[2])
        print("L=%d k=%d N=%d  int=%.5f  best=%.5f (graded %.5f) ratio=%.4f  mean jump=%.3f  t=%.0fs" %
              (L, k, N, rz, best[0], rg, rg / rz, float(np.mean(best[1])), time.time() - t0), flush=True)
        OUT["equal_L%d_k%d" % (L, k)] = dict(N=N, int=rz, best=rg, jumps=best[1].tolist())


def exp_boundedgap(G, Ns, rng, nst=4):
    print("# all gaps in [1, %.3f], joint optimisation over gaps and a" % G)
    for N in Ns:
        t0 = time.time()
        rz = int_ref(N, rng)
        res = []
        st = [("dil", np.full(N - 1, G - 1e-3)), ("int", np.full(N - 1, 1.0) + 0.02 * rng.random(N - 1)),
              ("mid", np.full(N - 1, 0.5 * (1 + G))), ("rand", rng.uniform(1, G, N - 1))][:nst]
        best = (np.inf, None, None, None)
        for nm, g0 in st:
            lam0 = lam_from_gaps(g0)
            r0, a0, _ = best_fixed(lam0, rng, nrand=0)
            g, a = opt_joint(lam_from_gaps, gaps_T, g0, [(1.0, G)] * (N - 1), a0, span_max=G * N + 2,
                             eps_seq=(1e-3, 1e-5), maxiter=2000)
            lam = lam_from_gaps(g)
            r = rho_exact(lam, a, graded=False)
            frac_unit = float(np.mean(g < 1.0 + 1e-3))
            frac_top = float(np.mean(g > G - 1e-3))
            print("  G=%.2f N=%d start=%-5s fixed=%.5f joint=%.5f  unit-gaps=%.2f top-gaps=%.2f" % (G, N, nm, r0, r, frac_unit, frac_top), flush=True)
            if r < best[0]:
                best = (r, g, a, nm)
        lam = lam_from_gaps(best[1])
        rg = rho_exact(lam, best[2])
        # pure dilation by G, coefficients optimised
        rd, ad, _ = best_fixed(G * np.arange(N, dtype=float), rng, nrand=0)
        print("G=%.2f N=%d int=%.5f  dil(G)=%.5f  best=%.5f ratio_int=%.4f ratio_dil=%.4f  start=%s gaps[min,med,max]=%.3f,%.3f,%.3f t=%.0fs" %
              (G, N, rz, rd, rg, rg / rz, rg / rd, best[3], best[1].min(), np.median(best[1]), best[1].max(), time.time() - t0), flush=True)
        OUT["bgap_G%.2f_N%d" % (G, N)] = dict(N=N, int=rz, dil=rd, best=rg, gaps=best[1].tolist(),
                                              a_re=best[2].real.tolist(), a_im=best[2].imag.tolist())


def exp_kadec(Ns, Vs, rng):
    print("# bounded total twist: lam_j = j + delta_j, delta non-decreasing in [0,V]; fixed profiles, a optimised")
    for N in Ns:
        rz = int_ref(N, rng)
        j = np.arange(1, N + 1, dtype=float)
        for V in Vs:
            m = int(np.log2(N))
            prof = {
                "log": V * np.log(j) / np.log(N),
                "sqrt": V * np.sqrt(j / N),
                "lin": V * j / N,
                "dyadstep": V * np.floor(np.log2(j)) / m,
                "cantor": V * cantor((j - 1) / (N - 1)),
                "randstep": V * np.sort(rng.random(N)),
            }
            line = []
            for nm, d in prof.items():
                lam = j + d
                r, a, _ = best_fixed(lam, rng, nrand=1)
                line.append("%s=%.4f" % (nm, r / rz))
                OUT["kadec_N%d_V%.2f_%s" % (N, V, nm)] = dict(N=N, int=rz, best=r)
            print("N=%d V=%.2f int=%.5f ratios: %s" % (N, V, rz, " ".join(line)), flush=True)


def cantor(x, depth=30):
    """Cantor function: ternary digit 2 -> binary 1; the first ternary digit 1 -> binary 1, then stop."""
    x = np.clip(np.asarray(x, float), 0, 1).copy()
    out = np.zeros_like(x)
    act = np.ones(x.shape, bool)
    s = 0.5
    for _ in range(depth):
        d = np.clip(np.floor(3 * x), 0, 2)
        out += np.where(act & (d >= 1), s, 0.0)
        act &= (d != 1)
        x = 3 * x - d
        s *= 0.5
    return out


def exp_sturm(Ns, eps_list, rng):
    print("# Sturmian gaps 1 + eps*(floor((j+1)a)-floor(ja)), a = golden conjugate; and periodic (1,1+eps)")
    al = (np.sqrt(5) - 1) / 2
    for N in Ns:
        rz = int_ref(N, rng)
        for e in eps_list:
            jj = np.arange(N - 1)
            g_st = 1 + e * (np.floor((jj + 2) * al) - np.floor((jj + 1) * al))
            g_per = 1 + e * (jj % 2)
            out = []
            for nm, g in (("sturm", g_st), ("period2", g_per)):
                lam = lam_from_gaps(g)
                r, a, _ = best_fixed(lam, rng, nrand=1)
                # dilation with same average gap
                gbar = float(np.mean(g))
                rd, _, _ = best_fixed(gbar * np.arange(N, dtype=float), rng, nrand=0)
                out.append("%s=%.4f (dil %.4f)" % (nm, r / rz, rd / rz))
                OUT["sturm_N%d_e%.2f_%s" % (N, e, nm)] = dict(N=N, int=rz, best=r, dil=rd)
            print("N=%d eps=%.2f int=%.5f ratios: %s" % (N, e, rz, "  ".join(out)), flush=True)


def exp_interleave(theta, L, ks, rng):
    """runs of length L alternating between Z and Z+theta (theta in (0,1)); junction gaps 1+theta and 2-theta."""
    print("# interleaved cosets Z and Z+%.3f, runs of length %d" % (theta, L))
    for k in ks:
        lengths = [L] * k
        base, lab = blocks_from_lengths(lengths)
        beta = np.array([theta if i % 2 == 0 else 1 - theta for i in range(k - 1)])
        d = np.concatenate([[0.0], np.cumsum(beta)])
        lam = base + d[lab]
        N = len(lam)
        rz = int_ref(N, rng)
        r, a, _ = best_fixed(lam, rng, nrand=2)
        print("theta=%.3f L=%d k=%d N=%d int=%.5f rho=%.5f ratio=%.4f" % (theta, L, k, N, rz, r, r / rz), flush=True)
        OUT["inter_th%.3f_L%d_k%d" % (theta, L, k)] = dict(N=N, int=rz, best=r)


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    ex = sys.argv[1]
    t0 = time.time()
    if ex == "dyadic":
        exp_dyadic([3, 4, 5, 6, 7, 8, 9], rng)
    elif ex == "equal8":
        exp_equal(8, [2, 4, 8, 16, 32, 64], rng)
    elif ex == "equal32":
        exp_equal(32, [2, 4, 8, 16], rng)
    elif ex.startswith("bgap"):
        G = float(ex[4:])
        exp_boundedgap(G, [32, 64, 128, 256], rng)
    elif ex == "kadec":
        exp_kadec([64, 256, 1024], [0.25, 0.5, 1.0, 2.0], rng)
    elif ex == "sturm":
        exp_sturm([64, 256], [0.1, 0.3, 0.6, 0.9], rng)
    elif ex == "inter":
        for th in (0.5, 0.1):
            for L in (4, 16):
                exp_interleave(th, L, [2, 4, 8, 16, 32] if L == 16 else [4, 16, 64, 128], rng)
    json.dump(OUT, open("out_%s.json" % ex, "w"))
    print("total %.0fs" % (time.time() - t0))
