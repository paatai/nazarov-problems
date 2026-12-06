"""Evaluate the five NTV conditions on a finite dyadic tree over [0,1).

v, w: sequences of length 2^N (values on the cells of generation N), positive.
Returns, for every dyadic J of generation k <= N, the normalized left-hand sides:
  c11[k] = <v>_J <w>_J
  c12[k] = |J|^{-1} sum_{I subset J} (Delta_I w)^2 <v>_I |I| / <w>_J
  c13[k] = same with v <-> w, divided by <v>_J
  t01[k] = |J|^{-1} int_J (sum_I f_I chi_I)^2 v / <w>_J      (via Lemma 1.1)
  t02[k] = |J|^{-1} int_J (sum_I g_I chi_I)^2 w / <v>_J
Works with numpy float arrays or with lists of fractions.Fraction (exact mode).
"""
from fractions import Fraction
import numpy as np


def _levels(x, N):
    lev = [None] * (N + 1)
    lev[N] = list(x)
    for k in range(N - 1, -1, -1):
        c = lev[k + 1]
        lev[k] = [(c[2 * i] + c[2 * i + 1]) / 2 for i in range(2 ** k)]
    return lev


def evaluate_exact(v, w):
    n = len(v)
    N = n.bit_length() - 1
    assert 2 ** N == n == len(w)
    A = _levels(v, N)
    B = _levels(w, N)
    zero = Fraction(0)
    S2 = [zero] * n
    S3 = [zero] * n
    X = [zero] * n
    T1 = [zero] * n
    T2 = [zero] * n
    out = {"c11": [], "c12": [], "c13": [], "t01": [], "t02": []}
    res = [None] * (N + 1)
    res[N] = dict(c11=[A[N][i] * B[N][i] for i in range(n)], c12=[zero] * n, c13=[zero] * n,
                  t01=[zero] * n, t02=[zero] * n)
    for k in range(N - 1, -1, -1):
        size = Fraction(1, 2 ** k)
        m = 2 ** k
        nS2, nS3, nX, nT1, nT2 = [], [], [], [], []
        for i in range(m):
            a, b = A[k][i], B[k][i]
            dv = A[k + 1][2 * i] - A[k + 1][2 * i + 1]
            dw = B[k + 1][2 * i] - B[k + 1][2 * i + 1]
            adv, adw = abs(dv), abs(dw)
            s2 = dw * dw * a * size + S2[2 * i] + S2[2 * i + 1]
            s3 = dv * dv * b * size + S3[2 * i] + S3[2 * i + 1]
            x = adv * adw * size + X[2 * i] + X[2 * i + 1]
            f = adv * adw / a
            g = adv * adw / b
            t1 = f * (2 * x - f * a * size) + T1[2 * i] + T1[2 * i + 1]
            t2 = g * (2 * x - g * b * size) + T2[2 * i] + T2[2 * i + 1]
            nS2.append(s2); nS3.append(s3); nX.append(x); nT1.append(t1); nT2.append(t2)
        S2, S3, X, T1, T2 = nS2, nS3, nX, nT1, nT2
        res[k] = dict(c11=[A[k][i] * B[k][i] for i in range(m)],
                      c12=[S2[i] / (size * B[k][i]) for i in range(m)],
                      c13=[S3[i] / (size * A[k][i]) for i in range(m)],
                      t01=[T1[i] / (size * B[k][i]) for i in range(m)],
                      t02=[T2[i] / (size * A[k][i]) for i in range(m)])
    return res


def evaluate(v, w):
    """Float version; returns dict of per-level arrays and the sup of each normalized quantity."""
    v = np.asarray(v, dtype=float)
    w = np.asarray(w, dtype=float)
    n = v.size
    N = n.bit_length() - 1
    A = [None] * (N + 1)
    B = [None] * (N + 1)
    A[N], B[N] = v, w
    for k in range(N - 1, -1, -1):
        A[k] = 0.5 * (A[k + 1][0::2] + A[k + 1][1::2])
        B[k] = 0.5 * (B[k + 1][0::2] + B[k + 1][1::2])
    S2 = np.zeros(n); S3 = np.zeros(n); X = np.zeros(n); T1 = np.zeros(n); T2 = np.zeros(n)
    sup = dict(c11=float(np.max(A[N] * B[N])), c12=0.0, c13=0.0, t01=0.0, t02=0.0)
    for k in range(N - 1, -1, -1):
        size = 2.0 ** (-k)
        a, b = A[k], B[k]
        dv = A[k + 1][0::2] - A[k + 1][1::2]
        dw = B[k + 1][0::2] - B[k + 1][1::2]
        adv, adw = np.abs(dv), np.abs(dw)
        S2 = dw * dw * a * size + S2[0::2] + S2[1::2]
        S3 = dv * dv * b * size + S3[0::2] + S3[1::2]
        Xn = adv * adw * size + X[0::2] + X[1::2]
        f = adv * adw / a
        g = adv * adw / b
        T1 = f * (2 * Xn - f * a * size) + T1[0::2] + T1[1::2]
        T2 = g * (2 * Xn - g * b * size) + T2[0::2] + T2[1::2]
        X = Xn
        sup["c11"] = max(sup["c11"], float(np.max(a * b)))
        sup["c12"] = max(sup["c12"], float(np.max(S2 / (size * b))))
        sup["c13"] = max(sup["c13"], float(np.max(S3 / (size * a))))
        sup["t01"] = max(sup["t01"], float(np.max(T1 / (size * b))))
        sup["t02"] = max(sup["t02"], float(np.max(T2 / (size * a))))
    return sup


def brute_t01(v, w):
    """Direct check of (T0-1) at J=[0,1) from the definition (float), for testing Lemma 1.1."""
    v = np.asarray(v, float); w = np.asarray(w, float)
    n = v.size; N = n.bit_length() - 1
    F = np.zeros(n)
    G = np.zeros(n)
    for k in range(N):
        m = 2 ** k; L = n // m
        for i in range(m):
            sl = slice(i * L, (i + 1) * L)
            a = v[sl].mean(); b = w[sl].mean()
            h = L // 2
            dv = v[i * L:i * L + h].mean() - v[i * L + h:(i + 1) * L].mean()
            dw = w[i * L:i * L + h].mean() - w[i * L + h:(i + 1) * L].mean()
            F[sl] += abs(dv) * abs(dw) / a
            G[sl] += abs(dv) * abs(dw) / b
    t01 = np.mean(F ** 2 * v) / w.mean()
    t02 = np.mean(G ** 2 * w) / v.mean()
    return t01, t02
