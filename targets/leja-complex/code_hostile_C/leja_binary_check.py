"""Hostile audit C: Lemma 2.1, Lemma 2.2 and Remark 2.3(a) of blind_reconstruction_B.md.

(1) Lemma 2.1: log|omega_k(v_k)| = s(k) log 2, and max_T |omega_k| (dense grid + golden-section refinement) equals 2^{s(k)}.
(2) (V1), (V2): v_0..v_{2^p-1} are the 2^p-th roots of unity; v_{2^p+r} = e^{i pi/2^p} v_r.
(3) Lemma 2.2: log I_1(beta^(q)) = s(q-1) log 2 (dynamic program; brute force for small q; multiprecision for a few q),
    the optimum n = (0, q), and the telescoping inequality Pi(a,b) >= |omega_b(v_b)| / |omega_a(v_a)| for all a < b.
"""
import math
import numpy as np
import mpmath as mp
from itau_core import (log_itau, log_itau_brute, log_itau_mp, log_R, s2, v_binary, v_binary_mp, binary_block)

LOG2 = math.log(2.0)


def log_abs_omega(v, k, z):
    """log |omega_k(z)| = sum_{j<k} log|z - v_j| for an array z."""
    z = np.atleast_1d(z)
    out = np.zeros(z.shape)
    for j in range(k):
        out += np.log(np.abs(z - v[j]))
    return out


def max_on_circle(v, k, ngrid=1 << 15):
    th = 2 * np.pi * (np.arange(ngrid) + 0.5) / ngrid
    f = log_abs_omega(v, k, np.exp(1j * th))
    best = -np.inf
    h = 2 * np.pi / ngrid
    for idx in np.argsort(f)[-12:]:
        a, b = th[idx] - h, th[idx] + h
        g = (math.sqrt(5) - 1) / 2
        c, d = b - g * (b - a), a + g * (b - a)
        fc, fd = log_abs_omega(v, k, np.exp(1j * c))[0], log_abs_omega(v, k, np.exp(1j * d))[0]
        for _ in range(60):
            if fc < fd:
                a, c, fc = c, d, fd
                d = a + g * (b - a)
                fd = log_abs_omega(v, k, np.exp(1j * d))[0]
            else:
                b, d, fd = d, c, fc
                c = b - g * (b - a)
                fc = log_abs_omega(v, k, np.exp(1j * c))[0]
        best = max(best, fc, fd, float(f[idx]))
    return best


if __name__ == "__main__":
    K = 2048
    v = v_binary(K + 1)
    print("(1) Lemma 2.1")
    worst = 0.0
    for k in range(1, K + 1):
        val = float(np.sum(np.log(np.abs(v[k] - v[:k]))))
        worst = max(worst, abs(val - s2(k) * LOG2))
    print("   max_k<=%d | log|omega_k(v_k)| - s(k) log 2 | = %.2e" % (K, worst))
    worst_ex, worst_gap = -np.inf, 0.0
    for k in list(range(1, 130)) + [255, 256, 257, 383, 511, 512, 700, 1023]:
        mk = max_on_circle(v, k)
        worst_ex = max(worst_ex, mk - s2(k) * LOG2)
        worst_gap = max(worst_gap, abs(mk - s2(k) * LOG2))
    print("   k in 1..129 and 8 larger k: max (log max_T|omega_k| - s(k) log 2) = %.2e ; max |.| = %.2e"
          % (worst_ex, worst_gap))

    print("(2) (V1), (V2)")
    ok1 = all(np.allclose(np.sort(np.angle(v[: 2 ** p]) % (2 * np.pi)),
                          2 * np.pi * np.arange(2 ** p) / 2 ** p, atol=1e-12) for p in range(0, 11))
    ok2 = all(np.allclose(v[2 ** p: 2 ** (p + 1)], np.exp(1j * np.pi / 2 ** p) * v[: 2 ** p], atol=1e-12)
              for p in range(0, 10))
    print("   V1 for p <= 10:", ok1, "  V2 for p <= 9:", ok2)

    print("(3) Lemma 2.2")
    worst, worst_seq = 0.0, 0
    for q in list(range(1, 400)) + [511, 512, 513, 767, 1023, 1024, 1025, 1500, 2047, 2048]:
        y = binary_block(q)
        val, seq = log_itau(y, 1.0, return_seq=True)
        worst = max(worst, abs(val - s2(q - 1) * LOG2))
        worst_seq = max(worst_seq, abs(log_R(y, (0, q)) - s2(q - 1) * LOG2))
    print("   q <= 399 and 10 larger q: max |log I_1(beta^(q)) - s(q-1) log 2| = %.2e ;"
          " n=(0,q) attains it to %.2e" % (worst, worst_seq))
    wb = max(abs(log_itau_brute(binary_block(q)) - s2(q - 1) * LOG2) for q in range(1, 15))
    print("   brute force over all switching sequences, q <= 14: max diff = %.2e" % wb)
    for q in (4, 7, 8, 12, 16):
        vm = v_binary_mp(q, 40)
        ym = [mp.mpc(0)] + vm
        lm = log_itau_mp(ym, 1, 40)
        with mp.workdps(40):
            ref = s2(q - 1) * mp.log(2)
            print("   40-digit DP q=%2d: log I_1 = %s ; s(q-1) log 2 = %s ; diff = %s"
                  % (q, mp.nstr(lm, 30), mp.nstr(ref, 30), mp.nstr(lm - ref, 3)))
    tel = np.inf
    for b in range(1, 129):
        lb = float(np.sum(np.log(np.abs(v[b] - v[:b]))))
        for a in range(0, b):
            pi_ab = float(np.sum(np.log(np.abs(v[b] - v[a:b]))))
            la = float(np.sum(np.log(np.abs(v[a] - v[:a])))) if a > 0 else 0.0
            tel = min(tel, pi_ab - (lb - la))
    print("   telescoping: min over 0 <= a < b <= 128 of log Pi(a,b) - log(|omega_b(v_b)|/|omega_a(v_a)|) = %.2e" % tel)
