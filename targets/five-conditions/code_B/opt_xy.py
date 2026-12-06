"""Local optimization of ratios of the five NTV potentials over dyadic trees of depth N,
parametrized by the relative jumps (x_I, y_I) = (tanh th_x, tanh th_y) at every internal node (s_root = 1).
Float64 + autograd gradients + L-BFGS-B. Evidence only.

Targets:
  N3  : T1(root) / max(Q, sup P2, sup P3, sup T2)
  N3w : T1(root) / max(Q, sup P2, sup T2)          ((1.3) dropped; it is implied by (1.1)+(T0-2))
  M3' : T1(root) / max(Q, sup P2, sup P3)          ((T0-2) dropped)
  W12 : T1(root) / max(Q, sup P2)                  (only the w-side Carleson data)
  N2  : P2(root) / max(Q, sup P3, sup T1, sup T2)  (bounded by Theorem 1; sanity check)
  TH1 : P2(root) / ((16/3) Q + 3 sup T1)           (Theorem 1 says <= 1; adversarial check)
"""
import sys
import time
import autograd.numpy as anp
import numpy as onp
from autograd import value_and_grad
from scipy.optimize import minimize

EPS = 1e-12


def potentials(theta, N, lim=0.999999):
    nint = 2 ** N - 1
    tx = anp.tanh(theta[:nint]) * lim
    ty = anp.tanh(theta[nint:]) * lim
    X, Y = [], []
    off = 0
    for k in range(N):
        X.append(tx[off:off + 2 ** k]); Y.append(ty[off:off + 2 ** k]); off += 2 ** k
    S = [anp.ones(1)]
    for k in range(N):
        sL = S[k] * (1 + X[k]) * (1 + Y[k])
        sR = S[k] * (1 - X[k]) * (1 - Y[k])
        S.append(anp.reshape(anp.stack([sL, sR], axis=1), (-1,)))
    Xb = anp.zeros(2 ** N); P2 = anp.zeros(2 ** N); P3 = anp.zeros(2 ** N)
    T1 = anp.zeros(2 ** N); T2 = anp.zeros(2 ** N)
    sups = {"s": [S[N]], "P2": [], "P3": [], "T1": [], "T2": []}
    for k in range(N - 1, -1, -1):
        x, y, s = X[k], Y[k], S[k]
        axy = anp.sqrt(x * x * y * y + EPS)
        XL, XR = Xb[0::2], Xb[1::2]
        ell = 4 * axy * (4 * axy * s + XL + XR)
        Xb = 4 * axy * s + (XL + XR) / 2
        pwL, pwR = (1 + y) / 2, (1 - y) / 2
        pvL, pvR = (1 + x) / 2, (1 - x) / 2
        P2 = 4 * y * y * s + pwL * P2[0::2] + pwR * P2[1::2]
        P3 = 4 * x * x * s + pvL * P3[0::2] + pvR * P3[1::2]
        T1 = ell + pwL * T1[0::2] + pwR * T1[1::2]
        T2 = ell + pvL * T2[0::2] + pvR * T2[1::2]
        sups["s"].append(s); sups["P2"].append(P2); sups["P3"].append(P3)
        sups["T1"].append(T1); sups["T2"].append(T2)
    return {k: anp.concatenate(v) for k, v in sups.items()}, T1[0], P2[0]


def lse(v, beta):
    m = anp.max(v)
    return m + anp.log(anp.sum(anp.exp(beta * (v - m)))) / beta


def make_obj(N, target, beta):
    def obj(theta):
        sp, t1root, p2root = potentials(theta, N)
        logs = {k: anp.log(v + 1e-300) for k, v in sp.items()}
        if target == "N3":
            num = anp.log(t1root); den = [logs["s"], logs["P2"], logs["P3"], logs["T2"]]
        elif target == "N3w":
            num = anp.log(t1root); den = [logs["s"], logs["P2"], logs["T2"]]
        elif target == "M3p":
            num = anp.log(t1root); den = [logs["s"], logs["P2"], logs["P3"]]
        elif target == "W12":
            num = anp.log(t1root); den = [logs["s"], logs["P2"]]
        elif target == "N2":
            num = anp.log(p2root); den = [logs["s"], logs["P3"], logs["T1"], logs["T2"]]
        elif target == "TH1":
            q, t = anp.exp(lse(logs["s"], beta)), anp.exp(lse(logs["T1"], beta))
            return -(anp.log(p2root) - anp.log(16.0 / 3.0 * q + 3.0 * t))
        return -(num - lse(anp.concatenate(den), beta))
    return obj


def exact_ratio(theta, N, target):
    sp, t1root, p2root = potentials(theta, N)
    mx = {k: float(onp.max(v)) for k, v in sp.items()}
    if target == "N3":
        return float(t1root) / max(mx["s"], mx["P2"], mx["P3"], mx["T2"]), mx, float(t1root)
    if target == "N3w":
        return float(t1root) / max(mx["s"], mx["P2"], mx["T2"]), mx, float(t1root)
    if target == "M3p":
        return float(t1root) / max(mx["s"], mx["P2"], mx["P3"]), mx, float(t1root)
    if target == "W12":
        return float(t1root) / max(mx["s"], mx["P2"]), mx, float(t1root)
    if target == "TH1":
        return float(p2root) / (16.0 / 3.0 * mx["s"] + 3.0 * mx["T1"]), mx, float(p2root)
    return float(p2root) / max(mx["s"], mx["P3"], mx["T1"], mx["T2"]), mx, float(p2root)


def run(N, target, restarts=4, seed=0, iters=3000, init=None):
    rng = onp.random.default_rng(seed)
    best = (-1, None)
    for r in range(restarts):
        if init is not None and r == 0:
            th = init.copy()
        else:
            th = rng.normal(0, 1.0, 2 * (2 ** N - 1))
        for beta in [5.0, 20.0, 80.0, 300.0]:
            f = value_and_grad(make_obj(N, target, beta))
            res = minimize(lambda t: tuple(map(lambda z: onp.asarray(z, dtype=float), f(t))), th, jac=True,
                           method="L-BFGS-B", bounds=[(-12, 12)] * th.size, options={"maxiter": iters})
            th = res.x
        ratio, mx, val = exact_ratio(th, N, target)
        if ratio > best[0]:
            best = (ratio, th, mx, val)
    return best


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "N3"
    Ns = [int(a) for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else [3, 4, 5, 6, 7, 8]
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    prev = None
    for N in Ns:
        t0 = time.time()
        init = None
        if prev is not None and prev.size == 2 * (2 ** (N - 1) - 1):  # warm start from depth N-1
            init = onp.zeros(2 * (2 ** N - 1))
            nold = 2 ** (N - 1) - 1
            init[:nold] = prev[:nold]
            init[2 ** N - 1:2 ** N - 1 + nold] = prev[nold:]
        ratio, th, mx, val = run(N, target, restarts=restarts, seed=N, init=init)
        prev = th
        onp.save("/tmp/optxy_%s_N%d.npy" % (target, N), th)
        print("%s N=%d ratio=%.4f  target=%.4f  maxes=%s  (%.0fs)" % (
            target, N, ratio, val, {k: round(v, 4) for k, v in mx.items()}, time.time() - t0), flush=True)
