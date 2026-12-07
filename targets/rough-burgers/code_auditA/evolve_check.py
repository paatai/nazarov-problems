"""Evolve truncations V_K of V under (B) u_t + u u_x + Lambda u = 0 on T = R/Z (pseudo-spectral, 2/3 dealiasing,
exact integrating factor for Lambda, RK4).  Checks: mean-zero smooth solutions obey u_x <= 1/t and hence
max|u(t)| <= 1/(2t) uniformly in K, while max|V_K| ~ (2/pi) log K; and u(t) leaves V_K in L^2.
Run: OMP_NUM_THREADS=1 python3 evolve_check.py"""
import numpy as np

n = 8192
x = np.arange(n) / n
k = np.fft.fftfreq(n, 1.0 / n)
lam = 2 * np.pi * np.abs(k)
dealias = np.abs(k) < n / 3


def VK(K):
    m = np.arange(1, K + 1)
    O = np.cumsum(1.0 / (2 * m - 1))
    c = 8 / np.pi ** 2 * O / m
    uh = np.zeros(n, complex)
    uh[1:K + 1] = c / 2j
    uh[-K:] = np.conj(uh[1:K + 1][::-1])
    return np.real(np.fft.ifft(uh * n))


def N(uh):
    u = np.real(np.fft.ifft(uh))
    return -1j * np.pi * k * np.fft.fft(u * u) * dealias  # -(u^2/2)_x


def run(K, times):
    u0 = VK(K)
    uh = np.fft.fft(u0)
    t, out = 0.0, []
    for T in times:
        while t < T - 1e-14:
            umax = np.max(np.abs(np.real(np.fft.ifft(uh))))
            dt = min(0.25 / (n * max(umax, 1.0)), T - t)
            E = np.exp(-lam * dt / 2)
            a = N(uh)
            b = N(E * (uh + dt / 2 * a))
            c = N(E * uh + dt / 2 * b)
            d = N(E * E * uh + dt * E * c)
            uh = E * E * uh + dt / 6 * (E * E * a + 2 * E * (b + c) + d)
            t += dt
        u = np.real(np.fft.ifft(uh))
        ux = np.real(np.fft.ifft(2j * np.pi * k * uh))
        out.append((T, np.max(np.abs(u)), 1 / (2 * T), np.max(ux) * T, np.sqrt(np.mean((u - u0) ** 2)), np.sqrt(np.mean(u ** 2))))
    return np.max(np.abs(u0)), out


if __name__ == "__main__":
    times = [0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
    for K in (256, 1024, 2700):
        m0, out = run(K, times)
        print(f"K={K}: max|V_K|={m0:.4f}, ||V_K||_2={np.sqrt(np.mean(VK(K) ** 2)):.4f}")
        for T, um, bound, txmax, dist, l2 in out:
            print(f"  t={T:5.2f}  max|u|={um:.4f}  1/(2t)={bound:.4f}  t*max u_x={txmax:.4f}  ||u-V_K||_2={dist:.4f}  ||u||_2={l2:.4f}")
