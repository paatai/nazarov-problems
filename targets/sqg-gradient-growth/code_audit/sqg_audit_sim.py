"""Independent pseudo-spectral solver for critical SQG (audit spot checks; evidence only).

theta_t + u.grad theta + Lambda theta = 0, u = (-d2 Lambda^{-1} theta, d1 Lambda^{-1} theta), [0,2pi)^2.
Lawson (integrating-factor) RK4 with the exact factor exp(-|k| h), 2/3 dealiasing, adaptive dt = CFL dx / max|u|.
R(t) = max_grid |grad theta(t)| / max_grid |grad theta_0|; time reported in turnover units s = M t.

usage: python3 sqg_audit_sim.py rate            (t = 0+ log-rate for the Theorem 3 datum)
       python3 sqg_audit_sim.py run DATUM M N SMAX [CFL]   (DATUM in {thm3, cmt})
"""
import sys
import time
import numpy as np


class SQG:
    def __init__(self, N, visc=1.0):
        self.N = N
        k = np.fft.fftfreq(N, d=1.0 / N)
        self.k1, self.k2 = np.meshgrid(k, k, indexing="ij")
        self.kk = np.sqrt(self.k1**2 + self.k2**2)
        self.inv = np.zeros_like(self.kk)
        self.inv[self.kk > 0] = 1.0 / self.kk[self.kk > 0]
        kmax = N // 3
        self.mask = ((np.abs(self.k1) <= kmax) & (np.abs(self.k2) <= kmax)).astype(float)
        self.visc = visc
        self.dx = 2 * np.pi / N

    def ifft(self, a):
        return np.real(np.fft.ifft2(a))

    def vel(self, th):
        return self.ifft(-1j * self.k2 * self.inv * th), self.ifft(1j * self.k1 * self.inv * th)

    def grad(self, th):
        return self.ifft(1j * self.k1 * th), self.ifft(1j * self.k2 * th)

    def nonlin(self, th):
        u1, u2 = self.vel(th)
        g1, g2 = self.grad(th)
        return -self.mask * np.fft.fft2(u1 * g1 + u2 * g2)

    def step(self, th, h):
        E2 = np.exp(-self.visc * self.kk * h / 2)
        E = E2 * E2
        a = self.nonlin(th)
        b = self.nonlin(E2 * (th + 0.5 * h * a))
        c = self.nonlin(E2 * th + 0.5 * h * b)
        d = self.nonlin(E * th + h * E2 * c)
        return E * th + h / 6 * (E * a + 2 * E2 * (b + c) + d)

    def gradmax(self, th):
        g1, g2 = self.grad(th)
        return np.sqrt((g1**2 + g2**2).max())

    def umax(self, th):
        u1, u2 = self.vel(th)
        return np.sqrt((u1**2 + u2**2).max())


def datum(name, M, N):
    x = 2 * np.pi * np.arange(N) / N
    X1, X2 = np.meshgrid(x, x, indexing="ij")
    if name == "thm3":
        f = lambda s: np.sin(s) + 0.25 * np.cos(2 * s)
        return 0.5 * M * (f(X1) - f(X2))
    if name == "cmt":
        return M / np.sqrt(2) * (np.sin(X1) * np.sin(X2) + np.cos(X2))
    raise ValueError(name)


def rate_check():
    N = 192
    for M in [8, 10, 32 / 3, 12, 16, 32]:
        s = SQG(N)
        th0 = np.fft.fft2(datum("thm3", M, N)) * s.mask
        G0 = s.gradmax(th0)
        vals = []
        for h in [2e-4, 1e-4]:
            th = th0.copy()
            nsub = 20
            for _ in range(nsub):
                th = s.step(th, h / nsub)
            vals.append((np.log(s.gradmax(th)) - np.log(G0)) / h)
        extrap = 2 * vals[1] - vals[0]
        print(f"M = {M:8.4f}: d+/dt log||grad theta||(0) ~ {extrap:+.6f}  (one-sided quotients {vals[0]:+.6f}, {vals[1]:+.6f}); "
              f"formula M/8 - 4/3 = {M/8-4/3:+.6f}")


def run(name, M, N, smax, cfl=0.3):
    s = SQG(N)
    th = np.fft.fft2(datum(name, M, N)) * s.mask
    G0 = s.gradmax(th)
    t, Rmax, smaxR, nstep = 0.0, 1.0, 0.0, 0
    tmax = smax / M
    t0 = time.time()
    log = []
    while t < tmax - 1e-14:
        h = min(cfl * s.dx / max(s.umax(th), 1e-12), tmax - t)
        th = s.step(th, h)
        t += h
        nstep += 1
        R = s.gradmax(th) / G0
        if R > Rmax:
            Rmax, smaxR = R, M * t
        if nstep % 50 == 0:
            log.append((M * t, R))
    spec = np.abs(th)
    tail = spec[(s.kk > 0.8 * N / 3) & (s.mask > 0)].max() / spec.max()
    print(f"{name} M={M} N={N} smax={smax} cfl={cfl}: R_max = {Rmax:.5f} at s = {smaxR:.3f}; steps = {nstep}; "
          f"final tail = {tail:.2e}; wall = {time.time()-t0:.1f}s")
    for sv, R in log[:: max(1, len(log) // 12)]:
        print(f"   s = {sv:7.3f}  R = {R:.5f}")


if __name__ == "__main__":
    if sys.argv[1] == "rate":
        rate_check()
    else:
        name, M, N, smax = sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
        cfl = float(sys.argv[6]) if len(sys.argv) > 6 else 0.3
        run(name, M, N, smax, cfl)
