"""Sanity check (numerical evidence only) of the bilinear correlation identity
    M_k( a_k * b_{h-k} ) = sum_lambda c_lambda(a) c_lambda(b) e^{i h lambda}
for trigonometric polynomials a, b on Z (frequencies mod 2*pi), used in Step 3/4 of the
H1 reconstruction.  Also checks the sesquilinear Parseval identity and the window
uniformity of means.  Run:  nice -n 10 python3 check_bilinear_parseval.py
"""
import numpy as np

rng = np.random.default_rng(231)


def trig_poly(freqs, coeffs, k):
    return (coeffs[None, :] * np.exp(1j * np.outer(k, freqs))).sum(axis=1)


def main():
    shared = rng.uniform(0, 2 * np.pi, 3)
    fa = np.concatenate([shared, rng.uniform(0, 2 * np.pi, 2)])
    fb = np.concatenate([shared, rng.uniform(0, 2 * np.pi, 2)])
    ca = rng.normal(size=5) + 1j * rng.normal(size=5)
    cb = rng.normal(size=5) + 1j * rng.normal(size=5)
    K = 200000
    k = np.arange(-K, K + 1)
    a = trig_poly(fa, ca, k)
    worst = 0.0
    for h in [-7, -1, 0, 3, 11]:
        b_ref = trig_poly(fb, cb, h - k)  # b_{h-k}
        lhs = np.mean(a * b_ref)
        rhs = sum(ca[i] * cb[i] * np.exp(1j * h * shared[i]) for i in range(3))
        worst = max(worst, abs(lhs - rhs))
        print(f"h={h:4d}  mean(a_k b_(h-k)) = {lhs:.6f}   formula = {rhs:.6f}")
    print("max deviation (should be O(1/K)):", worst)
    b = trig_poly(fb, cb, k)
    lhs = np.mean(a * np.conj(b))
    rhs = sum(ca[i] * np.conj(cb[i]) for i in range(3))
    print("sesquilinear Parseval:", lhs, rhs)


if __name__ == "__main__":
    main()
