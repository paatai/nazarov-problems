"""[numerical] Global search for (BP5) bodies of revolution in R^6 within the convex class (bp6conv: log curvature radius as a
Chebyshev series in cos 2 alpha), normalised R = Z = 1.

mode 'cont N'   : continuation in mu_1 = int_0^1 g (penalty W2 (mu_1 - m)), m from 1 up to 1.6 and down to 0.7.
mode 'rand N K' : K random starts, Levenberg-Marquardt on the deflated residual r(c) * (1/|c|^2 + 1)  (the ball is c = 0),
                  then polishing of the undeflated residual from the deflated minimiser.
Output: one line per step / start; JSON with the minimisers.
"""
import sys
import json
import time
import numpy as np
from scipy.optimize import least_squares
from bp6conv import BPC, gl01

mode = sys.argv[1]
N = int(sys.argv[2])
bp = BPC(N=N, n=6)
fine = 0.5 * np.arccos(np.cos(np.linspace(0, np.pi, 801))[1:])
zz, ww = gl01(200)
W2 = 1e2


def mu1(c):
    hc = bp.hcoef(c)
    return np.sum(ww * bp.g_at(hc, c, zz))


def diag(c):
    rf, R, Z = bp.residual_core(c, fine)
    m1, m2 = bp.moments(c)
    vr = np.exp(np.polynomial.chebyshev.chebval(np.cos(2 * fine), c))
    psis = np.array([0.05, 0.3, 0.6, 0.9, 1.2, 1.5])
    rho = bp.rho_of_psi(c, psis)
    return dict(eps=float(np.max(np.abs(rf))), eps_l2=float(np.sqrt(np.mean(rf ** 2))), R=float(R), Z=float(Z),
                mu1=m1, mu2=m2, r_e=float(2 * (m1 / m2 - 1)), min_varrho=float(vr.min()), max_varrho=float(vr.max()),
                argmax=float(fine[np.argmax(np.abs(rf))]), rho=rho.tolist(), cnorm=float(np.linalg.norm(c)))


def line(d, pre=""):
    return (pre + f"eps={d['eps']:.3e} l2={d['eps_l2']:.2e} mu1={d['mu1']:.5f} mu2={d['mu2']:.5f} r_e={d['r_e']:.4f} "
            f"R={d['R']:.4f} Z={d['Z']:.4f} varrho[min,max]=[{d['min_varrho']:.3g},{d['max_varrho']:.3g}] "
            f"argmax_a={d['argmax']:.3f} |c|={d['cnorm']:.3f} rho(.05,.3,.6,.9,1.2,1.5)=" +
            ",".join(f"{x:.4f}" for x in d['rho']))


if mode == "cont":
    def fun(c, m):
        return np.concatenate([bp.residual(c), [W2 * (mu1(c) - m)]])
    res = {}
    for direction, ms in (("up", np.arange(1.0, 1.6001, 0.025)), ("down", np.arange(1.0, 0.6999, -0.025))):
        c = np.zeros(N + 1)
        res[direction] = []
        for m in ms:
            sol = least_squares(fun, c, jac=lambda x, m: bp.jac(x, lambda y: fun(y, m)), args=(m,), method="lm",
                                xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=300)
            c = sol.x
            d = diag(c); d["m"] = float(m); d["c"] = c.tolist()
            res[direction].append(d)
            print(line(d, f"m={m:.3f} "), flush=True)
    json.dump(res, open(f"search_conv_cont_N{N}.json", "w"))

elif mode == "rand":
    K = int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    rng = np.random.default_rng(seed)
    out = []

    def fdefl(c):
        return bp.residual(c) * (1.0 / (c @ c) + 1.0)

    for trial in range(K):
        amp = [0.3, 0.6, 1.0, 1.5][trial % 4]
        c0 = np.zeros(N + 1)
        c0[1:] = amp * rng.normal(size=N) / np.arange(1, N + 1) ** 1.2
        t0 = time.time()
        try:
            s1 = least_squares(fdefl, c0, jac=lambda x: bp.jac(x, fdefl), method="lm", xtol=1e-12, ftol=1e-12,
                               max_nfev=200)
            s2 = least_squares(bp.residual, s1.x, jac=bp.jac, method="lm", xtol=1e-14, ftol=1e-14, max_nfev=200)
        except Exception as e:  # noqa
            print(f"trial {trial}: failed {e}", flush=True)
            continue
        d0 = diag(c0)
        d1 = diag(s1.x)
        d2 = diag(s2.x)
        rec = dict(trial=trial, amp=amp, start=d0, deflated=d1, polished=d2, c_defl=s1.x.tolist(), c_pol=s2.x.tolist())
        out.append(rec)
        print(f"trial {trial:3d} amp={amp:.1f} t={time.time()-t0:.0f}s start eps={d0['eps']:.2e} | " + line(d1, "DEFL ")
              + " | " + line(d2, "POL "), flush=True)
        json.dump(out, open(f"search_conv_rand_N{N}_s{seed}.json", "w"))
