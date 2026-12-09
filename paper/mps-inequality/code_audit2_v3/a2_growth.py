"""Auditor 2 (v3): independent computation of the lower-piece twist leakage of Remark 7.9,
    max_gamma R(gamma) | sum_{j<J(gamma)} int_I e_gamma f_j g_j phi_j |,
for gamma_k = k-1 + kappa log k (k = 1..m), phases (-1)^k, eta = 0.03, kappa = 1/20,
without cutoffs (phi_j = 1) and with the cutoffs v_{delta_j}, delta_j = eps^2 2^-j, eps = 1/4.

Method (independent of twisted_sets/dual_twisted_check.py): inside a dyadic block the frequencies are
c_J + n_k + tau_k with n_k = k-1 integer, c_J = kappa (J+1/2) log 2 and |tau_k| <= kappa log2 / 2 (Lemma 7.1);
e(+-tau t) is expanded in a Taylor series (P terms, |2 pi tau t| <= 0.055), so both the evaluation of f_j on the
midpoint grid and the pairings int_I e_gamma F are exact FFTs at integer frequencies (midpoint rule on I).
"""
import sys
import time
import numpy as np
from math import factorial, log

P = 9


def run(m, M, kappa=0.05, eta=0.03, eps_list=(0.0, 0.25)):
    t = -0.5 + (np.arange(M) + 0.5) / M
    k = np.arange(1, m + 1)
    u = (-1.0) ** k
    J = np.floor(np.log2(k)).astype(int)
    blocks = sorted(set(J.tolist()))
    c = {j: kappa * (j + 0.5) * log(2) for j in blocks}
    tau = kappa * np.log(k) - np.array([c[j] for j in J])
    assert np.max(np.abs(tau)) <= kappa * log(2) / 2 + 1e-15
    n = k - 1
    tp = [((-2j * np.pi * t) ** p) / factorial(p) for p in range(P)]

    def trig_eval(coef, freqs):
        # sum_k coef_k e(-freqs_k t) on the midpoint grid
        b = np.zeros(M, complex)
        np.add.at(b, freqs % M, coef * np.exp(2j * np.pi * freqs * (0.5 - 0.5 / M)))
        return np.fft.fft(b)

    f = {}
    for j in blocks:
        s = J == j
        acc = np.zeros(M, complex)
        for p in range(P):
            acc += tp[p] * trig_eval(u[s] / k[s] * tau[s] ** p, n[s])
        f[j] = np.exp(-2j * np.pi * c[j] * t) * acc
    # analytic completion h_r = |f_r|^natural and g_j = exp(-eta sum_{r>j} h_r)
    h = {}
    for j in blocks:
        F = np.fft.fft(np.abs(f[j]))
        F[M // 2:] = 0
        F[1:M // 2] *= 2
        h[j] = np.fft.ifft(F)
    g = {}
    S = np.zeros(M, complex)
    for j in sorted(blocks, reverse=True):
        g[j] = np.exp(-eta * S)
        S = S + h[j]
    z = np.exp(2j * np.pi * t)
    out = {}
    for eps in eps_list:
        low = np.zeros(m, complex)
        for j in blocks:
            phi = 1.0 if eps == 0 else (1 + z) / (1 + z + eps ** 2 * 2.0 ** (-j))
            Pj = f[j] * g[j] * phi
            for Jt in blocks:
                if Jt <= j:
                    continue
                s = np.where(J == Jt)[0]
                base = np.exp(2j * np.pi * c[Jt] * t) * Pj
                val = np.zeros(s.size, complex)
                for p in range(P):
                    Q = base * ((2j * np.pi * t) ** p)
                    # int_I e(n t) Q(t) dt ~ (1/M) sum_m Q_m e(n t_m) = e(-n/2 + n/(2M)) ifft(Q)[n]
                    co = np.fft.ifft(Q)[n[s] % M] * np.exp(2j * np.pi * n[s] * (-0.5 + 0.5 / M))
                    val += (tau[s] ** p / factorial(p)) * co
                low[s] += val
        out[eps] = np.max(k * np.abs(low))
    return out


if __name__ == "__main__":
    M = 2 ** int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 20
    ms = [int(x) for x in sys.argv[2:]] or [32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384]
    print(f"grid M = 2^{int(np.log2(M))}; gamma_k = k-1 + 0.05 log k, phases (-1)^k, eta = 0.03", flush=True)
    print(f"{'m':>6} | {'eps=0 (uncut)':>13} {'eps=1/4':>9} | {'(kappa/2)log^2 m':>16} | time", flush=True)
    prev = None
    for m in ms:
        t0 = time.time()
        r = run(m, M)
        inc = "" if prev is None else f"  increment {r[0.0] - prev:+.4f}"
        prev = r[0.0]
        print(f"{m:6d} | {r[0.0]:13.5f} {r[0.25]:9.5f} | {0.025 * log(m) ** 2:16.4f} | {time.time() - t0:5.0f}s{inc}",
              flush=True)
