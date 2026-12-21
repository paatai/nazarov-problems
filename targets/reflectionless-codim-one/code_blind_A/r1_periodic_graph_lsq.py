"""Evidence for R1/R2(a) in d = 2: no density makes the Riesz transform constant on a non-flat periodic graph.

Gamma = {(t, a*A(t))}, A 2*pi-periodic; zeta(t) = t + i a A(t).  In complex notation K(z) = z/|z|^2 = 1/conj(z).  The
2*pi-periodised kernel uses symmetric summation, sum_n 1/(w + 2 pi n) = (1/2) cot(w/2); this differs from the JN19
renormalisation only by an additive constant, which is harmless since constants are factored out.  Hence, for real h,

    T(h sigma)(zeta(s)) = conj( p.v. int_0^{2pi} h(t) |zeta'(t)| (1/2) cot((zeta(s) - zeta(t))/2) dt ).

With f = h |zeta'| / zeta' this is conj( pi * Hf(s) + int f(t) R(s,t) dt ), where Hf is the conjugate function on the
circle (symbol -i sign k), R(s,t) = zeta'(t) cot((zeta(s)-zeta(t))/2)/2 - cot((s-t)/2)/2 is smooth, and
R(s,s) = -zeta''(s) / (2 zeta'(s)).  The smooth part uses the trapezoidal rule (spectrally accurate).

Reflectionless (via the principal-value characterisation) means T(h sigma) = const on Gamma.  We compute
    sigma_min = min over real h with RMS(h) = 1 of RMS( T(h sigma) - mean(T(h sigma)) ),
the smallest singular value of the linear map h -> T(h sigma) modulo constants.  For the flat line sigma_min = 0
(h = 1).  R1 predicts sigma_min > 0 for every non-flat graph (R1 itself only concerns h > 0; this test is stronger: it
allows signed h).  Evidence only.
Run: nice -n 10 python3 r1_periodic_graph_lsq.py
"""
import numpy as np


def operator_matrix(N, a, A, dA, ddA):
    t = 2 * np.pi * np.arange(N) / N
    z = t + 1j * a * A(t)
    dz = 1 + 1j * a * dA(t)
    ddz = 1j * a * ddA(t)
    k = np.fft.fftfreq(N, d=1.0 / N)
    symbol = -1j * np.sign(k)
    F = np.fft.fft(np.eye(N), axis=0)
    H = np.fft.ifft(symbol[:, None] * F, axis=0)
    S, Tt = np.meshgrid(t, t, indexing="ij")
    ZS, ZT = np.meshgrid(z, z, indexing="ij")
    dZT = np.broadcast_to(dz[None, :], (N, N))
    with np.errstate(divide="ignore", invalid="ignore"):
        R = dZT * 0.5 / np.tan((ZS - ZT) / 2) - 0.5 / np.tan((S - Tt) / 2)
    R[np.arange(N), np.arange(N)] = -ddz / (2 * dz)
    D = np.diag(np.abs(dz) / dz)
    Amat = np.pi * H @ D + (2 * np.pi / N) * R @ D
    return np.conj(Amat)


def sigma_min_mod_constants(M):
    N = M.shape[0]
    P = np.eye(N) - np.ones((N, N)) / N
    PM = P @ M
    B = np.vstack([PM.real, PM.imag])
    sv = np.linalg.svd(B, compute_uv=False)
    _, _, Vt = np.linalg.svd(B)
    return sv[-1], Vt[-1]


def main():
    cases = {
        "sin t": (lambda t: np.sin(t), lambda t: np.cos(t), lambda t: -np.sin(t)),
        "sin t + 0.5 cos 3t": (
            lambda t: np.sin(t) + 0.5 * np.cos(3 * t),
            lambda t: np.cos(t) - 1.5 * np.sin(3 * t),
            lambda t: -np.sin(t) - 4.5 * np.cos(3 * t),
        ),
    }
    for name, (A, dA, ddA) in cases.items():
        print(f"== A(t) = {name} ==")
        for a in (0.0, 0.01, 0.05, 0.1, 0.2, 0.4):
            row = []
            for N in (64, 128, 256):
                M = operator_matrix(N, a, A, dA, ddA)
                smin, v = sigma_min_mod_constants(M)
                row.append(smin)
            M = operator_matrix(256, a, A, dA, ddA)
            smin, v = sigma_min_mod_constants(M)
            v = v / np.sign(v.sum()) if v.sum() != 0 else v
            print(
                f"a={a:<5} sigma_min(N=64,128,256) = "
                + ", ".join(f"{x:.3e}" for x in row)
                + f";  minimiser (N=256): min/max = {v.min()/v.max():+.3f}"
            )
    flat = operator_matrix(128, 0.0, *cases["sin t"])
    h = np.ones(128)
    print("flat line, h = 1: max |T(h sigma)| =", np.abs(flat @ h).max())


if __name__ == "__main__":
    main()
