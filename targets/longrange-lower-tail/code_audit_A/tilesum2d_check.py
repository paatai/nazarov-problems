"""m = 2 companion of tilesum_check.py: S_box = sum over unit tiles of sup|q_near * 1_{B(0,L)}|^2 / ||1_{B(0,L)}||^2
(lower bound for the constant of Lemma 5.2(ii)) and U = ||k#||_1^2 with k#(z) = q_beta((|z|-sqrt2)_+) 1{|z|<L+sqrt2}
(Lemma 5.1 with T = 1, upper bound), both divided by I(L)^2, I(L) = int_{B(0,L)} q_beta.  Prediction: both ratios stay
bounded above and below uniformly in L, including beta = m = 2 (the log^2 case).
Run: OMP_NUM_THREADS=2 nice -n 10 python3 tilesum2d_check.py
"""
import numpy as np
from scipy.integrate import quad
from scipy.signal import fftconvolve

H = 1.0 / 8


def q(r, b):
    return (1.0 + r * r) ** (-b / 2)


def run(b, L):
    k = int(round(L / H))
    x = H * np.arange(-k, k + 1)
    X, Y = np.meshgrid(x, x, indexing="ij")
    R = np.hypot(X, Y)
    qn = np.where(R < L, q(R, b), 0.0)
    phi = (R < L).astype(float)
    g = H * H * fftconvolve(qn, phi, mode="full")
    xs = 2 * x[0] + H * np.arange(g.shape[0])
    jx = np.floor(xs + 0.5).astype(np.int64)
    jx -= jx.min()
    n = jx.max() + 1
    m = np.zeros((n, n))
    np.maximum.at(m, (jx[:, None], jx[None, :]), np.abs(g))
    s_box = float(np.sum(m * m)) / (H * H * phi.sum())
    I = 2 * np.pi * quad(lambda u: q(u, b) * u, 0, L, limit=200)[0]
    ks = 2 * np.pi + 2 * np.pi * quad(lambda u: q(u, b) * (u + np.sqrt(2)), 0, L, limit=200)[0]
    return s_box / I ** 2, ks ** 2 / I ** 2


if __name__ == "__main__":
    print("m=2, unit tiles, grid step 1/8; ratios divided by I(L)^2")
    print(f"{'beta':>5} {'L':>4} {'S_box/I^2':>10} {'U/I^2':>8}")
    for b in (1.25, 1.5, 1.75, 2.0):
        for L in (8, 16, 32, 64):
            s, u = run(b, L)
            print(f"{b:5.2f} {L:4d} {s:10.3f} {u:8.3f}")
