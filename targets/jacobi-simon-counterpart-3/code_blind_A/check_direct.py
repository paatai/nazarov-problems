"""Independent test of Theorem 1 with mpmath-free brute force (no local formula, no period argument).

K periods of the constant-amplitude sequence v (then alpha = 0): w_N = 1/|phi_N|^2 (Bernstein-Szego).
I_N = int W log|phi_N|^2 dt/2pi by a very fine trapezoidal rule on the whole circle; W = 64 (1-cos(t-pi/4))^3 (1-cos(t+pi/4))^3 (1-cos t)(1+cos t).
Growth per period should be (8/pi) H(v) : ~ (8/pi) 128 pi t^6 = 1024 t^6 for v = 2t cos(pi n/4), and O(t^8) for v'.
Second test: complex coefficients alpha_n = t(1 + (-i)^n), critical angles 0 and pi/2 (m = 3, 3), arXiv:2607.26419.
"""
import numpy as np
def rate(v, W, K1, K2, M):
    t = 2 * np.pi * (np.arange(M) + .5) / M; z = np.exp(1j * t); w = W(t)
    ph = np.ones(M, complex); ps = np.ones(M, complex); lg = np.zeros(M); out = {}
    for k in range(1, K2 + 1):
        for x in v:
            r = 1 / np.sqrt(1 - abs(x) ** 2)
            ph, ps = r * (z * ph - np.conj(x) * ps), r * (ps - x * z * ph)
        s = np.abs(ph); lg += np.log(s); ph /= s; ps /= s
        if k in (K1, K2):
            out[k] = np.mean(w * 2 * lg)
    return (out[K2] - out[K1]) / (K2 - K1)
W = lambda t: 64 * (1 - np.cos(t - np.pi / 4)) ** 3 * (1 - np.cos(t + np.pi / 4)) ** 3 * (1 - np.cos(t)) * (1 + np.cos(t))
f = lambda t: (2 * np.cos(t) - np.sqrt(2)) ** 6 * np.sin(t) ** 2
x = np.linspace(0, 6, 50); print('weights agree:', np.abs(W(x) - f(x)).max())
n = np.arange(8)
for t in (.2, .15, .1):
    v = 2 * t * np.cos(np.pi * n / 4); vp = v - t ** 3 * np.cos(3 * np.pi * n / 4)
    a = rate(v, W, 1500, 3000, 2 ** 17); b = rate(vp, W, 1500, 3000, 2 ** 17)
    print('t=%.2f  growth per period / (1024 t^6): v %.4f   v\' %.4f' % (t, a / (1024 * t ** 6), b / (1024 * t ** 6)), flush=True)
W2 = lambda t: (1 - np.cos(t)) ** 3 * (1 - np.sin(t)) ** 3
n = np.arange(4)
for t in (.2, .15, .1, .07):
    a = rate(t * (1 + (-1j) ** n), W2, 1500, 3000, 2 ** 17)
    print('complex example of arXiv:2607.26419: t=%.2f growth per period / t^6 = %.4f' % (t, a / t ** 6), flush=True)
