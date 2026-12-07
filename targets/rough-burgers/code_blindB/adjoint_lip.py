"""Evidence for Lemma 4.1(b) (B3): for  phi_s + Lambda phi = b phi_x,  phi(0) = psi,
    ||phi_x(s)||_inf <= e^{K s} ||psi'||_inf   whenever  b_x <= K,
uniformly in the smoothness of b.  b = Gaussian mollification (width sigma = 1/n) of a sawtooth:
  case D: b = +K (frac(x) - 1/2)  -> b_x = K - K*G_sigma <= K (downward jump: the admissible direction)
  case U: b = -K (frac(x) - 1/2)  -> max b_x ~ K n / sqrt(2 pi) (upward jump: one-sided bound fails)
Pseudo-spectral in x (2/3 dealiasing), integrating-factor (Lawson) RK4 in s; single-threaded.
Prints max_s ||phi_x(s)||_inf / (e^{K s} ||psi'||_inf) (Lemma 4.1(b) predicts <= 1 in case D),
the plain max_s ||phi_x||_inf, and max |phi| (Lemma 4.1(a) predicts <= 1).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np


def run(K, n, sign, S, N):
    x = np.arange(N) / N
    k = np.fft.fftfreq(N, d=1.0 / N)
    lam = 2 * np.pi * np.abs(k)
    ik = 2j * np.pi * k
    keep = np.abs(k) <= N // 3
    sigma = 1.0 / n
    saw = sign * K * (x - 0.5)
    b = np.real(np.fft.ifft(np.fft.fft(saw) * np.exp(-2 * (np.pi * sigma * k) ** 2)))
    bx = np.real(np.fft.ifft(ik * np.fft.fft(b)))
    psi = np.sin(2 * np.pi * x)
    dpsi = 2 * np.pi

    def nonlin(ph):
        phx = np.real(np.fft.ifft(ik * ph))
        out = np.fft.fft(b * phx)
        out[~keep] = 0.0
        return out

    ds = 0.5 * 2.67 / (N * max(K, 1e-9))
    nsteps = int(np.ceil(S / ds))
    ds = S / nsteps
    E = np.exp(-lam * ds)
    E2 = np.exp(-lam * ds / 2)
    ph = np.fft.fft(psi)
    ratio, gmax, umax = 1.0, dpsi, 1.0
    for j in range(1, nsteps + 1):
        k1 = nonlin(ph)
        k2 = nonlin(E2 * (ph + 0.5 * ds * k1))
        k3 = nonlin(E2 * ph + 0.5 * ds * k2)
        k4 = nonlin(E * ph + ds * E2 * k3)
        ph = E * ph + ds / 6 * (E * k1 + 2 * E2 * (k2 + k3) + k4)
        ph[~keep] = 0.0
        if j % 10 == 0 or j == nsteps:
            s = j * ds
            phx = np.real(np.fft.ifft(ik * ph))
            g = np.max(np.abs(phx))
            gmax = max(gmax, g)
            ratio = max(ratio, g / (np.exp(K * s) * dpsi))
            umax = max(umax, np.max(np.abs(np.real(np.fft.ifft(ph)))))
    return bx.max(), ratio, gmax, umax


def main():
    S = 0.5
    print(f"S = {S}, psi = sin(2 pi x), ||psi'|| = 2 pi")
    print(f"{'case':>4} {'K':>4} {'n':>5} {'N':>5} {'max b_x':>9} {'max ||phi_x||/(e^Ks 2pi)':>25} "
          f"{'max ||phi_x||/2pi':>18} {'max|phi|':>9}")
    for K in [5.0, 20.0]:
        for case, sign in [("D", 1.0), ("U", -1.0)]:
            for n in [16, 64, 256]:
                N = max(1024, 16 * n)
                bxm, ratio, gmax, umax = run(K, n, sign, S if K <= 5 else 0.15, N)
                print(f"{case:>4} {K:4.0f} {n:5d} {N:5d} {bxm:9.2f} {ratio:25.4f} {gmax / (2 * np.pi):18.4f} {umax:9.4f}")


if __name__ == "__main__":
    main()
