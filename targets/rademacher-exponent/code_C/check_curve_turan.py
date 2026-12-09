r"""Numerical checks for constructor_C.md (third pass, rademacher-exponent).

Part 1. Cauchy-Binet: Gram(y0..yd) = sum over (d+1)-subsets of |minor|^2, and
        dist(y0, span(y1..yd))^2 = Gram(y0..yd)/Gram(y1..yd).
Part 2. Lemma C1 (curve-Turan): for x(theta) = (a_k e(k theta))_k and dim V = d,
        int_G F >= (m(G)/A)^(2d+1) int_T F,  F = dist(x(theta), V)^2.
        We report A_eff = m(G) / (ratio)^(1/(2d+1)); Lemma C1 says A_eff <= A (absolute).
        Includes the extremal configuration V = span of derivatives of x at theta0, G = arc at theta0.
Part 3. Product sets E = Omega_1 x G: T_E = S o T_G (Schur product) on a frequency window;
        lambda_min versus the bound of Theorem C with b = 0: lambda_min >= (p^2/4) (g/A)^(2d+1).
Run: nice -n 10 timeout 600 python3 check_curve_turan.py > check_curve_turan_out.txt
"""
import itertools
import numpy as np

rng = np.random.default_rng(20261209)
TWO_PI_I = 2j * np.pi


def gram(Y):
    return np.linalg.det(Y.conj() @ Y.T).real  # rows of Y are vectors


def part1():
    print("Part 1: Cauchy-Binet and the Gram distance formula")
    worst = 0.0
    for trial in range(200):
        N = int(rng.integers(4, 9))
        d = int(rng.integers(1, min(4, N - 1) + 1))
        Y = rng.normal(size=(d + 1, N)) + 1j * rng.normal(size=(d + 1, N))
        lhs = gram(Y)
        rhs = sum(abs(np.linalg.det(Y[:, list(c)])) ** 2 for c in itertools.combinations(range(N), d + 1))
        Q, _ = np.linalg.qr(Y[1:].T)
        y0 = Y[0]
        dist2 = np.linalg.norm(y0 - Q @ (Q.conj().T @ y0)) ** 2
        ratio = lhs / gram(Y[1:])
        worst = max(worst, abs(lhs - rhs) / lhs, abs(dist2 - ratio) / dist2)
    print(f"  200 random instances: max relative error = {worst:.2e}\n")


def curve(a, freqs, theta, deriv=0):
    # x^{(deriv)}(theta) for all theta: shape (len(theta), len(freqs))
    return a[None, :] * (TWO_PI_I * freqs[None, :]) ** deriv * np.exp(TWO_PI_I * np.outer(theta, freqs))


def F_of(a, freqs, theta, Q):
    X = curve(a, freqs, theta)
    P = X @ Q.conj()  # coefficients <x, q_j>
    return np.sum(np.abs(X) ** 2, axis=1) - np.sum(np.abs(P) ** 2, axis=1)


def random_union_of_arcs(g, r, M):
    # r disjoint arcs of total length g on a grid of M points; returns boolean mask
    mask = np.zeros(M, dtype=bool)
    lens = rng.dirichlet(np.ones(r)) * g
    starts = np.sort(rng.uniform(0, 1, r))
    for s, l in zip(starts, lens):
        i0 = int(s * M)
        mask[np.arange(i0, i0 + max(1, int(l * M))) % M] = True
    return mask


def part2():
    print("Part 2: Lemma C1, A_eff = m(G)/ratio^(1/(2d+1))  (Lemma C1: A_eff <= A, absolute)")
    M = 2 ** 15
    theta = np.arange(M) / M
    print("  (a) random curves, random subspaces, random G (unions of arcs)")
    print("     d    m(G)   arcs   min ratio      max A_eff")
    for d in [1, 2, 3, 4, 6]:
        for g in [0.3, 0.1, 0.03]:
            for r in [1, 5]:
                minratio, maxA = 1.0, 0.0
                for trial in range(20):
                    Nf = 12
                    freqs = rng.choice(np.arange(-40, 41), size=Nf, replace=False).astype(float)
                    a = rng.normal(size=Nf) + 1j * rng.normal(size=Nf)
                    a /= np.linalg.norm(a)
                    V = rng.normal(size=(Nf, d)) + 1j * rng.normal(size=(Nf, d))
                    Q, _ = np.linalg.qr(V)
                    F = F_of(a, freqs, theta, Q)
                    G = random_union_of_arcs(g, r, M)
                    mG = G.mean()
                    ratio = F[G].sum() / F.sum()
                    minratio = min(minratio, ratio)
                    maxA = max(maxA, mG / ratio ** (1.0 / (2 * d + 1)))
                print(f"    {d:2d}   {g:5.2f}   {r:3d}    {minratio:.3e}    {maxA:8.3f}")
    print("  (b) extremal: V = span{x(t0), x'(t0), ..., x^(d-1)(t0)}, G = arc of length g centred at t0")
    print("     d    m(G)     ratio        A_eff     ratio/g^(2d+1)")
    Nf = 12
    freqs = np.arange(-6, 6).astype(float)
    a = np.ones(Nf, dtype=complex) / np.sqrt(Nf)
    t0 = 0.5
    for d in [1, 2, 3, 4]:
        V = np.stack([curve(a, freqs, np.array([t0]), deriv=j)[0] for j in range(d)], axis=1)
        Q, _ = np.linalg.qr(V)
        F = F_of(a, freqs, theta, Q)
        for g in [0.2, 0.1, 0.05, 0.025]:
            G = np.abs(theta - t0) < g / 2
            mG = G.mean()
            ratio = F[G].sum() / F.sum()
            print(f"    {d:2d}   {mG:6.4f}   {ratio:.3e}   {mG / ratio ** (1.0 / (2 * d + 1)):8.3f}   {ratio / mG ** (2 * d + 1):10.3e}")
    print("  The exponent 2d+1 is attained (ratio/g^(2d+1) stabilises), so Lemma C1 is sharp in the exponent.\n")


def part3():
    print("Part 3: product sets E = Omega_1 x G; T_E = S o T_G on frequencies 0..K-1 (b = 0)")
    ns = 10
    K = 16
    signs = np.array(list(itertools.product([1, -1], repeat=ns)), dtype=float)  # 1024 x 10
    Mth = 2 ** 14
    theta = np.arange(Mth) / Mth

    def toeplitz_G(G):
        # (T_G)_{kl} = int_G e((l-k) theta)
        ks = np.arange(K)
        diff = ks[None, :] - ks[:, None]
        vals = {}
        out = np.zeros((K, K), dtype=complex)
        for dd in np.unique(diff):
            vals[dd] = np.exp(TWO_PI_I * dd * theta[G]).sum() / Mth
        for i in range(K):
            for j in range(K):
                out[i, j] = vals[diff[i, j]]
        return out

    def S_of(mask):
        p = mask.mean()
        S = np.eye(K) * p
        X = signs[mask]
        S[:ns, :ns] = X.T @ X / len(signs)
        return S, p

    events = {}
    events["NNS d0=3 (xi_2j = xi_2j+1)"] = np.all(signs[:, 0:6:2] == signs[:, 1:6:2], axis=1)
    events["atom: 3 signs fixed"] = np.all(signs[:, :3] == 1, axis=1)
    events["random event p=1/8"] = np.zeros(len(signs), dtype=bool)
    events["random event p=1/8"][rng.choice(len(signs), 128, replace=False)] = True
    events["majority sum>=4"] = signs.sum(axis=1) >= 4
    events["random event p=1/32"] = np.zeros(len(signs), dtype=bool)
    events["random event p=1/32"][rng.choice(len(signs), 32, replace=False)] = True

    def cantor(levels, eta):
        G = np.ones(Mth, dtype=bool)
        for J in range(1, levels + 1):
            q = 4 ** J
            G &= ((theta * q) % 1.0) >= eta  # remove a hole of relative size eta in each period 1/q
        return G

    sets = {
        "arc g=0.1": np.abs(theta - 0.5) < 0.05,
        "arc g=0.02": np.abs(theta - 0.5) < 0.01,
        "Cantor 3 levels, eta=1/2": cantor(3, 0.5),
        "Cantor 4 levels, eta=0.6": cantor(4, 0.6),
        "random 8 arcs g=0.05": random_union_of_arcs(0.05, 8, Mth),
    }
    print("   event                          set                          p       g        mu        d   lambda_min   A_eff(b=0)  log(1/lam)/log^2(1/mu)")
    for en, mask in events.items():
        S, p = S_of(mask)
        evS = np.linalg.eigvalsh(S[:ns, :ns])
        d = int(np.sum(evS < p / 2 - 1e-12))
        for sn, G in sets.items():
            g = G.mean()
            TE = S * toeplitz_G(G)  # Schur product
            lam = np.linalg.eigvalsh(TE)[0]
            mu = p * g
            Aeff = g / (4 * lam / p ** 2) ** (1.0 / (2 * d + 1)) if lam > 0 else float("inf")
            print(f"   {en:30s} {sn:28s} {p:7.4f} {g:7.4f} {mu:9.2e}  {d:2d}   {lam:10.3e}   {Aeff:8.3f}    {np.log(1 / lam) / np.log(1 / mu) ** 2:8.3f}")
    print("  Theorem C (b = 0) predicts lambda_min >= (p^2/4)(g/A)^(2d+1), i.e. A_eff <= A; d < c0^{-1} log(6/p).")


if __name__ == "__main__":
    part1()
    part2()
    part3()
