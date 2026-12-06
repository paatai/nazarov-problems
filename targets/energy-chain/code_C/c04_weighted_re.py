"""c04: weighted relative entropy W = sum_k theta^k (u_k - c)^2.
Claimed exact identity (any f, any bounded nonnegative solution, c>0, theta in (0,1)):
  dW/dt = 2(u_0-c)(f-c^2) - c(u_0-c)^2 - sum_k theta^k q(u_k,u_{k+1}),
  q(a,b) = c(2theta-1)(a-b)^2 + c(1-theta)(b-c)^2 + 2(1-theta) b (a-c)^2   (>= 0 if theta >= 1/2).
Checks: (i) identity by finite differences; (ii) for f == c^2: W(t) <= W(0) exp(-kappa t), kappa = c(1-theta)/theta;
(iii) with random bang-bang f: W(t) <= max(W(0), F^2/(kappa(c-kappa))), F = sup|f-c^2|.
"""
import numpy as np
from coreC import run_snaps

rng = np.random.default_rng(4)
dt = 1e-3
N = 400
NM = N - 80


def W_of(S, c, th):
    w = th ** np.arange(NM)
    return ((S[:, :NM] - c) ** 2 * w).sum(axis=1)


def pred_of(S, s_arr, c, th):
    w = th ** np.arange(NM - 1)
    a = S[:, :NM - 1]; b = S[:, 1:NM]
    q = c * (2 * th - 1) * (a - b) ** 2 + c * (1 - th) * (b - c) ** 2 + 2 * (1 - th) * b * (a - c) ** 2
    f = s_arr ** 2
    return 2 * (S[:, 0] - c) * (f - c * c) - c * (S[:, 0] - c) ** 2 - (q * w).sum(axis=1)


def killer_record():
    d = [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.4119, 0.0001, 0.9784, 0, 0.9999, 0.0659, 0.9965, 0.0785, 0.9607, 0.189]
    u = np.zeros(N); u[:len(d)] = d
    return u


every = 5
for name, u0, c, th, fkind in [("zero data f=1", np.zeros(N), 1.0, 0.5, "const"),
                               ("killer record f=1", killer_record(), 1.0, 0.5, "const"),
                               ("killer record f=1 th=.8", killer_record(), 1.0, 0.8, "const"),
                               ("random data f=.49", rng.random(N), 0.7, 0.6, "const"),
                               ("random data bang-bang f, c=1", rng.random(N), 1.0, 0.7, "bang"),
                               ("zero data bang-bang f, c=.7071", np.zeros(N), 0.5 ** 0.5, 0.75, "bang")]:
    T = 30.0
    ns = int(T / dt)
    if fkind == "const":
        sv = np.full(ns, c)
    else:
        blocks = rng.integers(0, 2, size=int(T / 0.37) + 2).astype(float)
        sv = blocks[(np.arange(ns) * dt / 0.37).astype(int)]
    S = run_snaps(u0.copy(), sv, dt, every)
    s_snap = sv[np.minimum(np.arange(S.shape[0]) * every, ns - 1)]
    Wt = W_of(S, c, th)
    pr = pred_of(S, s_snap, c, th)
    fd = (Wt[2:] - Wt[:-2]) / (2 * every * dt)
    # skip stencils that straddle a forcing switch
    ok = np.ones(len(fd), bool)
    if fkind == "bang":
        sw = np.abs(np.diff(s_snap)) > 0
        bad = np.zeros(len(s_snap), bool); bad[1:] |= sw; bad[:-1] |= sw
        ok = ~(bad[:-2] | bad[1:-1] | bad[2:])
    err = np.abs(fd - pr[1:-1])[ok].max()
    kappa = c * (1 - th) / th
    tt = np.arange(S.shape[0]) * every * dt
    F = np.abs(s_snap ** 2 - c * c).max()
    if fkind == "const":
        ratio = (Wt / (Wt[0] * np.exp(-kappa * tt))).max()
        print("%-32s c=%.3f th=%.2f |fd-pred|=%.1e  max W(t)/(W0 e^{-kappa t}) = %.4f  (W0=%.3f, W(T)=%.2e)"
              % (name, c, th, err, ratio, Wt[0], Wt[-1]))
    else:
        bound = max(Wt[0], F ** 2 / (kappa * (c - kappa)))
        print("%-32s c=%.3f th=%.2f |fd-pred|=%.1e  max W = %.3f <= bound %.3f ; max_t pred = %.3f"
              % (name, c, th, err, Wt.max(), bound, pr.max()))
    # site-wise check: |u_k - c| <= th^{-k/2} sqrt(sup W)
    dev = np.abs(S[:, :NM] - c).max(axis=0)
    sb = th ** (-np.arange(NM) / 2) * np.sqrt(Wt.max())
    print("      site-wise: max_k dev_k / (th^{-k/2} sqrt(sup W)) = %.4f ; sup_u = %.4f" % ((dev / sb).max(), S[:, :NM].max()))
