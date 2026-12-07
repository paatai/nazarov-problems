"""Evidence only: pseudo-spectral evolution of (B) u_t + (u^2/2)_x + Lambda u = 0 on T = R/Z from V_K
(Fourier truncation of V, K = N/3 modes).  By L^1-contraction, ||S(t)V_K - S(t)V||_1 <= ||V_K - V||_1, so for large K
this approximates the KNS solution S(t)V.  Integrating-factor RK4, 2/3 dealiasing, single thread."""
import numpy as np


def h_arr(K):
    return np.cumsum(1.0 / (2 * np.arange(K) + 1))


def V_exact(x):
    x = np.mod(x, 1.0)
    return 2 / np.pi * np.log(1 / np.tan(np.pi * x / 2))


def run(N, t_out, cfl=0.25):
    K = N // 3
    k = np.fft.rfftfreq(N, d=1.0 / N)
    x = np.arange(N) / N
    kk = np.arange(1, K + 1)
    coef = 8 / np.pi**2 * h_arr(K) / kk                    # V = (8/pi^2) sum (h_k/k) sin 2 pi k x
    uh = np.zeros(len(k), dtype=complex)
    uh[1:K + 1] = coef * (-0.5j) * N                        # sin -> rfft convention
    mask = (k <= K).astype(float)
    L = -2 * np.pi * np.abs(k)

    def Nl(vh):
        v = np.fft.irfft(vh, n=N)
        return -1j * np.pi * k * np.fft.rfft(v * v) * mask

    u0 = np.fft.irfft(uh, n=N)
    t = 0.0
    out = []
    for T in t_out:
        while t < T - 1e-14:
            umax = np.max(np.abs(np.fft.irfft(uh, n=N)))
            dt = min(cfl / (N * max(umax, 1.0)), T - t)
            E = np.exp(L * dt / 2)
            E2 = E * E
            a = Nl(uh)
            b = Nl(E * (uh + dt / 2 * a))
            c = Nl(E * uh + dt / 2 * b)
            d = Nl(E2 * uh + dt * E * c)
            uh = E2 * uh + dt / 6 * (E2 * a + 2 * E * (b + c) + d)
            t += dt
        u = np.fft.irfft(uh, n=N)
        ux = np.fft.irfft(2j * np.pi * k * uh, n=N)
        out.append((T, np.max(np.abs(u)), np.max(ux), np.mean(np.abs(u - u0)), np.sqrt(np.mean(u**2)),
                    np.sqrt(np.mean((u - u0) ** 2))))
    return u0, out


if __name__ == "__main__":
    t_out = [0.0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1]
    for N in [2**11, 2**12, 2**13]:
        u0, out = run(N, t_out)
        print(f"N={N}, K={N//3}: max|V_K| = {np.max(np.abs(u0)):.3f}, ||V_K||_2 = {np.sqrt(np.mean(u0**2)):.4f}")
        print("   t      max|u|   max u_x   1/t      ||u-V_K||_1  ||u||_2   ||u-V_K||_2")
        for (T, um, uxm, d1, n2, d2) in out:
            inv = (1 / T) if T > 0 else float('inf')
            print(f"  {T:6.3f}  {um:7.3f}  {uxm:9.2f}  {inv:7.1f}  {d1:10.4f}  {n2:8.4f}  {d2:9.4f}")
