"""Explicit two-point trees for T2(i) (evidence; the proof is the exact recursion in blind_reconstruction.md).

Obstacle O(x,y) = |x| - Lam*y.  A move at state (x,y) with parameters (a,b) sends it to
(x+a, sqrt(a^2+(y+b)^2)) or (x-a, sqrt(a^2+(y-b)^2)), probability 1/2 each (condition (29)).
One cycle started at (0,Y):
  1. a = tau*Y, b = 0                        -> (+-tau*Y, c*Y),  c = sqrt(1+tau^2)
  2. k doublings a = 0, b = y               -> (x, 2y) [continue] or (x, 0) [leaf]
  3. at (x, 2^k c Y): a = x, b = -2^k c Y    -> (2x, |x|) [leaf] or (0, Y') [next cycle]
After N cycles the remaining states (0, Y) are leaves.  Claimed value: Y*T_N with
T_0 = -Lam, T_N = alpha + rho*T_{N-1}, alpha = tau(1 - 2^{-k-1} Lam), rho = sqrt(1+tau^2+tau^2 4^{-k-1}).
"""
import math


def O(x, y, Lam):
    return abs(x) - Lam * y


def move(state, a, b):
    x, y = state
    return (x + a, math.hypot(a, y + b)), (x - a, math.hypot(a, y - b))


def leaves(Y, N, tau, k):
    """Return list of (prob, x, y) leaves of the depth-N-cycle tree started at (0, Y), by direct simulation."""
    out = []
    frontier = [(1.0, (0.0, Y))]
    for _ in range(N):
        new_frontier = []
        for p, (x0, y0) in frontier:
            assert x0 == 0.0
            for st in move((x0, y0), tau * y0, 0.0):            # step 1 (both children)
                q = p / 2
                cur = st
                for _ in range(k):                              # step 2: doublings
                    up, down = move(cur, 0.0, cur[1])
                    out.append((q / 2, down[0], down[1]))       # leaf (x, 0)
                    q, cur = q / 2, up
                x, y = cur
                plus, minus = move(cur, x, -y)                  # step 3
                out.append((q / 2, plus[0], plus[1]))           # leaf (2x, |x|)
                new_frontier.append((q / 2, (0.0, minus[1]) if abs(minus[0]) < 1e-300 else minus))
        frontier = new_frontier
    out.extend((p, x, y) for p, (x, y) in frontier)
    return out


def T_rec(N, tau, k, Lam):
    alpha = tau * (1 - 2.0 ** (-k - 1) * Lam)
    rho = math.sqrt(1 + tau ** 2 + tau ** 2 * 4.0 ** (-k - 1))
    T = -Lam
    for _ in range(N):
        T = alpha + rho * T
    return T, alpha, rho


if __name__ == "__main__":
    Lam = math.pi / 2
    print("cross-check direct enumeration vs recursion (Lam = pi/2):")
    for tau, k, N in [(0.5, 3, 1), (0.5, 3, 3), (0.3, 5, 4), (1 / (2 * Lam), 2, 5)]:
        L = leaves(1.0, N, tau, k)
        val = sum(p * O(x, y, Lam) for p, x, y in L)
        tot = sum(p for p, _, _ in L)
        T, alpha, rho = T_rec(N, tau, k, Lam)
        print(f"  tau={tau:.4f} k={k} N={N}: leaves={len(L)} total prob={tot:.15f} direct={val:.12f} recursion={T:.12f}")
    for Lam in [math.pi / 2, 5.0, 50.0]:
        tau = 1 / (2 * Lam)
        k = max(0, math.ceil(math.log2(Lam)) + 1)
        T0, alpha, rho = T_rec(0, tau, k, Lam)
        thr = alpha / (rho - 1)
        vals = [T_rec(N, tau, k, Lam)[0] for N in (0, 10, 100, 1000, 5000)]
        print(f"Lam={Lam:.4f}: tau={tau:.4f}, k={k}, alpha/(rho-1)={thr:.4f} > Lam: {thr > Lam};"
              f" T_N for N=0,10,100,1000,5000: " + ", ".join(f"{v:.4g}" for v in vals))
