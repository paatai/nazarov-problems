"""Adversarial search against Theorems 2-3 of constructor_B.md (independent code).
Maximizes  rho2 = C_MS / MSbound  and  rho3 = C_MT / MTbound  (MSbound, MTbound: right sides of Thm 2 + Lemma 2.1
and of C_MT <= B1^{r'/(p-1)} MSbound) over dyadic cascades of depth n (split parameters tanh(x), |.|<0.995).
Both ratios must stay <= 1 if the proofs are right."""
import sys
import numpy as np
from ev import consts, thm3_rhs


def build(x, n, cmax=0.995):
    """x: (2, 2^n - 1) parameters -> leaf arrays v, w (mean 1)."""
    out = []
    for k in range(2):
        u = np.ones(1); pos = 0
        for l in range(n):
            t = cmax * np.tanh(x[k, pos:pos + 2 ** l]); pos += 2 ** l
            new = np.empty(2 ** (l + 1)); new[0::2] = u * (1 + t); new[1::2] = u * (1 - t)
            u = new
        out.append(u)
    return out


def objective(x, n, p, which):
    v, w = build(x, n)
    c = consts(v, w, p)
    b = thm3_rhs(c, p)
    if which == "rho2":
        return c["MS"] / b["MSbound"]
    return c["MT"] / b["MTbound"]


def es(n, p, which, iters, seed):
    rng = np.random.default_rng(seed)
    dim = 2 ** n - 1
    x = rng.standard_normal((2, dim)) * 1.5
    f = objective(x, n, p, which)
    sig = 0.6
    for it in range(iters):
        y = x + sig * rng.standard_normal(x.shape) * (rng.random(x.shape) < 0.15)
        fy = objective(y, n, p, which)
        if fy > f:
            x, f = y, fy
            sig = min(sig * 1.1, 3.0)
        else:
            sig = max(sig * 0.995, 0.05)
    return f, x


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    iters = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
    for p in (2.5, 3.0, 4.0, 6.0):
        for which in ("rho2", "rho3"):
            best = max(es(n, p, which, iters, seed + s)[0] for s in range(2))
            print(f"p={p} n={n} {which}: max = {best:.4f}", flush=True)
