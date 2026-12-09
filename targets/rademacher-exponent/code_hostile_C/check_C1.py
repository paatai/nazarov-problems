r"""Hostile audit C: independent checks of Lemma C1 (curve-Turan) in constructor_C.md.

Lemma C1: x(theta) = (alpha_i e(lambda_i theta))_i in l^2, V a d-dimensional subspace, F = dist(x, V)^2.
Claim: int_G F >= (m(G)/A)^{2d+1} int_0^1 F for measurable G in [0,1).

The proof writes F = Gamma^{-1} sum_S |P_S|^2 (Cauchy-Binet), each P_S an exponential polynomial whose frequencies
form a subset of size <= d+1 of the curve's spectrum, and applies the L^2 Turan lemma to each P_S.  The proof
therefore gives the A-free statement

    min_V  int_G F / int_0^1 F  >=  tau_{d+1}(G, Lambda)
    := min over (d+1)-subsets S of the spectrum Lambda of  min_{p with freq in S} int_G |p|^2 / int_0^1 |p|^2 .

Part A checks the decomposition itself (repeated and non-integer frequencies, merging).
Part B computes the exact global minimum over V (Dinkelbach + eigen-decomposition) and checks it against tau_{d+1}.
Part C checks the infinite-dimensional Cauchy-Binet limit on long vectors.
Part D: exponent 2d+1 attained (global min over V for arcs, slope in log g).
Run: OMP_NUM_THREADS=2 nice -n 10 timeout 600 python3 check_C1.py > check_C1_out.txt
"""
import itertools
import numpy as np
import scipy.linalg as sla

rng = np.random.default_rng(91)
TPI = 2j * np.pi


def cG(nu, arcs):
    """int_G e(nu theta) dtheta for G a union of disjoint arcs [a,b) in [0,1); nu real (array)."""
    nu = np.asarray(nu, dtype=float)
    out = np.zeros(nu.shape, dtype=complex)
    small = np.abs(nu) < 1e-12
    for a, b in arcs:
        with np.errstate(divide="ignore", invalid="ignore"):
            val = (np.exp(TPI * nu * b) - np.exp(TPI * nu * a)) / (TPI * nu)
        out += np.where(small, b - a, val)
    return out


def random_arcs(g, r):
    cuts = np.sort(rng.uniform(0, 1, 2 * r))
    lens = rng.dirichlet(np.ones(r)) * g
    gaps = rng.dirichlet(np.ones(r + 1)) * (1 - g)
    arcs, t = [], gaps[0]
    for i in range(r):
        arcs.append((t, t + lens[i]))
        t += lens[i] + gaps[i + 1]
    return arcs


def sigma(alpha, lam, arcs):
    """Sigma_G[i,j] = int_G x_i conj(x_j)."""
    D = lam[:, None] - lam[None, :]
    return np.outer(alpha, alpha.conj()) * cG(D, arcs)


def ratio_of(Q, SG, ST):
    N = np.trace(SG).real - np.trace(Q.conj().T @ SG @ Q).real
    D = np.trace(ST).real - np.trace(Q.conj().T @ ST @ Q).real
    return N / D


def min_ratio_over_V(SG, ST, d, iters=200):
    n = SG.shape[0]
    Q, _ = np.linalg.qr(rng.normal(size=(n, d)) + 1j * rng.normal(size=(n, d)))
    t = ratio_of(Q, SG, ST)
    for _ in range(iters):
        w, U = np.linalg.eigh(SG - t * ST)
        Q = U[:, -d:]
        t_new = ratio_of(Q, SG, ST)
        if abs(t_new - t) <= 1e-15 * max(1.0, abs(t)):
            t = t_new
            break
        t = t_new
    return t, Q


def tau(Lam, k, arcs, unit=((0.0, 1.0),)):
    """min over k-subsets S of Lam of min_p int_G|p|^2 / int_unit |p|^2 (generalised eigenvalue)."""
    Lam = np.unique(Lam)
    k = min(k, len(Lam))
    best = np.inf
    for S in itertools.combinations(range(len(Lam)), k):
        mu = Lam[list(S)]
        Dm = mu[:, None] - mu[None, :]
        AG = cG(Dm, arcs)
        AT = cG(Dm, list(unit))
        w = sla.eigh(AG, AT, eigvals_only=True)
        best = min(best, w[0])
    return best


def partA():
    print("Part A: F = Gamma^{-1} sum_S |P_S|^2 with repeated / non-integer frequencies; merged orders <= d+1")
    worst, maxorder_excess = 0.0, -10
    th = np.linspace(0, 1, 257)[:-1]
    for trial in range(60):
        Nf = int(rng.integers(4, 9))
        d = int(rng.integers(1, min(4, Nf - 1) + 1))
        pool = np.concatenate([rng.integers(-5, 6, size=3).astype(float), rng.uniform(-6, 6, size=3)])
        lam = rng.choice(pool, size=Nf, replace=True)  # repetitions allowed
        alpha = rng.normal(size=Nf) + 1j * rng.normal(size=Nf)
        Vb = rng.normal(size=(Nf, d)) + 1j * rng.normal(size=(Nf, d))  # non-orthonormal basis, columns v_r
        X = alpha[None, :] * np.exp(TPI * np.outer(th, lam))  # rows x(theta)
        Qo, _ = np.linalg.qr(Vb)
        F = np.sum(np.abs(X) ** 2, 1) - np.sum(np.abs(X @ Qo.conj()) ** 2, 1)
        Gam = np.linalg.det(Vb.conj().T @ Vb).real
        tot = np.zeros(len(th))
        for S in itertools.combinations(range(Nf), d + 1):
            S = list(S)
            coeff = {}
            P = np.zeros(len(th), dtype=complex)
            for m in range(d + 1):
                rows = [S[mm] for mm in range(d + 1) if mm != m]
                Delta = np.linalg.det(Vb[rows, :].T)  # rows r=1..d, columns i_m' (m' != m)
                c = (-1) ** m * alpha[S[m]] * Delta
                P += c * np.exp(TPI * lam[S[m]] * th)
                key = round(lam[S[m]], 12)
                coeff[key] = coeff.get(key, 0) + c
            # |det Y_S|^2 with Y_S rows (x_S, v_1(S), ..., v_d(S))
            tot += np.abs(P) ** 2
            order = sum(1 for v in coeff.values() if abs(v) > 1e-12)
            maxorder_excess = max(maxorder_excess, order - (d + 1))
        rel = np.max(np.abs(tot / Gam - F)) / np.max(F)
        worst = max(worst, rel)
    print(f"  60 instances: max relative error of the identity = {worst:.2e}; max(order - (d+1)) = {maxorder_excess}\n")


def partB():
    print("Part B: exact min over V of int_G F / int_0^1 F  versus  tau_{d+1}(G, spectrum)  (proof of C1, A-free)")
    print("   freq type    d   m(G)  arcs   min_V ratio     tau_{d+1}     ratio/tau   g/ratio^(1/(2d+1))")
    viol = 0
    cnt = 0
    for ftype in ["integer", "real", "repeated"]:
        for d in [1, 2, 3]:
            for g in [0.5, 0.2, 0.1]:
                for r in [1, 4]:
                    worst_q, worst_line = np.inf, None
                    for trial in range(6):
                        Nf = 8
                        if ftype == "integer":
                            lam = rng.choice(np.arange(-12, 13), size=Nf, replace=False).astype(float)
                        elif ftype == "real":
                            while True:
                                lam = rng.uniform(-8, 8, size=Nf)
                                if np.min(np.diff(np.sort(lam))) > 0.3:
                                    break
                        else:
                            while True:
                                base = rng.uniform(-8, 8, size=5)
                                if np.min(np.diff(np.sort(base))) > 0.3:
                                    break
                            lam = rng.choice(base, size=Nf, replace=True)
                        alpha = rng.normal(size=Nf) + 1j * rng.normal(size=Nf)
                        alpha /= np.linalg.norm(alpha)
                        arcs = random_arcs(g, r)
                        SG = sigma(alpha, lam, arcs)
                        ST = sigma(alpha, lam, [(0.0, 1.0)])
                        rank = np.linalg.matrix_rank(ST, tol=1e-10)
                        if rank <= d:
                            continue
                        rmin, _ = min_ratio_over_V(SG, ST, d)
                        t = tau(lam, d + 1, arcs)
                        cnt += 1
                        q = rmin / t
                        if q < 1 - 1e-7:
                            viol += 1
                        if q < worst_q:
                            worst_q = q
                            worst_line = (rmin, t, g / rmin ** (1 / (2 * d + 1)))
                    if worst_line:
                        rmin, t, Ae = worst_line
                        print(f"   {ftype:9s}  {d:2d}  {g:4.2f}  {r:3d}   {rmin:.4e}    {t:.4e}    {worst_q:8.4f}    {Ae:7.3f}")
    print(f"  {cnt} instances, violations of min_V ratio >= tau_{{d+1}}: {viol}\n")


def partC():
    print("Part C: infinite-dimensional Cauchy-Binet (truncations increase to the Gram determinant)")
    N, d = 60, 2
    k = np.arange(1, N + 1)
    Y = (rng.normal(size=(d + 1, N)) + 1j * rng.normal(size=(d + 1, N))) * k[None, :] ** (-0.6)
    full = np.linalg.det(Y.conj() @ Y.T).real
    prev = 0.0
    mono = True
    for Np in [10, 20, 30, 40, 50, 60]:
        s = sum(abs(np.linalg.det(Y[:, list(c)])) ** 2 for c in itertools.combinations(range(Np), d + 1))
        gram_trunc = np.linalg.det(Y[:, :Np].conj() @ Y[:, :Np].T).real
        mono &= s >= prev - 1e-12
        prev = s
        print(f"   N'={Np:3d}: subset sum = {s:.10e}, Gram(truncation) = {gram_trunc:.10e}")
    print(f"   full Gram = {full:.10e}; monotone: {mono}\n")


def partD():
    print("Part D: exponent 2d+1 attained: global min over V of the ratio for arcs G of length g (curve fixed)")
    Nf = 10
    lam = np.arange(-5, 5).astype(float)
    alpha = np.ones(Nf, dtype=complex) / np.sqrt(Nf)
    ST = sigma(alpha, lam, [(0.0, 1.0)])
    for d in [1, 2, 3]:
        line = []
        for g in [0.2, 0.1, 0.05]:
            arcs = [(0.5 - g / 2, 0.5 + g / 2)]
            rmin, _ = min_ratio_over_V(sigma(alpha, lam, arcs), ST, d)
            line.append((g, rmin))
        slopes = [np.log(line[i + 1][1] / line[i][1]) / np.log(line[i + 1][0] / line[i][0]) for i in range(len(line) - 1)]
        print(f"   d={d}: ratios {[f'{r:.3e}' for _, r in line]}, local slopes {[f'{s:.2f}' for s in slopes]} (2d+1 = {2*d+1})")
    print()


if __name__ == "__main__":
    partA()
    partB()
    partC()
    partD()
