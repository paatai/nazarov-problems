"""Independent check of Lemma 5.2(ii) and Remark 5.3(b) (m = 1, unit tiles), with negative controls.

C*(L) = sup_Phi sum_j sup_{tile j} |q_near * Phi|^2 / ||Phi||^2,  q_near = q 1_{|x|<L}.
  S_box : Phi = 1_{B(0,L)}                      (lower bound for C*, the sharpness example)
  S_asc : monotone ascent over Phi (power iteration on the max-of-quadratics functional), lower bound for C*
  U     : ||k#||_1^2 with the optimal majorant k#(z) = sup_{|w-z|<=1}|q_near(w)|  (Lemma 5.1, upper bound for C*)
Ratios are divided by I(L)^2, I(L) = int_{-L}^{L} |q|.  Lemma 5.2(ii) + Remark 5.3(b) predict
S_box <= S_asc <= U, all of order I(L)^2 (= order Psi#(L)^2) uniformly in L.
Run: OMP_NUM_THREADS=2 nice -n 10 python3 tilesum_check.py
"""
import numpy as np
from scipy.ndimage import maximum_filter1d

H = 1.0 / 16  # grid step; unit tiles [j-1/2, j+1/2)


def qbeta(x, b):
    return (1.0 + x * x) ** (-b / 2)


def dqbeta(x, b):  # sign-changing kernel q = q_beta'
    return -b * x * (1.0 + x * x) ** (-b / 2 - 1)


def conv(a, b):
    n = len(a) + len(b) - 1
    nf = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(a, nf) * np.fft.rfft(b, nf), nf)[:n]


def tiles(g, x0):
    x = x0 + H * np.arange(len(g))
    j = np.floor(x + 0.5).astype(np.int64)
    a = np.abs(g)
    jmin = j.min()
    m = np.zeros(j.max() - jmin + 1)
    np.maximum.at(m, j - jmin, a)
    return float(np.sum(m * m)), j


def run(qfun, b, L, W, iters=25, seed=0):
    kq = int(round(L / H))
    xq = H * np.arange(-kq, kq + 1)
    qn = qfun(xq, b)
    kw = int(round(W / H))
    xw = H * np.arange(-kw, kw + 1)
    I = H * np.sum(np.abs(qn))
    x0 = xq[0] + xw[0]
    phi0 = (np.abs(xw) < L).astype(float)
    s_box = tiles(H * conv(qn, phi0), x0)[0] / (H * np.sum(phi0 ** 2))
    best = s_box
    rng = np.random.default_rng(seed)
    for start in (("box", "rand") if iters > 0 else ()):
        phi = phi0.copy() if start == "box" else rng.standard_normal(len(xw))
        phi /= np.sqrt(H * np.sum(phi ** 2))
        for _ in range(iters):
            g = H * conv(qn, phi)
            val, j = tiles(g, x0)
            best = max(best, val)
            a = np.abs(g)
            order = np.lexsort((-a, j))
            first = np.ones(len(order), bool)
            first[1:] = j[order][1:] != j[order][:-1]
            idx = order[first]
            dirac = np.zeros(len(g))
            dirac[idx] = g[idx]
            d = H * conv(dirac, qn[::-1])[2 * kq: 2 * kq + len(xw)]
            nd = np.sqrt(H * np.sum(d ** 2))
            if nd == 0:
                break
            phi = d / nd
        best = max(best, tiles(H * conv(qn, phi), x0)[0])
    r = int(round(1.0 / H))
    ks = maximum_filter1d(np.pad(np.abs(qn), r), size=2 * r + 1, mode="constant")
    U = (H * np.sum(ks)) ** 2
    return s_box, best, U, I


def psi_sharp(L, b, m=1):
    return np.log(2 + L) if b == m else (1 + L) ** (m - b)


if __name__ == "__main__":
    print("m=1, unit tiles, grid step 1/16. Ratios are divided by I(L)^2, I(L)=int_{|x|<L}|q|.")
    print("Prediction (Lemma 5.2(ii) + Remark 5.3(b)): S_box <= S_asc <= U, all of order I(L)^2, uniformly in L.")
    print(f"{'kernel':>8} {'beta':>5} {'L':>6} {'S_box/I^2':>10} {'S_asc/I^2':>10} {'U/I^2':>8} {'I/Psi#':>8}")
    for b in (0.6, 0.75, 0.9, 1.0):
        for L in (10, 30, 100, 300, 1000):
            s, a, U, I = run(qbeta, b, L, W=3 * L)
            print(f"{'q_beta':>8} {b:5.2f} {L:6d} {s/I**2:10.3f} {a/I**2:10.3f} {U/I**2:8.3f} {I/psi_sharp(L, b):8.3f}")
    print("\nNegative control NC1 (no near/far split): full q_beta (truncated at 40L'), Phi = 1_{B(0,L')};")
    print("S/||Phi||^2 must grow without bound in L', while with q_near at fixed L=30 it stays below U(30).")
    for b in (0.75, 1.0):
        U30 = run(qbeta, b, 30, W=30, iters=0)[2]
        kq = int(round(30 / H)); xq = H * np.arange(-kq, kq + 1); qn = qbeta(xq, b)
        for Lp in (30, 100, 300, 1000):
            s_full = run(qbeta, b, 40 * Lp, W=Lp, iters=0)[0]
            kw = int(round(Lp / H)); xw = H * np.arange(-kw, kw + 1); phi = (np.abs(xw) < Lp).astype(float)
            s_near = tiles(H * conv(qn, phi), xq[0] + xw[0])[0] / (H * np.sum(phi ** 2))
            print(f"  beta={b:4.2f} L'={Lp:5d}: full q: {s_full:9.2f}   q_near(L=30): {s_near:7.2f}   U(30) = {U30:7.2f}")
    print("\nNegative control NC2 (wrong power): S_box/Psi#(L) (not squared) must drift upward.")
    for b in (0.75, 1.0):
        row = [f"L={L}: {run(qbeta, b, L, W=L, iters=0)[0]/psi_sharp(L, b):8.3f}" for L in (10, 100, 1000)]
        print(f"  beta={b:4.2f}  " + "  ".join(row))
    print("\nControls NC3 (short range, q_1.5, beta=1.5>m) and NC4 (sign-changing q = q_0.75', |q'|<=C(1+|x|)^-1.75):")
    print("C*(L) must stay bounded as L grows (volume speed, item (11)).")
    for name, f, b in (("q_1.5", qbeta, 1.5), ("q_0.75'", dqbeta, 0.75)):
        for L in (10, 100, 1000):
            s, a, U, I = run(f, b, L, W=2 * L, iters=15)
            print(f"  {name:>8} L={L:5d}: S_box={s:8.3f} S_asc={a:8.3f} U={U:8.3f}")
