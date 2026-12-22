"""Numerical check of the bookkeeping estimate used in Theorem D of the report (Claim E):
for random block structures (tail references b_1 > b_2 > ... with ratio >= e^lam, then two-sided stages
(a_s,b_s) in which one of a_s, b_s drops by a factor >= e^lam), for a C^2 function c on the circle and for
arbitrary bounded numbers tau_m,  |sum_B phi_B[c] * (tau_end - tau_begin)| <= C ||c||_{C^2} max|tau|
with a constant C independent of the number of blocks and of the size of the largest reference."""
import numpy as np
rng = np.random.default_rng(1); lam = 0.24565978
def ctil(y, k):                                       # c(theta)=cos(k theta + 1) on the circle, y = tan(theta/2)
    th = 2 * np.arctan(y) if np.isfinite(y) else np.pi
    return np.cos(k * th + 1)
worst = 0
for trial in range(20000):
    k = rng.integers(1, 4); norm = (1 + k + k * k)
    D = 10 ** rng.uniform(0, 12)
    blocks = []
    b = D * rng.random()
    for _ in range(rng.integers(0, 15)):
        blocks.append(ctil(b, k) - ctil(0, k)); b *= np.exp(-lam * (1 + 3 * rng.exponential()))
    a = D * rng.random()
    for _ in range(rng.integers(0, 40)):
        al, be = b / (a + b), a / (a + b)
        blocks.append(al * ctil(-a, k) + be * ctil(b, k) - ctil(0, k))
        if rng.random() < .5: a *= np.exp(-lam * (1 + 3 * rng.exponential()))
        else: b *= np.exp(-lam * (1 + 3 * rng.exponential()))
    if not blocks: continue
    mode = rng.integers(3)
    tau = rng.uniform(-1, 1, len(blocks) + 1) if mode == 0 else (np.sign(rng.standard_normal(len(blocks) + 1)) if mode == 1 else np.cumsum(rng.choice([-1, 1], len(blocks) + 1)))
    tau = tau / max(1, abs(tau).max())
    # adversarial choice: align increments with the sign of phi_B
    s = abs(np.sum(np.array(blocks) * np.diff(tau)))
    inc = np.sign(blocks); t2 = np.concatenate([[0], np.cumsum(inc)]); t2 = t2 - (t2.max() + t2.min()) / 2; t2 /= max(1, abs(t2).max())
    s2 = abs(np.sum(np.array(blocks) * np.diff(t2)))
    worst = max(worst, s / norm, s2 / norm)
print("largest ratio over 20000 random structures (up to 55 blocks, references up to 1e12): %.3f" % worst)
