# Curated by Paata Ivanisvili
# Hostile audit: Lemmas 4.1 and 4.2 (measure of the exceptional sets), adversarial search over the zeros tau_s and beta; exact measures on fine grids.
import numpy as np, sys
from multiprocessing import Pool
def meas41(l, b, z, rho, B, n=40001):    # I=[0,1], h=l
    x = (np.arange(n) + .5) / n; tau = rho * np.exp(1j * l * z); be = np.exp(1j * l * b)
    with np.errstate(divide='ignore'): v = np.log(np.maximum(1, abs(be - tau)[None, :] / abs(np.exp(1j * l * x)[:, None] - tau[None, :]))).sum(1)
    return (v > len(z) * np.log(B)).mean() * B / 4
def meas42(z, rho, B, n=60001):
    u = (np.arange(n) + .5) / n * 2 * np.pi; tau = rho * np.exp(1j * z)
    with np.errstate(divide='ignore'): v = np.log(np.maximum(1, abs(1 - tau)[None, :] / abs(np.exp(1j * u)[:, None] - tau[None, :]))).sum(1)
    return (v > len(z) * np.log(B)).mean() * 2 * np.pi / (4 * np.arcsin(2 / B))
def job(seed):
    rng = np.random.default_rng(seed); d = int(rng.integers(1, 9)); kind = seed % 2
    if kind == 0:
        l = rng.choice([.1, 1., 2., 2.5]); B = 4 * 10 ** (rng.random() * .8); q = [rng.random(), rng.random(d), np.exp(.3 * rng.normal(size=d) * (rng.random() < .5))]
        f = lambda q: meas41(l, np.clip(q[0], 0, 1), q[1], q[2], B, 8001)
    else:
        B = 2 * 10 ** (rng.random() * .8); q = [0., rng.random(d) * 6.283, np.exp(.3 * rng.normal(size=d) * (rng.random() < .5))]; f = lambda q: meas42(q[1], q[2], B, 12001)
        if rng.random() < .6: q[1] = np.pi + .5 * rng.normal(size=d) / B
    cur = f(q)
    for _ in range(400):
        s = rng.choice([.003, .03, .3]); p = [q[0] + s * rng.normal(), q[1] + s * rng.normal(size=d), q[2] * np.exp(s * rng.normal(size=d))]
        v = f(p)
        if v >= cur: cur, q = v, p
    fine = meas41(l, np.clip(q[0], 0, 1), q[1], q[2], B, 400001) if kind == 0 else meas42(q[1], q[2], B, 400001)
    return kind, fine, d, B
if __name__ == "__main__":
    with Pool(8) as P: R = P.map(job, range(int(sys.argv[1])))
    for k, nm in ((0, "Lemma 4.1: measure/(4|I|/B)"), (1, "Lemma 4.2: measure/(4 arcsin(2/B))")):
        S = sorted([r[1:] for r in R if r[0] == k], reverse=True); print(nm, "largest: ", ["%.4f (d=%d,B=%.1f)" % t for t in S[:4]], " by d:", {d: round(max(t[0] for t in S if t[1] == d), 4) for d in sorted({t[1] for t in S})})
    print("Polya bound 2^{-1/d}:", {d: round(2 ** (-1 / d), 4) for d in range(1, 9)})
    from math import cos; print("1/cos(5/4) = %.4f < 4" % (1 / cos(1.25)))
