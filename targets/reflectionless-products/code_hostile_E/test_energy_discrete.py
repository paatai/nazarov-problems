"""Hostile audit E: sign conventions of Theorem MP on an explicit reflectionless configuration.

Configuration: the 3-periodic measure of Theorem C of the paper,
    nu = sum_m ( a delta_{3m} + b delta_{3m+1+delta} + b delta_{3m+2-delta} ),
with a = -A_2(delta), b = A_1(delta).  Hurwitz zeta values from mpmath (independent of code_E).

With F(x) = sum_sigma c_sigma Phi_3(x - q_sigma) (paper, lem:periodic), W_nu - c = F at admissible
points, F = 0 at the atoms.  A periodic antiderivative of Phi_P is
    Psi_P(y) = P^(1-beta)/(1-beta) * [zeta(beta-1, y/P) + zeta(beta-1, 1-y/P)],  y in (0,P),
so V_0 = sum_sigma c_sigma Psi_3(. - q_sigma) (+const), and for the interval I the exterior potential is
    G(x) = V_0(x) - U^i(x),   U^i(x) = sum_{tau in I} w_tau |x - tau|^(1-beta)/(1-beta).
The functional of constructor_E Step 3 is
    Phi(mu) = -1/(2(1-beta)) iint |x-y|^(1-beta) dmu dmu - int G dmu.
Checks:
  (1) the configuration is reflectionless (F = 0 at the atoms);
  (2) G is concave on I (second differences, and comparison with -beta sum_{tau not in I} w |x-tau|^(-1-beta));
  (3) the gradient of Phi in the positions of the atoms of I vanishes, the Hessian is positive definite;
  (4) random order-preserving moves (including collisions) never lower Phi; convexity along the path;
  (5) splitting an atom lowers Phi like -w^2 2^(1-beta) eps^(1-beta) / (4(1-beta));
  (6) V_0 has a strict cusp minimum at each atom (Lemma 3.1), so the Frostman inequality fails for atomic nu_I.

delta = 0.25 makes every atom position dyadic, hence exact in binary: for beta near 1 the cusp |y|^(1-beta)
turns a 1e-16 mismatch between the cusps of V_0 and of U^i into an O(1e-3) error of G at the atoms
(this is what produced spurious negative second differences and inflated Hessian entries with delta = 0.2).
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
rng = np.random.default_rng(20261210)


def setup(beta, delta, P=3.0):
    z = lambda s, a: mp.zeta(s, a)
    A1 = 3 ** (-beta) * (z(beta, (1 + delta) / 3) - z(beta, (2 - delta) / 3))
    A2 = 3 ** (-beta) * (z(beta, (2 + 2 * delta) / 3) - z(beta, (1 - 2 * delta) / 3))
    a, b = -A2, A1
    q = [mp.mpf(0), mp.mpf(1 + delta), mp.mpf(2 - delta)]
    c = [a, b, b]
    return q, c, P


def Phi_P(beta, y, P):
    y0 = mp.mpf(y) - P * mp.floor(mp.mpf(y) / P)
    if y0 == 0:
        return mp.mpf(0)
    return P ** (-beta) * (mp.zeta(beta, y0 / P) - mp.zeta(beta, 1 - y0 / P))


def Psi_P(beta, y, P):
    y0 = mp.mpf(y) - P * mp.floor(mp.mpf(y) / P)
    if y0 == 0:
        return P ** (1 - beta) / (1 - beta) * 2 * mp.zeta(beta - 1, 1)
    return P ** (1 - beta) / (1 - beta) * (mp.zeta(beta - 1, y0 / P) + mp.zeta(beta - 1, 1 - y0 / P))


def lattice_sum(beta, y, P, p):
    """sum_{m in Z} |y - P m|^(-p) for y not in P Z."""
    y0 = mp.mpf(y) - P * mp.floor(mp.mpf(y) / P)
    return P ** (-p) * (mp.zeta(p, y0 / P) + mp.zeta(p, 1 - y0 / P))


def run(beta, delta=0.25, I=(-0.4, 5.6)):
    q, c, P = setup(beta, delta)
    print(f"\n=== beta={beta}, delta={delta}, a={float(c[0]):.6f}, b={float(c[1]):.6f}, I={I} ===")
    F = lambda x: sum(cs * Phi_P(beta, x - qs, P) for cs, qs in zip(c, q))
    V0 = lambda x: sum(cs * Psi_P(beta, x - qs, P) for cs, qs in zip(c, q))
    # (1) reflectionless
    print("(1) F at atoms q_sigma:", [float(F(qs)) for qs in q])
    # atoms in I
    atoms = []
    for m in range(-3, 4):
        for cs, qs in zip(c, q):
            t = qs + P * m
            if I[0] < t < I[1]:
                assert mp.mpf(float(t)) == t, "atom positions must be exact in binary"
                atoms.append((float(t), cs))
    atoms.sort()
    X0 = np.array([t for t, _ in atoms])
    Wt = [w for _, w in atoms]
    w = np.array([float(x) for x in Wt])
    m_tot = w.sum()
    print("    atoms of I:", X0, "weights:", np.round(w, 6), "mass m =", round(m_tot, 6))

    def G(x):
        Ui = sum(wt * abs(mp.mpf(x) - t) ** (1 - beta) for t, wt in atoms) / (1 - beta)
        return V0(x) - Ui

    # (2) concavity of G on I
    xs = np.linspace(I[0] + 1e-3, I[1] - 1e-3, 61)
    h = 1e-3
    worst = -np.inf
    rel = 0.0
    for x in xs:
        d2 = (G(x + h) - 2 * G(x) + G(x - h)) / h ** 2
        # exterior formula, exact: full lattice sums (Hurwitz zeta) minus the atoms of I
        ext = sum(cs * lattice_sum(beta, x - qs, P, 1 + beta) for cs, qs in zip(c, q))
        ext -= sum(wt * abs(mp.mpf(x) - t) ** (-1 - beta) for t, wt in atoms)
        ext = -beta * ext
        worst = max(worst, float(d2))
        rel = max(rel, abs(float(d2 - ext) / float(ext)))
    print(f"(2) max over grid of G'' = {worst:.4e} (must be < 0); max rel. diff from -beta*sum_ext = {rel:.1e} "
          f"(exact lattice sum; finite-difference step 1e-3)")

    def energy(Y, Wv):
        Y = np.asarray(Y, dtype=float)
        D = np.abs(Y[:, None] - Y[None, :])
        inter = -np.sum(np.outer(Wv, Wv) * D ** (1 - beta)) / (2 * (1 - beta))
        ext = -sum(float(wv) * float(G(y)) for y, wv in zip(Y, Wv))
        return inter + ext

    E0 = energy(X0, w)
    # (3) gradient and Hessian in positions
    n = len(X0)
    hh = 1e-4
    grad = np.zeros(n)
    for i in range(n):
        e = np.zeros(n); e[i] = hh
        grad[i] = (energy(X0 + e, w) - energy(X0 - e, w)) / (2 * hh)
    H = np.zeros((n, n))
    hh2 = 2e-3
    for i in range(n):
        for j in range(i, n):
            ei = np.zeros(n); ei[i] = hh2
            ej = np.zeros(n); ej[j] = hh2
            H[i, j] = H[j, i] = (energy(X0 + ei + ej, w) - energy(X0 + ei - ej, w)
                                 - energy(X0 - ei + ej, w) + energy(X0 - ei - ej, w)) / (4 * hh2 ** 2)
    print(f"(3) |grad Phi| (positions) = {np.max(np.abs(grad)):.2e} ;  Hessian eigenvalues: "
          f"{np.round(np.linalg.eigvalsh(H), 4)}")
    # (4) random order-preserving competitors, convexity along the path
    lo, hi = I
    worst_gain = np.inf
    nonconvex = 0
    for trial in range(60):
        kind = trial % 3
        if kind == 0:
            Y1 = np.sort(rng.uniform(lo, hi, n))
        elif kind == 1:
            Y1 = np.sort(np.clip(X0 + rng.normal(0, 0.3, n), lo, hi))
        else:  # monotone map with collisions: clamp to a random subinterval
            u, v = np.sort(rng.uniform(lo, hi, 2))
            Y1 = np.clip(X0, u, v)
        ss = np.linspace(0, 1, 11)
        vals = [energy((1 - s) * X0 + s * Y1, w) for s in ss]
        worst_gain = min(worst_gain, vals[-1] - E0)
        second = np.diff(vals, 2)
        if np.min(second) < -1e-9:
            nonconvex += 1
    print(f"(4) min over 60 order-preserving competitors of Phi(mu_1)-Phi(nu_I) = {worst_gain:.4e} (must be >= 0); "
          f"paths with a negative second difference: {nonconvex}")
    # the point masses m*delta_y (a monotone image)
    ys = np.linspace(lo, hi, 41)
    pm = min(-m_tot * float(G(y)) for y in ys) - E0
    print(f"    min_y Phi(m delta_y) - Phi(nu_I) = {pm:.4e} (must be >= 0)")
    # (5) splitting an atom
    i = int(np.argmax(w))
    for eps in [1e-2, 1e-3, 1e-4]:
        Y = np.concatenate([np.delete(X0, i), [X0[i] - eps, X0[i] + eps]])
        Wv = np.concatenate([np.delete(w, i), [w[i] / 2, w[i] / 2]])
        dE = energy(Y, Wv) - E0
        pred = -w[i] ** 2 * 2 ** (1 - beta) * eps ** (1 - beta) / (4 * (1 - beta))
        print(f"(5) split atom at {X0[i]:.3f}, eps={eps:.0e}: dPhi = {dE:.4e}, predicted {pred:.4e}, ratio {dE / pred:.4f}")
    # (6) cusp minimum of V0 at the atoms
    for t, wt in atoms[:3]:
        for hx in [1e-2, 1e-4]:
            dl = float(V0(t - hx) - V0(t)); dr = float(V0(t + hx) - V0(t))
            pred = float(wt) * hx ** (1 - beta) / (1 - beta)
            print(f"(6) atom {t:.3f}: V0(t-h)-V0(t)={dl:.4e}, V0(t+h)-V0(t)={dr:.4e}, w h^(1-b)/(1-b)={pred:.4e} (h={hx:.0e})")


if __name__ == "__main__":
    for beta in [0.5, 0.3, 0.8]:
        run(beta)
