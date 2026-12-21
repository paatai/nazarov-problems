"""Round 3.2: numerical check of Remark 8.9(4) of revision 3.2 (evidence only).

For L in {2,3,4}, p in {1,2,3} (N = 2^p) and decreasing s, build the set K of Remark 8.9(4)
with eps_m = s^(1+(m-2)/(L-1)) (2 <= m <= L) and eta = s*eps_L.  These satisfy the conditions
of the remark: eta << eps_L, eps_m' << eps_m and eps_m^2 << eps_m' for m < m', eps_2 << 1.
All these ratios are powers of s^(1/(L-1)), which runs through 1e-5, 1e-10, 1e-20, 1e-30: the
implied constants of the remark grow quickly with N and L, so small scales are needed (the blind
check uses theta <= 3^(-4 L^2 N)).  Node data are computed with mpmath at 320 digits.
The sequence is
    a_L v_0..a_L v_{N-1}, ..., a_2 v_0..a_2 v_{N-1}, 0, r_1 v_0..r_1 v_{N-1}, ..., r_L v_0..r_L v_{N-2}
and x = r_L v_{N-1}.  For every step i >= 1 we compute the ratio in (1.1),
    |P_i(x_i)| / max_K |P_i|,   P_i(z) = prod_{j<i} (z - x_j).
max_K is taken over the boundary circles of the discs (maximum principle), sampled at M
equally spaced points.  |P(c + rho e^{i theta})|^2 is a real trigonometric polynomial of degree
d = i, so by Bernstein's inequality the true maximum is at most the sampled maximum times
(1 - pi^2 d^2 / (2 M^2))^(-1/2); we apply this factor, so the printed ratios are lower bounds up
to rounding.  Differences c - x_j between disc centres and nodes are computed with mpmath.

Expected (Remark 8.9(4)): the minimal ratio tends to T = prod_{j=1}^{L-2} (1 - 3^(-jN)) as s -> 0
(T = 1 for L = 2), and for L >= 3 the binding step is a_2 v_0, where the value of P at z = 0
gives the upper bound prod_{l>2} (1 - (a_2/a_l)^N) < T for the ratio (sharpness for the family).
"""
import sys
import numpy as np
from mpmath import mp, mpf, mpc, exp, pi, log, fabs

mp.dps = 320
M = 1 << 15
EXPONENTS = (5, 10, 20, 30)


def bitrev_points(p):
    N = 1 << p
    pts = []
    for t in range(N):
        th = sum(mpf((t >> l) & 1) / 2 ** (l + 1) for l in range(p))
        pts.append(exp(2j * pi * th))
    return pts


def run(L, p, e):
    """s = 10^(-e (L-1)), so that s^(1/(L-1)) = 10^(-e)."""
    N = 1 << p
    v = bitrev_points(p)
    s = mpf(10) ** (-e * (L - 1))
    r = {m: mpf(3) ** (m - L) for m in range(1, L + 1)}
    eps = {m: s ** (1 + mpf(m - 2) / (L - 1)) for m in range(2, L + 1)}
    eta = s * eps[L]
    a = {m: r[m] * (1 + eps[m]) for m in range(2, L + 1)}

    seq = []
    for m in range(L, 1, -1):
        for t in range(N):
            seq.append((f"a_{m}v_{t}", a[m] * v[t]))
    seq.append(("0", mpc(0)))
    for m in range(1, L + 1):
        for t in range(N):
            seq.append((f"r_{m}v_{t}", r[m] * v[t]))
    xlab, xpt = seq[-1]
    nodes = seq[:-1]
    n = len(nodes)
    k = (L - 1) * N
    assert nodes[k][0] == "0" and xlab == f"r_{L}v_{N-1}"
    tail = [z for _, z in nodes[k:]] + [xpt]
    stack = [mpc(0)] + [r[m] * v[t] for m in range(1, L + 1) for t in range(N)]
    assert len(tail) == len(stack) and max(fabs(u - w) for u, w in zip(tail, stack)) < mpf(10) ** -40

    discs = [("D(0,eta)", mpc(0), eta)]
    discs += [(f"D(r_1v_{t},eta)", r[1] * v[t], eta) for t in range(N)]
    discs += [(f"B_{m},{t}", r[m] * (1 + eps[m] / 2) * v[t], r[m] * eps[m] / 2)
              for m in range(2, L + 1) for t in range(N)]
    gap = min(fabs(c1 - c2) - r1 - r2 for i, (_, c1, r1) in enumerate(discs)
              for (_, c2, r2) in discs[i + 1:])
    assert gap > 0
    for _, z in nodes + [(xlab, xpt)]:
        assert any(fabs(z - c) <= rho * (1 + mpf(10) ** -30) for _, c, rho in discs)

    theta = 2 * np.pi * np.arange(M) / M
    unit = np.exp(1j * theta)
    maxlog = np.full(n, -np.inf)
    for _, c, rho in discs:
        D = np.array([complex(c - z) for _, z in nodes])
        U = complex(rho) * unit
        with np.errstate(divide="ignore"):
            lg = np.log(np.abs(D[:, None] + U[None, :]))
        S = np.cumsum(lg, axis=0)
        maxlog = np.maximum(maxlog, S.max(axis=1))
    ratios = []
    for i in range(1, n):
        Vi = sum(log(fabs(nodes[i][1] - nodes[j][1])) for j in range(i))
        bern = -0.5 * np.log1p(-(np.pi * i) ** 2 / (2.0 * M * M))
        ratios.append((float(exp(Vi - (maxlog[i - 1] + bern))), nodes[i][0]))
    T = 1.0
    for j in range(1, L - 1):
        T *= 1 - 3.0 ** (-j * N)
    rmin, lab = min(ratios)
    out = dict(T=T, rmin=rmin, lab=lab, gap=float(gap), eps2=float(eps[2]), epsL=float(eps[L]),
               eta=float(eta), nsteps=n - 1,
               r_last_r2=dict((l2, rr) for rr, l2 in ratios).get(f"r_2v_{N-1}"))
    if L >= 3:
        out["r_a2v0"] = dict((l2, rr) for rr, l2 in ratios)["a_2v_0"]
        ub = mpf(1)
        Tmp = mpf(1)
        for l in range(3, L + 1):
            ub *= 1 - (a[2] / a[l]) ** N
            Tmp *= 1 - mpf(3) ** (-(l - 2) * N)
        out["ub_a2v0"] = float(ub)
        out["T_minus_ub"] = float(Tmp - ub)
    return out


def main():
    ok = True
    print(f"M = {M} samples per circle; ratios are certified lower bounds up to rounding")
    for L in (2, 3, 4):
        for p in (1, 2, 3):
            for e in EXPONENTS:
                o = run(L, p, e)
                line = (f"L={L} N={1 << p} s^(1/(L-1))=1e-{e:02d} eps_2={o['eps2']:.0e} "
                        f"eps_L={o['epsL']:.0e} eta={o['eta']:.0e} T={o['T']:.10f} "
                        f"min ratio={o['rmin']:.10f} at {o['lab']}")
                if L >= 3:
                    line += f"; ratio(r_2v_{(1 << p) - 1})={o['r_last_r2']:.3e}"
                    line += (f"; ratio(a_2v_0)={o['r_a2v0']:.10f} <= bound from z=0 "
                             f"{o['ub_a2v0']:.10f} = T - {o['T_minus_ub']:.1e}")
                    ok &= o["r_a2v0"] <= o["ub_a2v0"] * (1 + 1e-12) and o["T_minus_ub"] > 0
                print(line)
                ok &= o["rmin"] <= 1 + 1e-12
                if e == EXPONENTS[-1]:
                    ok &= o["rmin"] >= o["T"] - 1e-5
                    if L >= 3:
                        ok &= o["lab"] == "a_2v_0"
            sys.stdout.flush()
    print("RESULT check_remark89_4:", "PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
