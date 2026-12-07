"""Pairing constants for the profile designs (blind reconstruction A).

A profile is a pair (U, V) of 1-periodic functions, constant on the eighths [i/8,(i+1)/8).
lambda_S = <S u, v> per unit length is ||V||_2^2 when V = S U (Haar design only).
lambda_H = <H_per U, V>_{L^2(0,1)}, H_per = periodic Hilbert transform (multiplier -i sgn k),
computed exactly: <H U, V> = sum_{r=1}^{8} c_r * trigamma(r/8)/64.
Cross-check: direct real-space value of <H f, g> on [0,1) with f = U(x/P) 1_[0,1), g = V(x/P) 1_[0,1).
"""
import mpmath as mp

mp.mp.dps = 30

DESIGNS = {
    "haar":        ([1, -1, 0, 0, 0, 0, 0, 0], [0, 0, 1, -1, 0, 0, 0, 0]),
    "interleaved": ([1, 0, -1, 0, 0, 0, 0, 0], [0, 1, 0, -1, 0, 0, 0, 0]),
}


def lambda_H_exact(u, v):
    w = mp.exp(-2j * mp.pi / 8)
    tot = mp.mpf(0)
    for r in range(1, 9):
        A = sum(u[i] * w ** (r * i) for i in range(8))
        B = sum(v[i] * w ** (r * i) for i in range(8))
        c = abs(1 - w ** r) ** 2 * mp.im(A * mp.conj(B)) / (2 * mp.pi ** 2)
        tot += c * mp.psi(1, mp.mpf(r) / 8) / 64
    return tot


def G(t):
    t = mp.mpf(t)
    return mp.mpf(0) if t == 0 else t * mp.log(abs(t)) - t


def rect(a, b, c, d):
    """int_{x in [c,d]} int_{y in [a,b]} dy dx / (x - y)  (absolutely convergent if rectangles touch only at edges)."""
    return (G(d - a) - G(c - a)) - (G(d - b) - G(c - b))


def direct_pairing(u, v, N):
    """<H f, g> = (1/pi) int int f(y) g(x)/(x-y), f = U(x N) on [0,1), period P = 1/N; uses translation invariance."""
    P = mp.mpf(1) / N
    h = P / 8
    # pieces of one period: (offset, value)
    U = [(i * h, u[i]) for i in range(8) if u[i] != 0]
    V = [(i * h, v[i]) for i in range(8) if v[i] != 0]
    # c_m = interaction of period a (f) with period a+m (g); total = sum_{|m|<N} (N-|m|) c_m
    tot = mp.mpf(0)
    for m in range(-(N - 1), N):
        cm = mp.mpf(0)
        for (oy, uy) in U:
            for (ox, vx) in V:
                cm += uy * vx * rect(oy, oy + h, m * P + ox, m * P + ox + h)
        tot += (N - abs(m)) * cm
    return tot / mp.pi


if __name__ == "__main__":
    for name, (u, v) in DESIGNS.items():
        lam = lambda_H_exact(u, v)
        lamS = sum(x * x for x in v) / 8
        print(f"{name:12s}  ||V||^2 = {lamS}   lambda_H(exact) = {mp.nstr(lam, 12)}")
        for N in (8, 32, 128):
            d = direct_pairing(u, v, N)
            print(f"   direct <H f,g> with period 1/{N}: {mp.nstr(d, 12)}   diff*N = {mp.nstr((d - lam) * N, 6)}")
