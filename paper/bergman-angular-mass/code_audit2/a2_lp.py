"""Auditor 2: independent LP for the linear-moment cap
   M(eps) = max over probability nu on {eps <= |phi| <= pi} with int e^{i phi} dnu = 0
            of min_beta int |cos(phi+beta)| dnu,
restricted (w.l.o.g., by symmetry and concavity) to measures symmetric under phi -> -phi.
Then, for the two threshold claims, a rigorous check in ball arithmetic of the LP measure:
exact min over beta at the breakpoints (the function is a non-negative sinusoid, hence concave,
between breakpoints), and exact balance restored by adding mass at pi or at +-eps.
Also checks Remark 3.1 (four-atom extremal measure) and the Prop. 4(b) measure in Arb."""
import numpy as np
from scipy.optimize import linprog
from flint import arb, ctx

ctx.prec = 128


def lp(eps_deg, step=0.05, bstep=0.05, return_index=False):
    nat = int(round((180 - eps_deg) / step)) + 1
    jj = np.arange(nat)
    phi = np.radians(eps_deg + jj * step)
    beta = np.radians(np.arange(0, 90 + 1e-9, bstep))
    n = len(phi)
    # variables: w_0..w_{n-1} (pair weights), t ; maximize t
    Cmat = 0.5 * (np.abs(np.cos(phi[None, :] + beta[:, None])) + np.abs(np.cos(phi[None, :] - beta[:, None])))
    A_ub = np.hstack([-Cmat, np.ones((len(beta), 1))])
    b_ub = np.zeros(len(beta))
    A_eq = np.vstack([np.concatenate([np.ones(n), [0]]), np.concatenate([np.cos(phi), [0]])])
    b_eq = np.array([1.0, 0.0])
    cost = np.zeros(n + 1)
    cost[-1] = -1
    res = linprog(cost, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                  bounds=[(0, None)] * n + [(None, None)], method="highs")
    w = res.x[:n]
    keep = w > 1e-12
    if return_index:
        return jj[keep], phi[keep], w[keep], -res.fun
    return phi[keep], w[keep], -res.fun


def exact_min(phi, w, prec_deg=None):
    """float: exact min over beta of F(beta) = sum w/2 (|cos(phi+b)|+|cos(phi-b)|) via breakpoints"""
    bps = np.concatenate([np.pi / 2 - phi, phi - np.pi / 2]) % np.pi
    F = lambda b: (0.5 * w[None, :] * (np.abs(np.cos(phi[None, :] + b[:, None])) +
                                         np.abs(np.cos(phi[None, :] - b[:, None])))).sum(1)
    return F(bps).min()


def certify(eps_deg, C, step=0.05, bstep=0.05):
    from fractions import Fraction
    jj, phi, w, tval = lp(eps_deg, step, bstep, return_index=True)
    # rigorous: atom pairs at +-(eps_deg + j*step) degrees EXACTLY (rational degrees, in [eps, 180]),
    # weights = the LP floats (exact dyadics), normalised exactly in arb
    degs = [Fraction(str(eps_deg)) + int(j) * Fraction(str(step)) for j in jj]
    assert all(Fraction(str(eps_deg)) <= d <= 180 for d in degs)
    P = [arb(d.numerator) / d.denominator * arb.pi() / 180 for d in degs]
    W = [arb(float(x)) for x in w]
    S = sum(W)
    W = [x / S for x in W]
    eps = arb(Fraction(str(eps_deg)).numerator) / Fraction(str(eps_deg)).denominator * arb.pi() / 180
    r = sum(x * p.cos() for x, p in zip(W, P))           # balance residual (imaginary part is 0 by symmetry)
    # repair: if r > 0 add mass a=r at pi; if r < 0 add pair mass a=|r|/cos(eps) at +-eps; renormalise by 1+a
    if r > 0:
        a = r
    elif r < 0:
        a = -r / eps.cos()
    else:
        a = abs(r) / eps.cos()  # r contains 0: cover both cases with the larger a
        a = max(abs(r).upper(), (abs(r) / eps.cos()).upper())
        a = arb(0, a)
    # exact min over beta of F at the breakpoints
    half = arb.pi() / 2
    bps = []
    for p in P:
        bps += [half - p, p - half]
    Fmin = None
    for b in bps:
        val = sum(x / 2 * (abs((p + b).cos()) + abs((p - b).cos())) for x, p in zip(W, P))
        Fmin = val if Fmin is None or val < Fmin else Fmin
    # added atoms only increase F (non-negative integrand); renormalisation divides by 1+a
    lower = Fmin.lower() / (1 + abs(a).upper())
    ok = lower > (1 / arb(C)).upper()
    print(f"eps={eps_deg} deg: LP value {tval:.6f} ({len(phi)} atom pairs), float exact-min {exact_min(phi, w):.6f}; "
          f"rigorous: |balance residual| <= {abs(r).upper().str(3)}, min_beta >= {arb(lower).str(8)} "
          f"vs 1/C = {(1 / arb(C)).str(8)} -> M(eps) >= 1/C certified: {ok}")
    return ok


print("== M(eps) by LP (0.05 deg atoms and directions), compare Table 2 ==")
tab2 = {40: 0.6349, 50: 0.6204, 60: 0.5774, 70: 0.4790, 75: 0.3972, 80: 0.2914, 84: 0.1882}
for e in [20, 30, 40, 50, 60, 70, 75, 80, 84]:
    phi, w, t = lp(e)
    em = exact_min(phi, w)
    ub = 2 * np.cos(np.radians(e)) / (1 + np.cos(np.radians(e))) if e < 90 else None
    print(f"eps={e:3d}: LP {t:.5f}  exact-min of LP measure {em:.5f}  Table 2 {tab2.get(e, '2/pi=%.5f' % (2 / np.pi))}"
          f"  upper bound 2c/(1+c) = {ub:.5f}")

print("\n== threshold claims (numerical in the paper) ==")
certify(70.7, "2.135")
certify(83.65, "5.0543")
print("check that the cap is below 1/C just above the Theorem 2 threshold (float LP):")
for e in [83.70, 83.75]:
    phi, w, t = lp(e)
    print(f"  eps={e}: LP {t:.6f} vs 1/5.0543 = {1 / 5.0543:.6f}")

print("\n== Remark 3.1: four-atom measure (ball arithmetic) ==")
for e_deg in ["84", "85", "88"]:
    C = arb("5.0543")
    e = arb(e_deg) * arb.pi() / 180
    c = e.cos()
    m1 = (1 - (2 * C - 1) * c) / (2 * C * (1 - c))
    side = (1 - m1 - 1 / (2 * C)) / 2
    bal = m1 + 2 * side * c - 1 / (2 * C)
    l2 = m1 + 2 * side * c + 1 / (2 * C)
    print(f" eps={e_deg}: m1={m1.str(8)} side={side.str(8)}>=0:{side >= 0} balance={bal.str(3)} "
          f"int|cos|={l2.str(10)} vs 1/C={(1 / C).str(10)}")

print("\n== Prop. 4(b) measure: density 1/pi on three arcs (ball arithmetic, closed forms) ==")
pi = arb.pi()
arcs = [(pi / 6, pi / 2), (5 * pi / 6, 7 * pi / 6), (3 * pi / 2, 11 * pi / 6)]
mass = sum((b - a) / pi for a, b in arcs)
re = sum((b.sin() - a.sin()) / pi for a, b in arcs)
im = sum((-(b.cos()) + a.cos()) / pi for a, b in arcs)
print(" mass", mass.str(10), " int cos", re.str(3), " int sin", im.str(3))
# int |cos(phi+beta)| dnu for several beta, by the closed form of int |cos| over an interval
def int_abs_cos(a, b, n=4000):
    # numerical (float) with fine midpoint rule, as a check of the 2/pi claim
    x = np.linspace(a, b, n + 1)
    m = 0.5 * (x[1:] + x[:-1])
    return np.abs(np.cos(m)).sum() * (b - a) / n
for bt in [0.0, 0.3, 1.0, 2.0]:
    v = sum(int_abs_cos(float(a) + bt, float(b) + bt) for a, b in arcs) / np.pi
    print(f" beta={bt}: int |cos(phi+beta)| dnu = {v:.8f} (2/pi = {2 / np.pi:.8f})")
