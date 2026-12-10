"""Monte Carlo check of R2's last inequality E_{r0}[theta(A_s)] <= C1 + C2 r0/sqrt(s),
with the constants of blind_reconstruction_D.md: C1 = 1 + 2 sqrt(3 pi), C2 = sqrt(pi).

The planar SDE dX = grad H(X) dt + sqrt(2) dB is simulated by Euler-Maruyama (bounded
Lipschitz drift, so the planar scheme is safe near 0), A_s = int_0^s |X|^{-2} du by the
left-point rule. theta(a) = sum_l exp(-l^2 a). Evidence only.
"""
import numpy as np

R1 = 2 ** -0.5


def Hprime(r, g):
    out = np.zeros_like(r)
    m = (r >= R1) & (r < 1)
    out[m] = -g * (r[m] ** 2 - 0.5) / (2 * r[m])
    m = r >= 1
    out[m] = -g / (4 * r[m])
    return out


def theta(a):
    a = np.asarray(a, dtype=float)
    l = np.arange(1, 400)[:, None]
    small = a < 1e-3
    out = 1 + 2 * np.exp(-(l ** 2) * a[None, :]).sum(0)
    # Poisson summation for tiny a: theta(a) = sqrt(pi/a) sum_k exp(-pi^2 k^2/a)
    out[small] = np.sqrt(np.pi / a[small])
    return out


def run(g, r0, s, n=20000, dt=2e-4, seed=0):
    rng = np.random.default_rng(seed)
    x = np.zeros((n, 2))
    x[:, 0] = r0
    A = np.zeros(n)
    steps = int(round(s / dt))
    for _ in range(steps):
        r = np.hypot(x[:, 0], x[:, 1])
        A += dt / r ** 2
        hp = Hprime(r, g) / r
        x += (hp[:, None] * x) * dt + np.sqrt(2 * dt) * rng.standard_normal((n, 2))
    th = theta(A)
    return th.mean(), th.std() / np.sqrt(n)


if __name__ == "__main__":
    C1 = 1 + 2 * np.sqrt(3 * np.pi)
    C2 = np.sqrt(np.pi)
    print(f"C1={C1:.4f} C2={C2:.4f}")
    print(" gamma    r0     s   E[theta(A_s)]  (+-se)   bound   ratio")
    for g in (100.0, 1000.0):
        for s in (0.25, 1.0):
            for r0 in (0.3, R1, 1.0, 2.0, 5.0, 10.0, 30.0):
                m, se = run(g, r0, s)
                b = C1 + C2 * r0 / np.sqrt(s)
                print(f"{g:6.0f} {r0:6.3f} {s:5.2f} {m:12.4f} {se:9.4f} {b:8.3f} {m / b:7.4f}", flush=True)
