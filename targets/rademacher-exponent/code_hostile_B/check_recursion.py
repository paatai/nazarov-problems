r"""Check of the bookkeeping in constructor_B.md, Sections 3-4 (bounds for K_C, K_S; induction for Theorem B).

Everything is written in the variable L = log(12/x) (x = 12 e^{-L}); n(L) = ceil(B L), B = 2000.
  log K_C = log(1 + X_C (1 + Y)),  X_C = (C_W n^3)^{2n+1},  X_S = (C_W / x^2)^{2n+1},
  Y = (16 n^5)^{2n+1} (C_2 n)^{4n} 4(n+1)/x.
(1) empirical C_5 = sup_{L >= L_*} max(log K_C / (L log L), log K_S / L^2), for several values of the unknown absolute C_W, C_2;
(2) with C_6 = B C_5 / 0.29 and phi(u) = u^3 log u, the two induction inequalities
      C_6 [phi(L) - phi(L - log(1 + 1/(4n)))] >= log K_C,   C_6 [phi(L) - phi(L - log 2)] >= log K_S
    on a grid L in [L_*, 1e6] (exact differences via mpmath), and the margin;
(3) the exact cost of the all-cheap chain x -> psi(x) -> ... down to x_* (the dominant branch of Proposition B3),
    compared with L^3 log L and with L^3.
"""
import math
import mpmath as mp

B = 2000.0
mp.mp.dps = 60


def x_star():
    lo, hi = 1e-12, 1e-2
    f = lambda x: 64 * B * x * math.log(12 / x) - 1
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if f(mid) <= 0 else (lo, mid)
    return lo


def logK(L, n, CW, C2, kind):
    lx = math.log(12.0) - L  # log x
    logY = (2 * n + 1) * math.log(16 * n ** 5) + 4 * n * math.log(C2 * n) + math.log(4 * (n + 1)) - lx
    logX = (2 * n + 1) * (math.log(CW) + 3 * math.log(n)) if kind == "C" else (2 * n + 1) * (math.log(CW) - 2 * lx)
    inner = logX + (logY + math.log1p(math.exp(-logY)))
    return inner + math.log1p(math.exp(-inner))


def nn(L):
    return math.ceil(B * L)


def phi(u):
    u = mp.mpf(u)
    return u ** 3 * mp.log(u)


def main():
    xs = x_star()
    Ls = math.log(12 / xs)
    out = [f"B = {B:.0f}; x_* = {xs:.4e} (64 B x log(12/x) = 1), L_* = log(12/x_*) = {Ls:.4f} (>= 2e = {2*math.e:.4f})"]
    grid = [Ls * (1e6 / Ls) ** (k / 4000) for k in range(4001)]
    for CW, C2 in [(1.0, 1.0), (10.0, 10.0), (1e3, 1e3)]:
        c5C = max(logK(L, nn(L), CW, C2, "C") / (L * math.log(L)) for L in grid)
        c5S = max(logK(L, nn(L), CW, C2, "S") / (L * L) for L in grid)
        C5 = max(c5C, c5S)
        C6 = max(1.0, B * C5 / 0.29)
        worst3 = math.inf
        worst4 = math.inf
        for L in grid[::8]:
            n = nn(L)
            d3 = C6 * (phi(L) - phi(L - mp.log1p(mp.mpf(1) / (4 * n))))
            d4 = C6 * (phi(L) - phi(L - mp.log(2)))
            worst3 = min(worst3, float(d3 / logK(L, n, CW, C2, "C")))
            worst4 = min(worst4, float(d4 / logK(L, n, CW, C2, "S")))
        need = 0.0
        for L in grid[::8]:
            n = nn(L)
            need = max(need, logK(L, n, CW, C2, "C") / float(phi(L) - phi(L - mp.log1p(mp.mpf(1) / (4 * n)))),
                       logK(L, n, CW, C2, "S") / float(phi(L) - phi(L - mp.log(2))))
        out.append(f"C_W={CW:g}, C_2={C2:g}: empirical C_5 = {C5:.4e} (K_C part {c5C:.4e}, K_S part {c5S:.4e}); "
                   f"C_6 = B C_5/0.29 = {C6:.4e}; min over grid of [F(x)-F(psi x)]/log K_C = {worst3:.3f}, "
                   f"[F(x)-F(2x)]/log K_S = {worst4:.1f} (both must be >= 1); smallest C_6 that works on the grid = {need:.4e}")

    CW, C2 = 10.0, 10.0
    Ltop = 80.0
    L = Ltop
    pts = []
    total = 0.0
    steps = 0
    rows = []
    while L > Ls:
        n = nn(L)
        delta = math.log1p(1.0 / (4 * n))
        Lmin_n = (n - 1) / B  # n(L') = n for L' in ((n-1)/B, n/B]
        m = max(1, math.ceil((L - max(Lmin_n, Ls)) / delta))
        base = logK(L, n, CW, C2, "C") - L
        total += m * base + m * L - delta * m * (m - 1) / 2
        steps += m
        L -= m * delta
        rows.append((L, total, steps))
    out.append(f"All-cheap chain (C_W=C_2=10) from L={Ltop:g} down to L_*: {steps} steps, total log-cost {total:.4e}")
    out.append("chain cost from L down to L_*, sampled at the top end of the chain (cost(L) = total - cost below L):")
    for Lq in [25, 30, 40, 50, 60, 70, 80]:
        below = min((r for r in rows if r[0] <= Lq), key=lambda r: abs(r[0] - Lq), default=None)
        if below is None:
            continue
        c = total - below[1]
        out.append(f"  L={below[0]:7.3f}: cost={c:.4e}, cost/(L^3 log L)={c/(below[0]**3*math.log(below[0])):.4e}, "
                   f"cost/L^3={c/below[0]**3:.4e}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
