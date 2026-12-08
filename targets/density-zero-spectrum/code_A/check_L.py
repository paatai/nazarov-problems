"""Sanity checks for Theorem L (constructor_A.md, section 5A). Evidence only.

Toy F = B + sum_{j=1,2} (b_j e_{k_j} + c_j e_{-k_j}), all pieces in PW_W, W = 1, k = (40, 1400), J = 1, w = k_1/4 = 10.
Checks, with a kernel psi whose spectrum lies in [-w, w]:
  (a)  int psi |F|^2 = int psi sigma^2,
  (b)  int psi |F|^4 = int psi E|X_t|^4   (exact identity for finite sums),
  and the pointwise random-model bound E|X_t|^4 <= 56 sigma(t)^4 (Step 2), with the observed maximal ratio.
The Riemann sums are exact up to domain truncation because the step is finer than the inverse bandwidth.
Single-threaded numpy.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(1)
W = 1.0
k = [40.0, 1400.0]
w = k[0] / 4


def fejer(t, width):
    """(sin(pi*width*t)/(pi*width*t))^2, spectrum in [-width, width]."""
    return np.sinc(width * t) ** 2


def piece(t, amp, shift, mod):
    """amp * fejer(t - shift, 0.5) * e^{2 pi i mod t}; spectrum in [-0.5 + mod, 0.5 + mod], |mod| <= 0.5."""
    return amp * fejer(t - shift, 0.5) * np.exp(2j * np.pi * mod * t)


def rand_piece_params():
    return (rng.normal() + 1j * rng.normal(), rng.uniform(-3, 3), rng.uniform(-0.5, 0.5))


def kernel(t):
    """w*K1(w t), K1(u) = c*sinc(u/2)^4 has spectrum in [-1, 1]; normalised numerically."""
    return w * np.sinc(w * t / 2) ** 4


def EX4_closed(B, b, c):
    """E|B + sum_j (b_j e^{i phi_j} + c_j e^{-i phi_j})|^4 for independent uniform phases."""
    s_j = [np.abs(bj) ** 2 + np.abs(cj) ** 2 for bj, cj in zip(b, c)]
    m_j = [2 * bj * cj for bj, cj in zip(b, c)]  # E[Y_j^2]
    s = sum(s_j)
    ES2 = sum(m_j)
    EY4 = [sj ** 2 + 2 * np.abs(bj) ** 2 * np.abs(cj) ** 2 for sj, bj, cj in zip(s_j, b, c)]
    ES4 = sum(EY4)
    n = len(b)
    for j in range(n):
        for l in range(n):
            if j != l:
                ES4 = ES4 + 2 * s_j[j] * s_j[l] + (m_j[j] * np.conj(m_j[l])).real
    B2 = np.abs(B) ** 2
    return B2 ** 2 + 4 * B2 * s + 2 * (np.conj(B) ** 2 * ES2).real + ES4


def EX4_grid(B, b, c, N=16):
    """Same expectation by exact quadrature on an N x N phase grid (exact for degree <= 4 per phase)."""
    ph = np.arange(N) / N
    p1, p2 = np.meshgrid(ph, ph, indexing="ij")
    X = (B + b[0] * np.exp(2j * np.pi * p1) + c[0] * np.exp(-2j * np.pi * p1)
         + b[1] * np.exp(2j * np.pi * p2) + c[1] * np.exp(-2j * np.pi * p2))
    return np.mean(np.abs(X) ** 4)


def main():
    lines = []
    for _ in range(5):
        B = rng.normal() + 1j * rng.normal()
        b = rng.normal(size=2) + 1j * rng.normal(size=2)
        c = rng.normal(size=2) + 1j * rng.normal(size=2)
        lines.append(f"closed-form vs grid E|X|^4: {EX4_closed(B, b, c):.12f} {EX4_grid(B, b, c):.12f}")

    worst = 0.0
    for _ in range(20000):
        B = (rng.normal() + 1j * rng.normal()) * rng.choice([0.0, 1.0, 0.1])
        b = (rng.normal(size=2) + 1j * rng.normal(size=2)) * rng.choice([0.0, 1.0, 0.1], size=2)
        c = (rng.normal(size=2) + 1j * rng.normal(size=2)) * rng.choice([0.0, 1.0, 0.1], size=2)
        sig2 = abs(B) ** 2 + np.sum(np.abs(b) ** 2 + np.abs(c) ** 2)
        if sig2 == 0:
            continue
        worst = max(worst, EX4_closed(B, b, c) / sig2 ** 2)
    lines.append(f"max observed E|X|^4 / sigma^4 over 20000 random coefficient sets: {worst:.4f} (bound used: 56)")

    h = 1.0 / (20 * k[1])
    t = np.arange(-40.0, 40.0, h)
    pB = rand_piece_params()
    pb = [rand_piece_params() for _ in range(2)]
    pc = [rand_piece_params() for _ in range(2)]
    Bt = piece(t, *pB)
    bt = [piece(t, *p) for p in pb]
    ct = [piece(t, *p) for p in pc]
    F = Bt.copy()
    for j in range(2):
        F += bt[j] * np.exp(2j * np.pi * k[j] * t) + ct[j] * np.exp(-2j * np.pi * k[j] * t)
    sig2 = np.abs(Bt) ** 2 + sum(np.abs(x) ** 2 for x in bt) + sum(np.abs(x) ** 2 for x in ct)
    EX4 = EX4_closed(Bt, bt, ct)
    Z = np.sum(kernel(t)) * h
    for x0 in [0.0, 0.37, 1.9, -2.6]:
        psi = kernel(t - x0) / Z
        a_F = np.sum(psi * np.abs(F) ** 2) * h
        a_s = np.sum(psi * sig2) * h
        b_F = np.sum(psi * np.abs(F) ** 4) * h
        b_X = np.sum(psi * EX4) * h
        lines.append(f"x={x0:+.2f}: int psi|F|^2={a_F:.10f} int psi sigma^2={a_s:.10f} | "
                     f"int psi|F|^4={b_F:.10f} int psi E|X|^4={b_X:.10f}")
    lines.append(f"global: int|F|^4={np.sum(np.abs(F)**4)*h:.10f} int E|X|^4={np.sum(EX4)*h:.10f}")
    with open(os.path.join(os.path.dirname(__file__), "check_L_out.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
