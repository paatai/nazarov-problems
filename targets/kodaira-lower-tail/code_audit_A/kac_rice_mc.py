"""Audit of claim 15 (constructor §17.1): independent re-implementation, exact means, Monte Carlo, negative controls.

Model: X = CP^1, L = O(1), h = exp(-phi), phi(z) = log(1+t) + b t/(1+t), t = |z|^2, |b| < 1; dv = omega, density in t
proportional to q(t) = ((1+b) + (1-b)t)/(1+t)^3 (computed by hand: q = (t Psi'(t))').  s_d(x) = sum_k xi_k c_k x^k with
c_k^2 = 1/m_k, m_k = int_0^oo t^k e^{-d Psi(t)} q(t) dt.

(1) Exact mean (no sampling).  On x = e^s > 0 the process sum_k xi_k c_k e^{ks} has Kac-Rice density
    rho(s) = (1/pi) sd_{p_s}(k),  p_s(k) proportional to c_k^2 e^{2ks},
since d_s d_s' log K(s,s')|_{s=s'} = Var_{p_s}(k); the half-line x < 0 has the same law.  So E N_d = (2/pi) int sd_{p_s}(k) ds.
For b = 0 this gives sqrt(d) exactly (p_s binomial).
(2) Prediction of Corollary 14.1: E N_d ~ pi^{-1} length_g(RP^1) sqrt(d), length_g = int_R sqrt(q(x^2)) dx (g = pi g_omega).
(3) Monte Carlo with a different zero counter: sign changes of the normalised process on the s-line, separately for
x > 0 and x < 0, on a grid equidistributed for the exact density rho (about 150 points per expected zero) plus a
uniform background grid, with the limiting signs at s = -oo (sign xi_0) and s = +oo (sign of the top term) appended.
Parity N = d mod 2 is asserted.
Negative controls: (a) the Fubini-Study constant sqrt(d) for b = +-0.9; (b) a coarse counting grid (1 point per expected
zero), which must undercount visibly.
Run: nice -n 10 python3 kac_rice_mc.py   (BLAS threads limited to 2)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
import sys
import mpmath as mp
import numpy as np
from scipy.special import gammaln, logsumexp


def log_moments(d, b, h=0.002):
    u = np.arange(-60.0, 60.0 + h / 2, h)
    lt = np.logaddexp(0.0, u)
    Psi = lt + b * np.exp(u - lt)
    logq = np.log((1 + b) + (1 - b) * np.exp(u)) - 3 * lt
    base = u - d * Psi + logq
    out = np.empty(d + 1)
    for k0 in range(0, d + 1, 256):
        k = np.arange(k0, min(d + 1, k0 + 256))
        out[k] = logsumexp(base[None, :] + k[:, None] * u[None, :], axis=1) + np.log(h)
    return out


def length_g(b):
    mp.mp.dps = 30
    bb = mp.mpf(b)
    return float(mp.quad(lambda x: mp.sqrt(((1 + bb) + (1 - bb) * x * x) / (1 + x * x) ** 3), [-mp.inf, -1, 0, 1, mp.inf]))


def sd_profile(lc2, s):
    k = np.arange(len(lc2))
    out = np.empty(len(s))
    for i0 in range(0, len(s), 2000):
        ss = s[i0:i0 + 2000]
        L = lc2[None, :] + 2 * ss[:, None] * k[None, :]
        L -= logsumexp(L, axis=1, keepdims=True)
        p = np.exp(L)
        m1 = p @ k
        out[i0:i0 + 2000] = np.sqrt((p * (k[None, :] - m1[:, None]) ** 2).sum(axis=1))
    return out


def exact_mean(lc2, S=40.0, h=0.004):
    s = np.arange(-S, S + h / 2, h)
    sd = sd_profile(lc2, s)
    return 2.0 / np.pi * np.trapezoid(sd, s), s, sd


def counting_grid(s, sd, per_zero):
    rho = sd / np.pi
    Lam = np.concatenate([[0.0], np.cumsum(0.5 * (rho[1:] + rho[:-1]) * np.diff(s))])
    J = int(np.ceil(per_zero * Lam[-1]))
    targets = (np.arange(J) + 0.5) / per_zero
    g1 = np.interp(targets, Lam, s)
    g2 = np.arange(-25.0, 25.0 + 1e-9, 0.1) if per_zero > 2 else np.array([])
    return np.unique(np.concatenate([g1, g2]))


def mc_counts(lc2, grid, nsamp, rng, batch=1000, chunk=1250):
    d = len(lc2) - 1
    k = np.arange(d + 1)
    alt = np.where(k % 2 == 0, 1.0, -1.0)
    counts = []
    done = 0
    while done < nsamp:
        m = min(batch, nsamp - done)
        xi = rng.standard_normal((d + 1, m))
        xa = alt[:, None] * xi
        prev_p = np.sign(xi[0])          # s = -oo on both half-lines
        prev_m = np.sign(xi[0])
        cnt = np.zeros(m, dtype=np.int64)
        for j0 in range(0, len(grid), chunk):
            ss = grid[j0:j0 + chunk]
            L = 0.5 * lc2[None, :] + ss[:, None] * k[None, :]
            L -= 0.5 * logsumexp(2 * L, axis=1, keepdims=True)
            B = np.exp(L)
            Sp = np.sign(B @ xi)
            Sm = np.sign(B @ xa)
            cnt += (Sp[0] != prev_p).astype(np.int64) + (Sm[0] != prev_m)
            cnt += (Sp[1:] != Sp[:-1]).sum(axis=0) + (Sm[1:] != Sm[:-1]).sum(axis=0)
            prev_p, prev_m = Sp[-1], Sm[-1]
        cnt += (np.sign(xi[d]) != prev_p).astype(np.int64) + (np.sign(xa[d]) != prev_m)
        assert np.all(cnt % 2 == d % 2), "parity violated"
        counts.append(cnt)
        done += m
    return np.concatenate(counts)


def main():
    rng = np.random.default_rng(31415)
    jobs = [(0.9, d, 4000) for d in (64, 256, 1024, 4096)] + [(-0.9, d, 4000) for d in (64, 256, 1024, 4096)]
    jobs += [(b, d, 2000) for b in (0.0, 0.5, -0.6) for d in (64, 256, 1024)]
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        jobs = [(0.9, 64, 500), (0.0, 64, 500)]
    lines = ["b d length_g pred exact_EN exact/pred exact/sqrt(d) MC_EN (MC-exact)/SE MC_sd P{N<0.8*exactEN} P{N<0.8*MCmean} nsamp"]
    for d in (64, 4096):
        k = np.arange(d + 1)
        beta = gammaln(k + 1) + gammaln(d - k + 1) - gammaln(d + 2)
        err = np.max(np.abs(log_moments(d, 0.0) - beta))
        assert err < 1e-9, "b = 0 moments differ from the Beta integrals"
        lines.append("check: b=0, d=%d, max |log m_k - log B(k+1,d-k+1)| = %.1e" % (d, err))
    for b, d, ns in jobs:
        lm = log_moments(d, b)
        lm2 = log_moments(d, b, h=0.001)
        assert np.max(np.abs(lm - lm2)) < 1e-9, "moment quadrature not converged"
        lc2 = -lm
        lg = length_g(b)
        pred = lg / np.pi * np.sqrt(d)
        EN, s, sd = exact_mean(lc2)
        EN2, _, _ = exact_mean(lc2, S=50.0, h=0.002)
        assert abs(EN - EN2) < 1e-8 * EN, "exact mean not converged"
        grid = counting_grid(s, sd, 150)
        N = mc_counts(lc2, grid, ns, rng)
        se = N.std(ddof=1) / np.sqrt(ns)
        row = "%5.2f %4d %.6f %8.4f %9.5f %.5f %.5f %8.4f %+6.2f %6.3f %.4f %.4f %d" % (
            b, d, lg, pred, EN, EN / pred, EN / np.sqrt(d), N.mean(), (N.mean() - EN) / se, N.std(ddof=1),
            (N < 0.8 * EN).mean(), (N < 0.8 * N.mean()).mean(), ns)
        lines.append(row)
        print(row, flush=True)
    b, d, ns = 0.9, 1024, 2000
    lc2 = -log_moments(d, b)
    EN, s, sd = exact_mean(lc2)
    N = mc_counts(lc2, counting_grid(s, sd, 1), ns, rng)
    se = N.std(ddof=1) / np.sqrt(ns)
    lines.append("control (b) coarse grid, 1 point per expected zero: b=%.2f d=%d exact %.4f MC %.4f (MC-exact)/SE %+.1f"
                 % (b, d, EN, N.mean(), (N.mean() - EN) / se))
    print(lines[-1], flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        return
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kac_rice_mc_out.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
