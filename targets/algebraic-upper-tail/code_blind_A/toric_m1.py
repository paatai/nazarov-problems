"""Evidence only (P5 setting, m = 1): real zeros of the Gaussian real section of O(d) on CP^1 with a toric,
non-Fubini-Study metric. Weight psi(z) = Psi(log|z|^2), Psi(t) = log(1+e^t) + EPS*chi(t), chi = e^t/(1+e^t)^2
(a smooth function on CP^1). Psi'' = chi*(1 + EPS*((1-2 sigma)^2 - 2 chi)) > 0 for EPS = 0.5.
Monomials are orthogonal for int |a|^2 e^{-d psi} omega, omega = (i/2pi) ddbar psi, so the real ONB is z^k/||z^k||,
||z^k||^2 = int e^{kt - d Psi(t)} Psi''(t) dt. g-length of RP^1 = int sqrt(Psi''(t)) dt; V_d = length * sqrt(d).
Zeros are counted by sign changes of u = s e^{-d psi/2} on a cyclic grid of RP^1 (d even), spacing 1/(40 sqrt d) in g-length.
Run: OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 nice -n 10 python3 -B toric_m1.py
"""
import sys
import numpy as np

EPS = 0.5
RNG = np.random.default_rng(20261221)


def sig(t):
    return 0.5 * (1.0 + np.tanh(0.5 * t))


def Psi(t):
    chi = sig(t) * (1.0 - sig(t))
    return np.logaddexp(0.0, t) + EPS * chi


def Psi2(t):
    s = sig(t)
    chi = s * (1.0 - s)
    return chi * (1.0 + EPS * ((1.0 - 2.0 * s) ** 2 - 2.0 * chi))


def lognorms(d):
    t = np.arange(-70.0, 70.0, 0.002)
    base = -d * Psi(t) + np.log(np.maximum(Psi2(t), 1e-300))
    out = np.empty(d + 1)
    for k in range(d + 1):
        a = k * t + base
        mx = a.max()
        out[k] = 0.5 * (mx + np.log(np.exp(a - mx).sum() * 0.002))
    return out


def length():
    t = np.arange(-80.0, 80.0, 0.001)
    return np.sqrt(Psi2(t)).sum() * 0.001


def grid(d, T=30.0):
    t = np.arange(-T, T, 0.0005)
    ds = np.sqrt(Psi2(t)) * 0.0005 / 2.0  # g-length element on each half-line
    s = np.concatenate([[0.0], np.cumsum(ds)[:-1]])
    step = 1.0 / (40.0 * np.sqrt(d))
    tg = np.interp(np.arange(0.0, s[-1], step), s, t)
    return tg


def basis(d):
    ln = lognorms(d)
    tg = grid(d)
    k = np.arange(d + 1)
    logmag = 0.5 * np.outer(tg, k) - 0.5 * d * Psi(tg)[:, None] - ln[None, :]
    mag = np.exp(logmag)
    neg = mag[::-1] * ((-1.0) ** k)[None, :]  # x<0, ordered from -infinity-side to 0-side
    pos = mag  # x>0, ordered from 0-side to +infinity-side
    return np.vstack([neg, pos])  # cyclic order on RP^1 (d even)


def run(d, n, batch=2000):
    B = basis(d)
    counts = []
    done = 0
    while done < n:
        b = min(batch, n - done)
        xi = RNG.standard_normal((b, d + 1))
        U = xi @ B.T
        sg = np.signbit(U)
        ch = (sg != np.roll(sg, -1, axis=1)).sum(axis=1)
        counts.append(ch)
        done += b
    return np.concatenate(counts)


if __name__ == "__main__":
    L = length()
    print(f"EPS={EPS}  g-length of RP^1 = {L:.6f} (Fubini-Study: pi = {np.pi:.6f})")
    plan = [(64, 40000), (256, 40000), (1024, 20000), (4096, 6000)]
    if len(sys.argv) > 1:
        plan = plan[: int(sys.argv[1])]
    for d, n in plan:
        N = run(d, n)
        V = L * np.sqrt(d)
        m = N.mean()
        line = (f"d={d:5d} n={n:6d}  mean N/(V/pi)={m / (V / np.pi):.4f}  sd/d^(1/4)={N.std() / d ** 0.25:.4f}  "
                f"parity_even={np.mean(N % 2 == 0):.3f}")
        for e in (0.03, 0.06, 0.1):
            p = np.mean(N > (1 / np.pi + e) * V)
            q = np.mean(N < (1 / np.pi - e) * V)
            lp = -np.log(p) / np.sqrt(d) if p > 0 else float("inf")
            line += f" | eps={e}: P_up={p:.2e} (-logP/sqrt d={lp:.3f}) P_low={q:.2e}"
        print(line, flush=True)
