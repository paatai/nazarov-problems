"""Sanity check (evidence only) of the window inequality used for R1/R3.

Measure: Theorem J of the paper, translated by +1 and dilated by g, so that
    nu = delta_0 + rho(t) dt,  rho(t) = (c_b/g) (t/g - 1)_+^s (g/t + C),
s = beta/2, c_b = sin(pi s)/pi, C = (2-beta)/(2 beta).  The atom 0 has weight w = 1,
the gap to its right is (0, g), and nu has no mass on (-inf, 0).

Checks, for beta in {0.3, 0.5, 0.8} and g in {1/8, 1/16}:
 (1) W(q) = c for q in the support (reflectionlessness and the renormalized field);
 (2) the window identity on Omega = (0, r]:
       int_Omega R_r dnu = w int_Omega q^-b dnu + int_Omega F dnu - c nu(Omega)
     (here L = 0 because nu has no mass on [-1/2, 0));
 (3) the pointwise bound Psi(r) >= w r^-b - (c + C_F) for r in (g, 1/4];
 (4) the R3 inequality w <= K (int_(g,1/2] (g/tau)^b dnu + (|c| + C_F) g^b),
     K = 8^b 3^(1-b)/(1-b).
"""
import mpmath as mp

mp.mp.dps = 15


def setup(beta, g):
    s = mp.mpf(beta) / 2
    cb = mp.sin(mp.pi * s) / mp.pi
    C = (2 - mp.mpf(beta)) / (2 * mp.mpf(beta))
    b = mp.mpf(beta)
    g = mp.mpf(g)

    def rho(t):
        if t <= g:
            return mp.mpf(0)
        return cb / g * (t / g - 1) ** s * (g / t + C)

    def tail(q):
        # int_1^inf [tau^-b - (tau-q)^-b] rho(tau) dtau  (renormalized far part)
        return mp.quad(lambda t: (t ** -b - (t - q) ** -b) * rho(t), [1, 10, 100, mp.inf])

    def W(q):
        # field at q in (g, 1): atom + near part (no renormalization for |tau|<=1) + far part
        val = q ** -b
        val += mp.quad(lambda t: (q - t) ** -b * rho(t), [g, q])
        val -= mp.quad(lambda t: (t - q) ** -b * rho(t), [q, 1])
        val += tail(q)
        return val

    c = -mp.quad(lambda t: t ** -b * rho(t), [g, 1])

    def F(q):
        # far field from |tau| > 1/2, for q in [0, 1/4]
        return -mp.quad(lambda t: (t - q) ** -b * rho(t), [mp.mpf(1) / 2, 1]) + tail(q)

    def Psi(r):
        return mp.quad(lambda t: (t - r) ** -b * rho(t), [r, mp.mpf(1) / 2])

    return dict(b=b, g=g, rho=rho, W=W, c=c, F=F, Psi=Psi)


def run(beta, g):
    S = setup(beta, g)
    b, g, rho, W, c, F, Psi = (S[k] for k in ("b", "g", "rho", "W", "c", "F", "Psi"))
    out = []
    out.append(f"beta={beta}, g={float(g):.5f}: c = W(0) = {mp.nstr(c, 12)}")
    # (1) field on the support
    devs = []
    for q in [g * mp.mpf("1.2"), g * 2, g * 3, mp.mpf("0.3")]:
        devs.append(abs(W(q) - c))
    out.append(f"  (1) max |W(q) - c| over q in {{1.2g, 2g, 3g, 0.3}}: {mp.nstr(max(devs), 3)}")
    # C_F = sup_{[0,1/4]} |F|; F is monotone in q, check on a grid anyway
    Fgrid = [F(mp.mpf(j) / 40) for j in range(0, 11)]
    CF = max(abs(x) for x in Fgrid)
    C1 = c + CF
    out.append(f"  C_F = {mp.nstr(CF, 10)}, c + C_F = {mp.nstr(C1, 10)}")
    # (2) window identity for two values of r
    for r in [g * mp.mpf("1.5"), mp.mpf(1) / 4]:
        lhs = mp.quad(lambda q: rho(q) * mp.quad(lambda t: (t - q) ** -b * rho(t), [r, mp.mpf(1) / 2]), [g, r])
        rhs = mp.quad(lambda q: (q ** -b + F(q) - c) * rho(q), [g, r])
        out.append(f"  (2) r={mp.nstr(r, 5)}: int R_r dnu = {mp.nstr(lhs, 12)}, RHS = {mp.nstr(rhs, 12)}, "
                   f"rel.diff = {mp.nstr(abs(lhs - rhs) / abs(rhs), 3)}")
    # (3) pointwise bound on a grid of r in (g, 1/4]
    worst = None
    for j in range(1, 21):
        r = g + (mp.mpf(1) / 4 - g) * mp.mpf(j) / 20
        lhs = Psi(r)
        rhs = r ** -b - C1
        slack = lhs - rhs
        if worst is None or slack < worst[0]:
            worst = (slack, r, lhs, rhs)
    out.append(f"  (3) min over grid of Psi(r) - (r^-b - c - C_F) = {mp.nstr(worst[0], 6)} at r={mp.nstr(worst[1], 5)} "
               f"(Psi={mp.nstr(worst[2], 6)}, bound={mp.nstr(worst[3], 6)})")
    # (4) R3
    K = mp.mpf(8) ** b * mp.mpf(3) ** (1 - b) / (1 - b)
    I = mp.quad(lambda t: (g / t) ** b * rho(t), [g, mp.mpf(1) / 2])
    r3 = K * (I + (abs(c) + CF) * g ** b)
    out.append(f"  (4) R3: w = 1 <= K*(int (g/tau)^b dnu + (|c|+C_F) g^b) = {mp.nstr(r3, 6)}  [K = {mp.nstr(K, 5)}]")
    return out


if __name__ == "__main__":
    lines = []
    for beta in (0.3, 0.5, 0.8):
        for g in (mp.mpf(1) / 8, mp.mpf(1) / 16):
            res = run(beta, g)
            for line in res:
                print(line, flush=True)
            lines += res
    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
