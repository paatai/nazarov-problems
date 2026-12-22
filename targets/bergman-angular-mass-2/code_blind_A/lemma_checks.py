"""
Random checks of every elementary inequality used in the proofs (report, sections 1, 2 and 4).
A line "ok" means: no violation in the random sample; the extreme value of the quotient is printed.
"""
import numpy as np

rng = np.random.default_rng(2026)
n = 400_000


def phi(a, z):
    return (z + a) / (1 + np.conj(a) * z)


def report(name, worst, bound, kind="max"):
    ok = worst <= bound * (1 + 1e-9) if kind == "max" else worst >= bound * (1 - 1e-9)
    print(f"{'ok ' if ok else 'BAD'} {name:62s} {kind} = {worst:.6g}   bound {bound:.6g}")


# --- (1.1), (1.2), (1.3)
a = (1 - 10 ** rng.uniform(-8, 0, n)) * np.exp(2j * np.pi * rng.random(n))
z = (1 - 10 ** rng.uniform(-4, 0, n)) * np.exp(2j * np.pi * rng.random(n))
lhs = 1 - np.abs(phi(a, z)) ** 2
rhs = (1 - np.abs(a) ** 2) * (1 - np.abs(z) ** 2) / np.abs(1 + np.conj(a) * z) ** 2
report("(1.1) |lhs-rhs| (absolute; rounding only)", np.abs(lhs - rhs).max(), 1e-10)
q = (1 - np.abs(z) ** 2) / np.abs(1 + np.conj(a) * z) ** 2
K = (1 + np.abs(z)) / (1 - np.abs(z))
report("(1.3) quotient / K", (q / K).max(), 1.0)
report("(1.3) quotient * K", (q * K).min(), 1.0, "min")

# --- Lemma 2: T_a is mapped into A_t, Jacobian bound
t = 0.25 * 10 ** rng.uniform(-6, 0, n)
xa = rng.uniform(0, 1, n) ** 3 * 0.5                     # 1-|a| in (0,1/2)
sw = t * xa * rng.uniform(0.5, 1, n)                     # 1-|w|
psi = rng.uniform(-1, 1, n) * xa                         # arg(w/a)
A = 1 - xa
W = 1 - sw
# |1 - conj(a) w|^2 without cancellation
d2 = (xa + sw - xa * sw) ** 2 + 4 * A * W * np.sin(psi / 2) ** 2
one_minus_z2 = (xa * (2 - xa)) * (sw * (2 - sw)) / d2
report("Lemma 2 (iii): (1-|z|^2)/t", (one_minus_z2 / t).max(), 4.0)
report("Lemma 2 (iii): (1-|z|^2)/t", (one_minus_z2 / t).min(), 1 / 18, "min")
report("Lemma 2 (iii): |phi_a'|/(1-|a|)", (d2 / (xa * (2 - xa)) / xa).max(), 9.0)
report("Lemma 2 (ii): (1-|w|^2)/(t(1-|a|^2))", (sw * (2 - sw) / (t * xa * (2 - xa))).max(), 2.0)
report("Lemma 2 (ii): (1-|w|^2)/(t(1-|a|^2))", (sw * (2 - sw) / (t * xa * (2 - xa))).min(), 0.25, "min")

# --- Lemma 2 as an integral inequality (beta, t, h = indicator of a cap), Monte Carlo in (a, z)
for beta in (-0.6, 0.0, 1.5):
    for tt in (0.25, 0.05):
        # h = 1_{ s0/2 < 1-|w| < s0, |arg w| < th0 }
        for s0, th0 in ((0.2 * tt, 0.3), (0.02 * tt, 0.01)):
            prim = [(1 - (1 - s) ** 2) ** (beta + 1) / (2 * (beta + 1)) for s in (s0 / 2, s0)]
            left = 2 * th0 * (prim[1] - prim[0])               # int of (1-|w|^2)^beta over the cap
            m = 2_000_000
            # sample a near the cap: 1-|a| = x log-uniform, arg a uniform in a window (a missed part of the
            # a-domain only makes the right side smaller, i.e. the test stricter)
            lx = rng.uniform(np.log(s0 / 2 / (4 * tt) / 10), np.log(1.0), m)
            x = np.exp(lx)
            win = np.minimum(np.pi, th0 + 40 * x)
            arg = rng.uniform(-1, 1, m) * win
            aa = (1 - x) * np.exp(1j * arg)
            u = rng.uniform(tt / 18, min(4 * tt, 1.0), m)      # 1-|z|^2
            zz = np.sqrt(1 - u) * np.exp(2j * np.pi * rng.random(m))
            w1 = phi(aa, zz)
            h = (np.abs(np.angle(w1)) < th0)
            omw = (1 - np.abs(aa) ** 2) * u / np.abs(1 + np.conj(aa) * zz) ** 2
            r = 1 - np.sqrt(1 - omw)
            h = h & (r > s0 / 2) & (r < s0)
            dens = (1 - np.abs(aa) ** 2) ** beta * h * x * (1 - x) * 2 * win * (np.log(1.0) - np.log(s0 / 2 / (4 * tt) / 10))
            right = dens.mean() * (min(4 * tt, 1.0) - tt / 18) * np.pi
            C1 = 81 * 4 ** abs(beta) / np.log(2)
            report(f"Lemma 2: LHS/(C1 t^beta RHS), beta={beta}, t={tt}, s0={s0:.3g}",
                   left / (C1 * tt ** beta * right), 1.0)

# --- Lemma 3: |1-re^{i th}| >= c (1-r+|th|), c = 1/(2(1+pi))
r = 1 - 10 ** rng.uniform(-9, 0, n)
th = np.pi * 10 ** rng.uniform(-9, 0, n)
v = np.sqrt((1 - r) ** 2 + 4 * r * np.sin(th / 2) ** 2) / (1 - r + th)
report("Lemma 3: |1-re^{i th}|/(1-r+|th|)", v.min(), 1 / (2 * (1 + np.pi)), "min")

# --- Section 4: (4.1)-(4.4) and the inequalities of Steps 2, 3
worst41, worst42, w43, w44, wx, wlow = 0, 0, 0, 0, 0, np.inf
for eps in (0.05, 0.3, 1.0, np.pi / 2, 2.0, 3.0):
    al = 2 - 2 * eps / np.pi
    c0 = 8 ** (-1 / al)
    for omr in (0.3, 1e-2, 1e-4, 1e-7):
        rr = 1 - omr
        # log-type sampling of the disc near z=1 plus uniform sampling
        x = np.concatenate([10 ** rng.uniform(-14, 0, n), rng.random(n)])
        th = np.concatenate([10 ** rng.uniform(-8, np.log10(np.pi), n), np.pi * rng.random(n)])
        rho = 1 - x
        zz = rho * np.exp(1j * th)
        one = (omr + rr * x) + rr * rho * (2 * np.sin(th / 2) ** 2 - 1j * np.sin(th))   # 1-rz
        plus = 2 - one
        w = plus / one
        f = 1 - w ** al
        S = np.abs(np.angle(f)) < eps
        num = (omr * (2 - omr) + rr ** 2 * x * (2 - x))                                  # 1-r^2|z|^2
        # pi/2-|arg w| = arcsin(num/(|1-rz||1+rz|))
        gap = np.arcsin(np.minimum(num / (np.abs(one) * np.abs(plus)), 1))
        gap = np.where(w.real / np.abs(w) >= 0, gap, np.nan)
        lhs41 = np.pi / 2 - np.abs(np.angle(w))
        lhs41 = np.where(np.abs(lhs41) < 1e-6, gap, lhs41)
        if S.any():
            worst41 = max(worst41, np.nanmax((lhs41 * np.abs(w) ** al)[S]))
            worst42 = max(worst42, (num / (np.abs(one) ** (1 + al) * np.abs(plus) ** (1 - al)))[S].max())
        lam = omr + th
        w43 = max(w43, (np.abs(one) / (lam + x)).max())
        D = np.abs(one) < c0
        if D.any():
            w44 = max(w44, (lam / np.abs(one))[D].max())
            wlow = min(wlow, (np.abs(f) / np.abs(w) ** al)[D].min())
            SD = S & D
            if SD.any():
                wx = max(wx, (x / lam ** (1 + al))[SD].max())
report("(4.1): (pi/2-|arg w|)|w|^alpha on f_r^{-1}(Sigma)", worst41, np.pi / 2)
report("(4.2): (1-r^2|z|^2)/(|1-rz|^{1+al}|1+rz|^{1-al})", worst42, np.pi / 2)
report("(4.3): |1-rz|/(lambda+x)", w43, 1.0)
report("(4.4): lambda/|1-rz| on Delta_r", w44, 3.0)
report("Step 3: x/lambda^{1+alpha}", wx, 32.0)
report("Step 2: |f_r|/|w|^alpha on Delta_r", wlow, 7 / 8, "min")
