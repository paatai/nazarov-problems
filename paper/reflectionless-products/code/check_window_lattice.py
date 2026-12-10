"""Sanity check (evidence only) of the window decomposition on the two-weight lattice
nu = sum_j w_j delta_{jh}, w_j = a (j even), b (j odd), which is k-reflectionless (Prop. B).
The atom 0 has weight w = a; c = W(0) = 0 by symmetry.

For each atom q = m h in (0, 1/4] we check the pointwise decomposition
    W(q) - c = w q^-b + L(q) + S_r(q) - R_r(q) + F(q) = 0,
and for the window Omega = (0, r] the identity (S_r integrates to 0 by antisymmetry)
    sum_{q in Omega} w_q R_r(q) = w sum w_q q^-b + sum w_q L(q) + sum w_q F(q) - c nu(Omega),
then the pointwise bound Psi(r) >= w r^-b - (c + C_F) on a grid of r in (h, 1/4] and R3.
"""
import mpmath as mp

mp.mp.dps = 20


def run(beta, a, b_w, h):
    be = mp.mpf(beta)
    h = mp.mpf(h)
    a = mp.mpf(a)
    b_w = mp.mpf(b_w)
    wt = lambda j: a if j % 2 == 0 else b_w
    half = mp.mpf(1) / 2
    k = lambda x: mp.sign(x) * abs(x) ** -be if x != 0 else mp.mpf(0)
    Jhalf = int(mp.floor(half / h))  # atoms with |jh| <= 1/2 have |j| <= Jhalf

    def F(q):
        # far part, |tau| > 1/2; pair +j and -j (equal weights): w_j[(jh+q)^-b - (jh-q)^-b].
        # The paired series converges like j^(-1-b); sum it exactly with Hurwitz zeta
        # differences: sum_{n>=n0}[(n+x)^-s - (n+y)^-s] = zeta(s, n0+x) - zeta(s, n0+y).
        j0 = Jhalf + 1
        ne = (j0 + 1) // 2  # first n with 2n >= j0
        no = j0 // 2        # first n with 2n+1 >= j0
        s2h = (2 * h) ** -be
        ev = a * s2h * (mp.zeta(be, ne + q / (2 * h)) - mp.zeta(be, ne - q / (2 * h)))
        od = b_w * s2h * (mp.zeta(be, no + (h + q) / (2 * h)) - mp.zeta(be, no + (h - q) / (2 * h)))
        return ev + od

    def L(q):
        return sum(wt(j) * (q - j * h) ** -be for j in range(-Jhalf, 0))

    def S(q, r):
        return sum(wt(j) * k(q - j * h) for j in range(1, Jhalf + 1) if j * h <= r)

    def R(q, r):
        return sum(wt(j) * (j * h - q) ** -be for j in range(1, Jhalf + 1) if r < j * h <= half)

    w = a
    c = mp.mpf(0)
    out = [f"beta={beta}, a={float(a)}, b={float(b_w)}, h={float(h)}"]
    # pointwise decomposition at atoms in (0, 1/4]
    r_max = mp.mpf(1) / 4
    atoms = [m for m in range(1, Jhalf + 1) if m * h <= r_max]
    dev = max(abs(w * (m * h) ** -be + L(m * h) + S(m * h, r_max) - R(m * h, r_max) + F(m * h) - c) for m in atoms)
    out.append(f"  pointwise W(q)-c at atoms of (0,1/4] via decomposition: max dev = {mp.nstr(dev, 3)}")
    # window identity (r = 2.5h and r = 1/4 hold an even number of atoms placed symmetrically by parity, so
    # swapping a and b leaves both sides unchanged there; r = 3.5h breaks this symmetry)
    for r in [h * mp.mpf("2.5"), h * mp.mpf("3.5"), r_max]:
        qs = [m for m in atoms if m * h <= r]
        lhs = sum(wt(m) * R(m * h, r) for m in qs)
        rhs = sum(wt(m) * (w * (m * h) ** -be + L(m * h) + F(m * h) - c) for m in qs)
        out.append(f"  window r={mp.nstr(r, 4)}: sum w_q R_r(q) = {mp.nstr(lhs, 12)}, RHS = {mp.nstr(rhs, 12)}")
    # C_F and the pointwise bound
    CF = max(abs(F(mp.mpf(j) / 40)) for j in range(0, 11))
    C1 = c + CF
    worst = None
    for i in range(1, 200):
        r = h + (r_max - h) * mp.mpf(i) / 200
        Psi = R(r, r)
        slack = Psi - (w * r ** -be - C1)
        if worst is None or slack < worst[0]:
            worst = (slack, r, Psi)
    out.append(f"  C_F = {mp.nstr(CF, 8)}; min Psi(r) - (w r^-b - c - C_F) over grid = {mp.nstr(worst[0], 6)} "
               f"at r = {mp.nstr(worst[1], 5)} (Psi = {mp.nstr(worst[2], 6)})")
    K = mp.mpf(8) ** be * mp.mpf(3) ** (1 - be) / (1 - be)
    I = sum(wt(j) * (h / (j * h)) ** be for j in range(2, Jhalf + 1))
    out.append(f"  R3: w = {float(w)} <= {mp.nstr(K * (I + (abs(c) + CF) * h ** be), 6)}")
    return out


if __name__ == "__main__":
    lines = []
    for beta in (0.3, 0.5, 0.8):
        for (a, b_w) in ((1, 0.3), (0.3, 1)):
            res = run(beta, a, b_w, "0.03")
            for line in res:
                print(line, flush=True)
            lines += res
    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
