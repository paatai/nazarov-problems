"""Hostile-audit check (evidence only) of the general (non-reflectionless) inequalities used in
Theorems 4.1 and 5.1 of constructor_A.md, on random discrete far fields mu_far supported in
{|x-p| >= rho2} and random clusters in C = closed B(p, rho1), rho2 >= 2 rho1:

 (a) |G(y)| <= s 2^{s+1} |y-m| I(p,rho2)                                 [(M3)]
 (b) ||Err|| <= 2^{s+4} c2 (rho1^3/rho2) I(p,rho2) mu(C),  c2=(s+1)(s+6)    [Taylor + (K2)]
 (c) tr(A P_k) >= (k-s-1)(2/3)^{s+1} I(p,rho2) for every rank-k projection   [(K3)]
 (d) exact sup of |D^2K(w)[a,b,c]| |w|^{s+2} over unit a,b,c equals s(s+1) for s>=1
     (Banach: sup over a=b=c), so c2=(s+1)(s+6) is valid but lossy.
"""
import numpy as np

rng = np.random.default_rng(7)


def K(w, s):
    r = np.linalg.norm(w, axis=-1, keepdims=True)
    return w / r ** (s + 1)


def DK(w, s):
    r = np.linalg.norm(w)
    u = w / r
    return r ** (-s - 1) * (np.eye(len(w)) - (s + 1) * np.outer(u, u))


worst = {"a": 0, "b": 0, "c": np.inf}
for trial in range(200):
    d = int(rng.integers(3, 7))
    s = float(rng.uniform(1.0, d - 1.0))
    rho1 = 1.0
    rho2 = float(rng.uniform(2.0, 20.0))
    p = np.zeros(d)
    nc, nf = 50, 300
    u = rng.normal(size=(nc, d)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    Y = u * rng.uniform(0, 1, size=(nc, 1)) ** rng.uniform(0.2, 3)  # clusters of varied shape
    if trial % 3 == 0:
        Y[:, 2:] *= 0.05  # nearly flat clusters
    wc = rng.uniform(0.1, 1, nc)
    v = rng.normal(size=(nf, d)); v /= np.linalg.norm(v, axis=1, keepdims=True)
    if trial % 2 == 0:
        v[:, 1:] *= rng.uniform(0, 0.3)  # directionally concentrated far mass
        v /= np.linalg.norm(v, axis=1, keepdims=True)
    Xf = v * rho2 * (1 + rng.pareto(1.5, size=(nf, 1)))
    wf = rng.uniform(0.1, 1, nf)
    m = (wc[:, None] * Y).sum(0) / wc.sum()
    I = (wf * np.linalg.norm(Xf, axis=1) ** (-s - 1)).sum()
    G = (K(Y[:, None, :] - Xf[None, :, :], s) * wf[None, :, None]).sum(1) - (K(m - Xf, s) * wf[:, None]).sum(0)
    ra = np.linalg.norm(G, axis=1) / (s * 2 ** (s + 1) * np.linalg.norm(Y - m, axis=1) * I + 1e-300)
    worst["a"] = max(worst["a"], ra.max())
    A = sum(wf[i] * DK(m - Xf[i], s) for i in range(nf))
    H = G - (Y - m) @ A.T
    Err = np.einsum("ia,ib,i->ab", H, Y - m, wc)
    c2 = (s + 1) * (s + 6)
    worst["b"] = max(worst["b"], np.linalg.norm(Err, 2) / (2 ** (s + 4) * c2 * rho1 ** 3 / rho2 * I * wc.sum()))
    for k in range(1, d + 1):
        if k <= s + 1:
            continue  # Theorem 5.1 uses only k > s+1 (for k <= s+1 the factor k-s-1 <= 0)
        Q, _ = np.linalg.qr(rng.normal(size=(d, d)))
        P = Q[:, :k] @ Q[:, :k].T
        worst["c"] = min(worst["c"], np.trace(A @ P) - (k - s - 1) * (2 / 3) ** (s + 1) * I)

print("(a) max |G|/(s2^{s+1}|y-m|I)          =", worst["a"], "(must be <= 1)")
print("(b) max ||Err||/(2^{s+4}c2 rho1^3 I mu(C)/rho2) =", worst["b"], "(must be <= 1)")
print("(c) min tr(AP_k)-(k-s-1)(2/3)^{s+1} I  =", worst["c"], "(must be >= 0)")

# (d) exact sup for D^2K via a=b=c (Banach): T[a,a,a] = (s+1)r^{-s-2}((s+3)t^3 - 3t), t=a.u
for s in [1.0, 1.5, 2.0, 3.7]:
    t = np.linspace(-1, 1, 200001)
    print("(d) s=%.1f: sup|D2K|r^{s+2} = %.6f, s(s+1) = %.6f, claimed c2=(s+1)(s+6) = %.1f" % (
        s, ((s + 1) * np.abs((s + 3) * t ** 3 - 3 * t)).max(), s * (s + 1), (s + 1) * (s + 6)))
