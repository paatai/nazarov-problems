"""Numerical evidence for the SAT limit formula (claims S1-S4).  Evidence only, not proof.

Quantity tested:  Q_n(g) := ||P_+(psi^n g)||_2^2 = ||phi^n g||_2^2 - sum_{0<=k<n} |(phi^n g)^(k)|^2,
predicted limit   L(g)   := int_{E cap {beta>1}} |g|^2 dm.

Coefficients (phi^n g)^(k), k < n, are computed from samples of phi^n g on |z| = r = 1 - 30/N (N points, FFT).
Every coefficient of phi^n g has modulus <= sup|g|, so the aliasing error of the k-th coefficient is at most
sup|g| * r^(N-k)/(1-r^N) <= 2*exp(-29) for k < n <= N/128, independently of the smoothness of phi on the circle.

Single-threaded (numpy pocketfft), runs in about a minute.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

TWO_PI = 2 * np.pi


def low_coeffs(logphi, n, N, kmax, gfun=None):
    """(phi^n g)^(k) for 0 <= k < kmax, from samples on |z| = 1 - 30/N."""
    r = 1.0 - 30.0 / N
    t = TWO_PI * np.arange(N) / N
    z = r * np.exp(1j * t)
    vals = np.exp(n * logphi(z))
    if gfun is not None:
        vals = vals * gfun(z)
    c = np.fft.fft(vals)[:kmax] / N
    return c / r ** np.arange(kmax)


def Q(logphi, n, N, norm2, gfun=None):
    c = low_coeffs(logphi, n, N, n, gfun)
    return norm2 - np.sum(np.abs(c) ** 2)


def g1(z):
    return 1.0 + z


# ---------------------------------------------------------------- examples
def log_aut(a):
    # phi_a(z) = (a - z)/(1 - a z); beta = Poisson kernel P(a, .); O_> = {cos t > a}
    return lambda z: np.log((a - z) / (1 - a * z))


def log_sing(z):
    # S(z) = exp(-(1+z)/(1-z)); beta(e^{it}) = 1/(2 sin^2(t/2)); O_> = {|t| < pi/2}
    return -(1 + z) / (1 - z)


def H_left(z):
    """Herglotz integral of the indicator of the left half circle {pi/2 <= t <= 3pi/2}."""
    D = np.angle((-1j - z) / (1j - z))
    D = np.where(D < 0, D + TWO_PI, D)
    return D / np.pi - 0.5 - 1j / np.pi * np.log(np.abs((z + 1j) / (z - 1j)))


def log_outer_jump(c):
    # phi_c = exp(-c H_left): |phi| = 1 on V = right half, e^{-c} on the left half; beta = c/(pi cos t) on V
    return lambda z: -c * H_left(z)


class OuterSmooth:
    """phi = exp(-c (w + i w~)), w(t) = dist(t, V)^2 (V = right half circle). beta = c*beta1 on V, bounded."""

    def __init__(self, M=2 ** 16):
        t = TWO_PI * np.arange(M) / M
        tt = np.where(t > np.pi, t - TWO_PI, t)             # t in (-pi, pi]
        d = np.maximum(np.abs(tt) - np.pi / 2, 0.0)          # distance to V = (-pi/2, pi/2)
        self.w = d ** 2
        self.what = np.fft.fft(self.w) / M                   # w^(k), k = 0..M-1 (negative k at the end)
        self.M = M
        k = np.arange(1, M // 2)
        # beta1(t) = -2 sum_{k>=1} k w^(k) e^{ikt} (real part) on V; w is even so w^(k) is real
        self.k = k
        self.tgrid = tt
        b = -2 * np.real(np.fft.ifft(np.concatenate([[0], k * self.what[1:M // 2], np.zeros(M - M // 2)])) * M)
        self.beta1 = b                                       # valid on V (where w = 0 near t)

    def logphi(self, c, N):
        what = self.what
        M = self.M

        def f(z):
            # H(z) = w^(0) + 2 sum_{k>=1} w^(k) z^k ; evaluate on |z| = r via FFT of length N
            K = min(M // 2, N // 2)
            coef = np.zeros(N, dtype=complex)
            coef[0] = what[0].real
            coef[1:K] = 2 * what[1:K]
            r = np.abs(z[0])
            coef[:K] *= r ** np.arange(K)
            Hz = np.fft.ifft(coef) * N
            return -c * Hz
        return f

    def norm2(self, c, n):
        return np.mean(np.exp(-2 * c * n * self.w))

    def predicted(self, c):
        onV = np.abs(self.tgrid) < np.pi / 2
        return np.mean(onV & (c * self.beta1 > 1))

    def max_beta1(self):
        onV = np.abs(self.tgrid) < np.pi / 2
        return self.beta1[onV].max(), self.beta1[onV].min()


def blaschke_beta(zs, t):
    zeta = np.exp(1j * t)[:, None]
    return np.sum((1 - np.abs(zs) ** 2) / np.abs(zeta - zs) ** 2, axis=1)


def log_blaschke(zs):
    def f(z):
        out = np.zeros_like(z)
        for zk in zs:
            out = out + np.log((zk - z) / (1 - np.conj(zk) * z))
        return out
    return f


def main():
    N = 2 ** 21
    ns = [64, 256, 1024, 4096, 16384]
    print("N =", N, " r = 1 - 30/N ; columns: n, Q_n(1), Q_n(1+z)")

    def run(name, logphi, norm1, normg, L1, Lg):
        print(f"\n[{name}]  predicted L(1) = {L1:.5f},  L(1+z) = {Lg:.5f}")
        prev = None
        for n in ns:
            q1 = Q(logphi, n, N, norm1(n))
            qg = Q(logphi, n, N, normg(n), g1)
            line = f"  n={n:6d}  Q(1)={q1:.5f}  Q(1+z)={qg:.5f}  err(1)={q1 - L1:+.2e}"
            if prev is not None:
                # Richardson in n^{-1/2} with ratio 4 in n: L ~ 2*Q(4n) - Q(n)
                line += f"  extrap(1)={2 * q1 - prev:.5f}"
            prev = q1
            print(line)

    for a in [0.3, 0.6, 0.9]:
        ta = np.arccos(a)
        run(f"automorphism a={a}", log_aut(a), lambda n: 1.0, lambda n: 2.0, ta / np.pi, 2 / np.pi * (ta + np.sin(ta)))

    run("singular inner exp(-(1+z)/(1-z))", log_sing, lambda n: 1.0, lambda n: 2.0, 0.5, 1 + 2 / np.pi)

    for c in [1.0, 2.0, 4.0]:
        if c < np.pi:
            t0 = np.arccos(c / np.pi)
            L1 = np.arcsin(c / np.pi) / np.pi
            Lg = 2 / np.pi * ((np.pi / 2 - t0) + (1 - np.sin(t0)))
        else:
            L1, Lg = 0.5, 1 + 2 / np.pi
        run(f"outer with jump, c={c} (beta = c/(pi cos t) on V)", log_outer_jump(c),
            lambda n, c=c: 0.5 + 0.5 * np.exp(-2 * c * n),
            lambda n, c=c: (1 + 2 / np.pi) + (1 - 2 / np.pi) * np.exp(-2 * c * n), L1, Lg)

    # smooth outer: beta bounded on V; SAT predicted iff c*max beta1 < 1
    os_ = OuterSmooth()
    bmax, bmin = os_.max_beta1()
    print(f"\n[smooth outer exp(-c(w+iw~)), w = dist(t,V)^2]  beta1 on V: min {bmin:.4f}, max {bmax:.4f}")
    for c in [0.5 / bmax, 1.5 / bmin, 0.5 * (1 / bmin + 1 / bmax)]:
        L1 = os_.predicted(c)
        print(f"  c={c:.4f}: c*beta1 in [{c * bmin:.3f}, {c * bmax:.3f}], predicted L(1) = {L1:.5f}")
        for n in ns[:4]:
            q1 = Q(os_.logphi(c, N), n, N, os_.norm2(c, n))
            off = os_.norm2(c, n) - 0.5          # mass of |phi|^{2n} off E (tends to 0)
            print(f"    n={n:6d}  Q(1)={q1:.3e}  off-E mass={off:.2e}  Q(1)-off={q1 - off:+.5f}")

    # Blaschke product with two zeros: limit vs m(O_>) and the S3 bound
    zs = np.array([0.7 * np.exp(0.4j), 0.5 * np.exp(2.5j)])
    t = TWO_PI * np.arange(2 ** 20) / 2 ** 20
    mO = np.mean(blaschke_beta(zs, t) > 1)
    a = np.prod(np.abs(zs))
    run(f"Blaschke zeros {np.round(zs, 3)}", log_blaschke(zs), lambda n: 1.0, lambda n: 2.0, mO,
        np.mean((blaschke_beta(zs, t) > 1) * np.abs(1 + np.exp(1j * t)) ** 2))
    print(f"  m(O_>) = {mO:.5f} >= arccos(|phi(0)|)/pi = {np.arccos(a) / np.pi:.5f}")

    # S3 lower bound on random finite Blaschke products
    rng = np.random.default_rng(1)
    t = TWO_PI * np.arange(2 ** 16) / 2 ** 16
    worst = np.inf
    for trial in range(2000):
        d = rng.integers(1, 6)
        zs = np.sqrt(rng.random(d)) * np.exp(TWO_PI * 1j * rng.random(d))
        zs[0] = (0.02 + 0.97 * rng.random()) * np.exp(TWO_PI * 1j * rng.random())
        mO = np.mean(blaschke_beta(zs, t) > 1)
        bound = np.arccos(np.prod(np.abs(zs))) / np.pi
        worst = min(worst, mO - bound)
        if d == 1 and abs(mO - bound) > 2e-4:
            print("  degree-1 mismatch", zs, mO, bound)
    print(f"\n[S3 bound, 2000 random Blaschke products of degree 1..5] min (m(O_>) - arccos|phi(0)|/pi) = {worst:+.2e}"
          " (grid 2^16; >= -2e-4 means no violation)")

    # split test for an automorphism: ||P_-(1_{O>} psi^n)||^2 and ||P_+(1_{T\O>} psi^n)||^2 on the circle itself
    a = 0.6
    Nc = 2 ** 21
    t = TWO_PI * np.arange(Nc) / Nc
    zeta = np.exp(1j * t)
    psi = (a - zeta) / (1 - a * zeta) / zeta
    inO = np.cos(t) > a
    print(f"\n[split test, automorphism a={a}, on the circle, N={Nc}]")
    for n in [64, 256, 1024, 4096]:
        u = psi ** n
        A = np.fft.fft(np.where(inO, u, 0)) / Nc
        B = np.fft.fft(np.where(inO, 0, u)) / Nc
        neg = np.r_[np.zeros(Nc // 2 + 1, bool), np.ones(Nc - Nc // 2 - 1, bool)]
        PmA = np.sum(np.abs(A[neg]) ** 2)
        PpB = np.sum(np.abs(B[~neg]) ** 2)
        print(f"  n={n:5d}  ||P_-(1_O psi^n)||^2={PmA:.2e}  ||P_+(1_(T-O) psi^n)||^2={PpB:.2e}"
              f"  sqrt(n)*sum={np.sqrt(n) * (PmA + PpB):.3f}")


if __name__ == "__main__":
    main()
