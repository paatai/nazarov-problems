"""Audit checks of Lemma C0, the pseudo-hyperbolic disc formula, Prop. C, Thm B and Cor. B1 (evidence only).

1. U_nu(z) = -m log|1 - conj(a) z| on the closed disc for nu = m (q - P(a,.)) dsigma (quadrature, mpmath).
2. {|phi_a| <= rho} is the Euclidean disc with the stated centre and radius (boundary sampling).
3. Prop. C: both displayed inequalities on a parameter grid, and the limits (i), (ii).
4. Thm B / Cor. B1 on E = A_delta of the Moebius family (exact log capacities = radii),
   plus the hypothesis s <= eta'/2 of B1 for E = A_delta and the size of the gap (sharpness of eta^{1-c}).
Single-threaded; runtime a few seconds.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def P(b, th):
    return (1 - abs(b) ** 2) / abs(mp.e ** (1j * th) - b) ** 2


def U_nu(z, a, m):
    q = (1 + abs(a)) / (1 - abs(a))
    f = lambda th: m * (q - P(a, th)) * mp.log(abs(z - mp.e ** (1j * th)))
    # split at the argument of z (log singularity when |z| = 1) and at arg a (peak of P)
    pts = sorted({0.0, float(mp.arg(z)) % (2 * mp.pi), float(mp.arg(a)) % (2 * mp.pi), 2 * float(mp.pi)})
    return mp.quad(f, pts) / (2 * mp.pi)


def check_C0():
    rng = np.random.default_rng(1)
    worst = 0.0
    for a in [0.3, 0.7 * np.exp(1j), 0.95 * np.exp(-2j), 0.99]:
        for m in [0.01, 0.3]:
            for _ in range(4):
                r = rng.uniform(0, 1) ** 0.5
                z = r * np.exp(1j * rng.uniform(0, 2 * np.pi))
                for zz in [z, z / abs(z)]:  # interior point and boundary point
                    lhs = U_nu(mp.mpc(zz), mp.mpc(a), m)
                    rhs = -m * mp.log(abs(1 - mp.conj(a) * zz))
                    worst = max(worst, float(abs(lhs - rhs)))
    print(f"[C0] max |U_nu + m log|1-conj(a)z|| over 64 test points (interior and on T): {worst:.2e}")


def check_disc_formula():
    worst = 0.0
    for a in [0.2, 0.6 + 0.3j, 0.999]:
        for rho in [0.01, 0.3, 0.9]:
            c0 = (1 - rho ** 2) * a / (1 - rho ** 2 * abs(a) ** 2)
            R = rho * (1 - abs(a) ** 2) / (1 - rho ** 2 * abs(a) ** 2)
            th = np.linspace(0, 2 * np.pi, 2001)
            z = c0 + R * np.exp(1j * th)
            phi = (z - a) / (1 - np.conj(a) * z)
            worst = max(worst, np.max(np.abs(np.abs(phi) - rho)) / rho)
    print(f"[disc] max relative deviation of |phi_a| from rho on the claimed circle: {worst:.2e}")


def R(rho, A):
    return rho * (1 - A ** 2) / (1 - rho ** 2 * A ** 2)


def check_propC():
    bad = 0
    ntest = 0
    minslack_up, minslack_lo = np.inf, np.inf
    for m in [0.3, 0.1, 1e-2, 1e-3, 1e-4]:
        A = (1 - m) / (1 + m)
        for L in [0.05, 0.5, 1, 3, 10, 50]:
            for c in [0.1, 0.5, 0.9]:
                capE = R(np.exp(-L), A)
                capC = R(np.exp(-c * L), A)
                for g in [c, (c + 1) / 2, 0.99, 1.0]:
                    up = np.exp((g - c) * L) * (4 * m) ** (1 - g) / (1 - np.exp(-2 * c * L))
                    ratio = capC / capE ** g
                    ntest += 1
                    if ratio > up * (1 + 1e-12):
                        bad += 1
                    minslack_up = min(minslack_up, up / ratio)
                lo = (4 * m / (1 + m) ** 2) ** (1 - c) * (1 - np.exp(-2 * L)) ** c
                ratio = capC / capE ** c
                ntest += 1
                if ratio < lo * (1 - 1e-12):
                    bad += 1
                minslack_lo = min(minslack_lo, ratio / lo)
    print(f"[PropC] {ntest} inequality tests, violations: {bad}; min(upper/ratio) = {minslack_up:.4f}, "
          f"min(ratio/lower) = {minslack_lo:.4f}")
    # (i): delta = m (L = 1), m -> 0, gamma < 1
    for g in [0.5, 0.9, 0.99]:
        c = 0.5
        vals = []
        for m in [1e-2, 1e-4, 1e-8, 1e-12]:
            A = (1 - m) / (1 + m)
            vals.append(R(np.exp(-c), A) / R(np.exp(-1), A) ** g)
        print(f"[PropC(i)] c=0.5, gamma={g}: ratio at m=1e-2,1e-4,1e-8,1e-12:", " ".join(f"{v:.3e}" for v in vals))
    # (ii): fixed delta, m -> 0, compare with (4 delta / log(1/capE))^{1-c}
    for delta in [0.1, 1.0, 5.0]:
        c = 0.5
        out = []
        for m in [1e-2, 1e-3, 1e-4, 1e-6]:
            A = (1 - m) / (1 + m)
            L = delta / m
            # log-domain to avoid underflow
            logcapE = -L + np.log(1 - A ** 2) - np.log1p(-np.exp(-2 * L) * A ** 2)
            logcapC = -c * L + np.log(1 - A ** 2) - np.log1p(-np.exp(-2 * c * L) * A ** 2)
            ratio_log = logcapC - c * logcapE
            pred = (1 - c) * np.log(4 * delta / (-logcapE))
            out.append(f"m={m:.0e}: log ratio={ratio_log:.3f}, (1-c)log(4delta/log(1/capE))={pred:.3f}")
        print(f"[PropC(ii)] delta={delta}: " + "; ".join(out))


def check_note_C3ii():
    """NOTE C3(ii) explicit form versus the corrected bound.  L is cancelled analytically in
    log cap A_{c delta} - c log cap E (the naive difference loses ~L*1e-16 to round-off)."""

    def logs(m, d, c):
        om = 4 * m / (1 + m) ** 2
        a2 = 1 - om
        L = d / m
        lr = (1 - c) * np.log(om) - np.log1p(-np.exp(-2 * c * L) * a2) + c * np.log1p(-np.exp(-2 * L) * a2)
        mlcE = L - np.log(om) + np.log1p(-np.exp(-2 * L) * a2)
        note = (1 - c) * (np.log(4 * d) - np.log(mlcE)) - np.log1p(-np.exp(-2 * c * d / m))
        corr = note + (1 - c) * np.log1p((m / d) * np.log((1 + m) ** 2 / (4 * m)))
        return lr, note, corr

    for d in [0.1, 1.0, 5.0]:
        out = []
        for m in [1e-2, 1e-3, 1e-4, 1e-6]:
            lr, note, _ = logs(m, d, 0.5)
            out.append(f"m={m:.0e}: {lr:.5f} vs {note:.5f} {'VIOLATED' if lr > note else 'ok'}")
        print(f"[NOTE C3(ii), exact, c=0.5] delta={d}: log ratio vs log NOTE bound: " + "; ".join(out))
    viol, gap, n = 0, -np.inf, 0
    for m in np.geomspace(1e-8, 0.9, 60):
        for d in np.geomspace(1e-3, 50, 60):
            for c in [0.1, 0.3, 0.5, 0.7, 0.9]:
                lr, _, corr = logs(m, d, c)
                n += 1
                gap = max(gap, lr - corr)
                viol += lr > corr + 1e-12
    print(f"[corrected C3(ii) bound] {n} grid points, violations: {viol}, max(log ratio - log bound) = {gap:.2e}")


def sup_one_minus_wbar_z(c0, Rr, n=721):
    th = np.linspace(0, 2 * np.pi, n, endpoint=False)
    z = c0 + Rr * np.exp(1j * th)
    return np.max(np.abs(1 - np.conj(z)[:, None] * z[None, :]))


def check_thmB():
    viol = 0
    rows = []
    for m in [0.2, 0.05, 0.01, 1e-3]:
        A = (1 - m) / (1 + m)
        eta = 1 - A
        for L in [0.5, 2, 5, 20]:
            for c in [0.25, 0.5, 0.75]:
                rho = np.exp(-L)
                c0 = (1 - rho ** 2) * A / (1 - rho ** 2 * A ** 2)
                Rr = R(rho, A)
                capE = Rr
                capC = R(np.exp(-c * L), A)
                r = c0 + Rr
                sig = sup_one_minus_wbar_z(c0, Rr)
                lowB = (1 - r ** (2 * c)) * sig ** (-c) * capE ** c
                if capC < lowB * (1 - 1e-9):
                    viol += 1
                # B1 hypothesis with the Euclidean centre c0 of E: s = Rr <= eta'/2, eta' = 1 - c0
                etap = 1 - c0
                if Rr <= etap / 2:
                    lowB1 = c / 2 * 3 ** (-c) * etap ** (1 - c) * capE ** c
                    if capC < lowB1 * (1 - 1e-9):
                        viol += 1
                    rows.append((m, L, c, capC / capE ** c / etap ** (1 - c), lowB1 / capE ** c / etap ** (1 - c)))
    print(f"[ThmB/B1] violations on the Moebius family: {viol}")
    print("[B1 sharpness] (m, L, c): actual ratio/eta'^(1-c)  vs  B1 constant (c/2)3^(-c)  [ratio of the two stays bounded]")
    for row in rows:
        if row[1] >= 5:
            print(f"   m={row[0]:.0e} L={row[1]:>4} c={row[2]:.2f}: {row[3]:.4f} vs {row[4]:.4f}")


if __name__ == "__main__":
    check_C0()
    check_disc_formula()
    check_propC()
    check_note_C3ii()
    check_thmB()
