"""Hostile audit: direct tests of Theorem 1 (rational model) of constructor_A.md.

For p/q = F_{n-1}/F_n (separation constant c = 1/3 by Lemma 4) and several lam (below and above q):
  I_true  = || sum_{v<=lam} {pv/q} e(vt) ||_1                      (exact coefficients)
  Sp_true = || S' ||_1,  S' = sum_{k in K_q} w_k D_lam(t - x_k)      (w_0 term removed)
  Sp_pos  = same with w_k replaced by |w_k|  (all phases +1)
  Sp_rnd  = same with w_k replaced by |w_k| e^{i theta_k}, theta_k iid uniform (2 seeds)
  main    = (2/pi^3)[log^2 lam - (log^+(lam/q))^2]
The proof of Theorem 1 uses only |w_k| and (S_c), so all Sp_* must equal main + O((log lam + L) log L).
Coefficients: hat c(v) = sum_k c_k e(-p k v/q) = FFT_q(c)[p v mod q].
Usage: python3 theorem1_tests.py
"""
import numpy as np
from l1tools import l1_norm

C0 = 2 / np.pi ** 3


def fib_pair(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a, b  # F_n, F_{n+1}


def weights(q):
    k = np.arange(q)
    w = np.zeros(q, dtype=np.complex128)
    w[1:] = 1.0 / (q * (np.exp(2j * np.pi * k[1:] / q) - 1))
    w0 = (q - 1) / (2 * q)
    return w, w0


def coef_from_weights(c, p, q, lam):
    C = np.fft.fft(c)  # C[j] = sum_k c_k e(-kj/q)
    v = np.arange(lam + 1, dtype=np.int64)
    return C[(p * v) % q]


def main_term(lam, q):
    L = np.log(lam)
    lp = max(0.0, np.log(lam / q))
    return C0 * (L ** 2 - lp ** 2)


if __name__ == "__main__":
    print("# Theorem 1 tests, p/q = F_{n-1}/F_n; R=8 Riemann sums (abs. error ~ 5e-3)")
    print("# %8s %9s %10s %10s %10s %10s %10s %10s %9s %9s" % ("q", "lam", "main", "I_true", "Sp_true", "Sp_pos",
                                                              "Sp_rnd1", "Sp_rnd2", "Itr-main", "rnd-true"))
    for n in (16, 19, 22, 25, 28):
        p, q = fib_pair(n - 1)[0], fib_pair(n)[0]  # F_{n-1}, F_n
        w, w0 = weights(q)
        rng = np.random.default_rng(n)
        lams = [max(2, q // 64), max(2, q // 8), q - 1, 8 * q]
        for lam in lams:
            if lam > 9_000_000:
                continue
            cw = w.copy()
            cw0 = cw.copy()
            cw0[0] = w0
            I_true = l1_norm(coef_from_weights(cw0, p, q, lam).real, R=8)
            Sp_true = l1_norm(coef_from_weights(cw, p, q, lam), R=8)
            Sp_pos = l1_norm(coef_from_weights(np.abs(cw), p, q, lam), R=8)
            rnd = []
            for s in range(2):
                th = rng.random(q) * 2 * np.pi
                cr = np.abs(cw) * np.exp(1j * th)
                cr[0] = 0
                rnd.append(l1_norm(coef_from_weights(cr, p, q, lam), R=8))
            mt = main_term(lam, q)
            print("%10d %9d %10.4f %10.4f %10.4f %10.4f %10.4f %10.4f %9.4f %9.4f" % (
                q, lam, mt, I_true, Sp_true, Sp_pos, rnd[0], rnd[1], I_true - mt, np.mean(rnd) - Sp_true), flush=True)
