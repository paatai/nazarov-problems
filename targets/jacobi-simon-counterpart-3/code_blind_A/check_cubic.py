"""Check of the gap expansion (Lemma 6 of the report).

v in R^P small, v_n = sum_j a_j w_j^n, w_j = exp(-2 pi i j/P).  M(theta) = z^{-P/2} T_P(z) = [[A, B], [conj B, conj A]].
theta*_h: zero of Im A near theta_h = 2 pi h/P;  b_h = B(theta*_h) / (e^{i P theta*_h/2} prod rho^{-1}).
Claim: for h not in the critical set K and a supported in K + {noncritical part}:
   b_h = - e^{-i theta_h} P ( a_{-h} - T_{-h}(a) ) + O(|a_nc| |a|^2 + |a|^5),
   T_h(a) = sum_{j1+j2+j3 = h mod P, j_i in K} c(w_j1, w_j2, w_j3) a_j1 a_j2 a_j3,  c(x,y,u) = x y / ((1 - y u)(1 - x y)).
Printed: |b_h - formula| / t^5 for amplitudes t -> 0 (must stay bounded), worst case over h.
"""
import itertools
import numpy as np
rng = np.random.default_rng(3)


def mono(v, th):
    ze = np.exp(1j * th / 2)
    M = np.eye(2, dtype=complex)
    for x in v:
        M = np.array([[ze, -x / ze], [-x * ze, 1 / ze]]) / np.sqrt(1 - x * x) @ M
    return M


def gap(v, h):
    P = len(v); th = 2 * np.pi * h / P
    for _ in range(60):                                      # secant/Newton for Im A = 0
        e = 1e-6
        f = mono(v, th)[0, 0].imag; df = (mono(v, th + e)[0, 0].imag - mono(v, th - e)[0, 0].imag) / (2 * e)
        th -= f / df
        if abs(f) < 1e-17:
            break
    B = mono(v, th)[0, 1]
    R = np.prod(1 / np.sqrt(1 - v * v))
    return th - 2 * np.pi * h / P, B / (np.exp(1j * P * th / 2) * R)


c = lambda x, y, u: x * y / ((1 - y * u) * (1 - x * y))
for P in (6, 8, 10, 12, 14):
    N = P // 2
    for trial in range(3):
        K = {0, N}
        for j in range(1, N):
            if rng.random() < 0.5:
                K |= {j, P - j}
        nc = [h for h in range(P) if h not in K]
        if not nc or len(K) == 2:
            continue
        w = np.exp(-2j * np.pi * np.arange(P) / P)
        a0 = np.zeros(P, complex)
        for j in K:
            if j in (0, N):
                a0[j] = rng.normal()
            elif j < N:
                a0[j] = rng.normal() + 1j * rng.normal(); a0[P - j] = np.conj(a0[j])
        a0 /= np.abs(a0).max()
        row = []
        for t in (0.04, 0.02, 0.01):
            a = t * a0.copy()
            T = np.zeros(P, complex)
            for j1, j2, j3 in itertools.product(K, repeat=3):
                h = (j1 + j2 + j3) % P
                if h in nc:
                    T[h] += c(w[j1], w[j2], w[j3]) * a[j1] * a[j2] * a[j3]
            # add a noncritical part of size t^3 (real sequence)
            for h in nc:
                if h < N:
                    a[h] = t ** 3 * (0.3 + 0.2j * h); a[P - h] = np.conj(a[h])
            v = np.real(np.array([np.sum(a * w ** n) for n in range(P)]))
            err = max(abs(gap(v, h)[1] + np.exp(-2j * np.pi * h / P) * P * (a[-h % P] - T[-h % P])) for h in nc)
            row.append(err / t ** 5)
        print('P', P, 'critical', sorted(K), 'max |T|/t^3 = %.3f' % (np.abs(T).max() / t ** 3), ' error/t^5:', ' '.join('%.3f' % x for x in row))
