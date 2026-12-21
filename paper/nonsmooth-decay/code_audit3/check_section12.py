"""Paper audit 3 (revision 2), independent numerics for Section 12 -- evidence only.

Parts
  1. Lemma 12.1 (lem:frozen): ||m||(1-g) <= 1, ||w m'||(1-g)^2/2 <= 1, ||w^2 m''||(1-g)^3/8 <= 1,
     m' = -m(iA)m, m'' = 2m(iA)m(iA)m, Q = m iwA = I - m(I-P0), conj(m(w)) = m(-w);
     random cases (indefinite / singular A, non-normal P0) and a local adversarial search.
  2. Lemma 12.2 (lem:frozenLp), elementary sums: sum_j min{2^j, 2^-j t^-2} <= 4/|t|,
     int min{2^{2j}, 4 t^-2} dt = 8*2^j, and the two geometric sums (<= 16 and <= 8).
  3. Lemma 12.6 (lem:besov): Hoelder constant <= C_sigma * M on test functions.
  4. Remark 12.10 (rem:L2): the recursion eta_{k+1} = 1/2 + alpha*eta_k.
  5. Section 13: square-Dini integrals.
Run: nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 PYTHONDONTWRITEBYTECODE=1 python3 check_section12.py
"""
import numpy as np
from scipy.optimize import minimize
from scipy.integrate import quad

rng = np.random.default_rng(20261221)
opn = lambda X: np.linalg.norm(X, 2)


def ratios(A, P0, g, w):
    n = A.shape[0]
    I = np.eye(n)
    m = np.linalg.inv(1j * w * A + I - P0)
    iA = 1j * A
    m1 = -m @ iA @ m
    m2 = 2 * m @ iA @ m @ iA @ m
    return opn(m) * (1 - g), opn(w * m1) * (1 - g) ** 2 / 2, opn(w * w * m2) * (1 - g) ** 3 / 8, m, m1, m2


def random_A(n):
    kind = rng.integers(3)
    ev = rng.choice([-1, 1], n) * 2.0 ** (-rng.integers(0, 30, n))
    if kind == 1:
        ev[rng.random(n) < 0.3] = 0.0  # singular A
    if kind == 2:
        ev = rng.standard_normal(n)
    U, _ = np.linalg.qr(rng.standard_normal((n, n)))
    return U @ np.diag(ev) @ U.T


def random_P0(n, g):
    kind = rng.integers(4)
    if kind == 0:
        P = rng.standard_normal((n, n))
    elif kind == 1:
        P = np.diag(np.ones(n - 1), 1) + 0.05 * rng.standard_normal((n, n))  # near-Jordan, non-normal
    elif kind == 2:
        P = np.outer(rng.standard_normal(n), rng.standard_normal(n))  # rank one
    else:
        P, _ = np.linalg.qr(rng.standard_normal((n, n)))
        P = P @ np.diag(rng.choice([-1, 1], n))
    return g * P / opn(P)


def part1():
    print("== Part 1: Lemma 12.1 bounds (ratios must be <= 1) ==")
    ws = np.concatenate([-np.logspace(-9, 9, 37), np.logspace(-9, 9, 37), [0.0]])
    worst = np.zeros(3)
    max_err = dict(d1=0.0, d2=0.0, Q=0.0, conj=0.0)
    ntr = 0
    for g in [0.0, 0.3, 0.6, 0.9, 0.99]:
        for _ in range(60):
            n = int(rng.integers(2, 9))
            A = random_A(n)
            P0 = random_P0(n, g)
            for w in ws:
                r0, r1, r2, m, m1, m2 = ratios(A, P0, g, w)
                worst = np.maximum(worst, [r0, r1, r2])
                ntr += 1
            # derivative formulas by central differences at a few frequencies
            for w in [0.37, -2.1, 13.0]:
                h = 1e-5 * max(1.0, abs(w))
                f = lambda x: np.linalg.inv(1j * x * A + np.eye(n) - P0)
                _, _, _, m, m1, m2 = ratios(A, P0, g, w)
                fd1 = (f(w + h) - f(w - h)) / (2 * h)
                fd2 = (ratios(A, P0, g, w + h)[4] - ratios(A, P0, g, w - h)[4]) / (2 * h)  # difference of m'
                sc = max(1.0, opn(m1))
                max_err["d1"] = max(max_err["d1"], opn(fd1 - m1) / sc)
                max_err["d2"] = max(max_err["d2"], opn(fd2 - m2) / max(1.0, opn(m2)))
                Q = m @ (1j * w * A)
                max_err["Q"] = max(max_err["Q"], opn(Q - (np.eye(n) - m @ (np.eye(n) - P0))))
                max_err["conj"] = max(max_err["conj"], opn(np.conj(m) - f(-w)))
    print(f"random cases: {ntr} (A,P0,omega) triples; max ratios [m, w m', w^2 m''] = {np.round(worst, 4)}")
    print(f"identity checks (max rel. error): m' {max_err['d1']:.1e} (difference of m), m'' {max_err['d2']:.1e} (difference of m'), "
          f"Q=I-m(I-P0) {max_err['Q']:.1e}, conj(m(w))=m(-w) {max_err['conj']:.1e}")

    print("adversarial local search (n=2,3; maximize each ratio over symmetric A, P0 with ||P0||=g, omega=1):")
    for g in [0.5, 0.9]:
        best = np.zeros(3)
        for n in [2, 3]:
            k = n * (n + 1) // 2

            def unpack(z):
                A = np.zeros((n, n))
                A[np.triu_indices(n)] = z[:k]
                A = A + A.T - np.diag(np.diag(A))
                P = z[k:].reshape(n, n)
                return A, g * P / max(opn(P), 1e-12)

            for idx in range(3):
                obj = lambda z: -ratios(*unpack(z), g, 1.0)[idx]
                for _ in range(12):
                    z0 = np.concatenate([rng.standard_normal(k) * 10 ** rng.uniform(-2, 2), rng.standard_normal(n * n)])
                    res = minimize(obj, z0, method="Nelder-Mead", options=dict(maxiter=2000, xatol=1e-9, fatol=1e-12))
                    best[idx] = max(best[idx], -res.fun)
        print(f"  gamma={g}: max ratios [m, w m', w^2 m''] = {np.round(best, 4)}")


def part2():
    print("== Part 2: elementary sums in the proof of Lemma 12.2 ==")
    J = np.arange(-80, 81)
    ts = np.logspace(-15, 15, 3001)
    S = np.array([np.minimum(2.0 ** J, 2.0 ** (-J) / t ** 2).sum() for t in ts])
    print(f"max_t |t| * sum_j min(2^j, 2^-j t^-2) = {np.max(S * ts):.6f}  (paper: <= 4)")
    errs = []
    for j in [-5, 0, 7]:
        a = 2.0 ** j
        val = 2 * (quad(lambda t: a * a, 0, 2 / a)[0] + quad(lambda t: 4 / t ** 2, 2 / a, np.inf)[0])
        errs.append(val / (8 * a))
    print(f"int min(2^(2j), 4 t^-2) dt / (8*2^j) for j=-5,0,7: {np.round(errs, 10)}  (paper: = 1)")
    ss = np.logspace(-12, 12, 2401)
    s1 = max(sum(8 * s * 2.0 ** j for j in J if 2.0 ** j * s <= 1) for s in ss)
    s2 = max(sum(4 * 2.0 ** (-j) / s for j in J if 2.0 ** j * s > 1) for s in ss)
    print(f"sup_s sum_(2^j|s|<=1) 8|s|2^j = {s1:.4f} (paper: <= 16);  sup_s sum_(2^j|s|>1) 4*2^-j/|s| = {s2:.4f} (paper: <= 8)")
    # I_j bound in case 2^j|s|<=1 uses: |t|>2|s| implies the segment [t-s,t] lies in {|r| >= |t|/2}
    t = rng.uniform(-50, 50, 200000)
    s = rng.uniform(-25, 25, 200000)
    sel = np.abs(t) > 2 * np.abs(s)
    th = rng.random(sel.sum())
    r = t[sel] - th * s[sel]
    print(f"segment check: min |r|/(|t|/2) over {sel.sum()} samples = {np.min(np.abs(r) / (np.abs(t[sel]) / 2)):.4f} (>= 1); "
          f"min |t-s|/|s| = {np.min(np.abs(t[sel] - s[sel]) / np.abs(s[sel])):.4f} (> 1)")


def part3():
    print("== Part 3: Lemma 12.6, Hoelder constant vs C_sigma*M ==")
    a, b, tau0 = 0.0, 1.0, 0.25
    Ngrid = 2 ** 18
    t = np.linspace(a, b + 2 * tau0, Ngrid, endpoint=False)
    dt = t[1] - t[0]
    tests = {
        "|t-0.4|^0.3": (lambda t: np.abs(t - 0.4) ** 0.3, 0.3),
        "|t-0.4|^0.7*sign": (lambda t: np.sign(t - 0.4) * np.abs(t - 0.4) ** 0.7, 0.7),
        "Weierstrass th=0.5": (lambda t: sum(2.0 ** (-0.5 * k) * np.cos(2.0 ** k * 2 * np.pi * t) for k in range(14)), 0.5),
    }
    for name, (f, sig) in tests.items():
        u = f(t)
        for p in [2.0, 4.0]:
            beta = sig + 1 / p
            nb = int(round((b + tau0 - a) / dt))
            ks = np.unique(np.round(np.logspace(0, np.log10(tau0 / dt), 120)).astype(int))
            ks = ks[ks + nb <= Ngrid]
            M = 0.0
            for k in ks:
                tau = k * dt
                d = u[k:k + nb] - u[:nb]
                M = max(M, (np.sum(np.abs(d) ** p) * dt) ** (1 / p) / tau ** beta)
            ib = int(round((b - a) / dt))
            H = 0.0
            for k in ks:
                d = np.abs(u[k:ib + 1] - u[:ib + 1 - k])
                H = max(H, d.max() / (k * dt) ** sig)
            Cs = 1 + 2 / (1 - 2 ** (-sig))
            print(f"  {name:20s} p={p:.0f}: sigma={sig}, M~{M:.3f}, Hoelder const~{H:.3f}, C_sigma*M={Cs * M:.3f}, ratio={H / (Cs * M):.3f} (<= 1)")


def part4():
    print("== Part 4: Remark 12.10 recursion eta_{k+1} = 1/2 + alpha*eta_k ==")
    for al in [0.51, 0.6, 0.75, 0.9, 1.0]:
        eta, k, incs = 0.5, 0, []
        while al * eta <= 0.5:
            if abs(al * eta - 0.5) < 1e-12:  # the paper's rule: first decrease eta_k slightly
                eta -= 1e-6
            new = 0.5 + al * eta
            incs.append(new - eta)
            eta, k = new, k + 1
        lb = (2 * al - 1) / (2 * al)
        print(f"  alpha={al}: {k} steps to alpha*eta>1/2; min increment {min(incs):.6f} vs (2a-1)/(2a)={lb:.6f}; "
              f"strict '>' holds: {min(incs) > lb}")
    for al in [0.2, 0.4, 0.5]:
        lim = 1 / (2 * (1 - al))
        # exact: eta_k = lim - (lim - 1/2) al^k, so 1/2 - al*eta_k = (1/2 - al*lim) + al*(lim - 1/2) al^k > 0
        gaps = [0.5 - al * lim + al * (lim - 0.5) * al ** k for k in range(60)]
        print(f"  alpha={al}: eta_k increases to 1/(2(1-a))={lim:.6f}; 1/2 - a*lim = {0.5 - al * lim:.6f}; "
              f"min_k (1/2 - a*eta_k) over k<60 = {min(gaps):.3e} (> 0)")


def part5():
    print("== Part 5: square-Dini integrals int_0^{1/2} omega(r)^2 dr/r, substitution u = log(1/r) ==")
    # with v = log u the integrand u^(-1-2eps) du becomes exp(-2 eps v) dv on (log log 2, log U)
    for eps in [0.0, 0.05, 0.25]:
        vals = [quad(lambda v: np.exp(-2 * eps * v), np.log(np.log(2)), np.log(U), limit=200)[0] for U in [1e2, 1e4, 1e8, 1e16]]
        tail = "diverges (grows like log U)" if eps == 0 else f"converges to {np.log(2) ** (-2 * eps) / (2 * eps):.4f}"
        print(f"  omega=(log 1/r)^(-1/2-{eps}): partial integrals to u=1e2,1e4,1e8,1e16: {np.round(vals, 4)} -> {tail}")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    part4()
    part5()
