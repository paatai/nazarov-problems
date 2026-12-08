"""Hostile check of constructor_A Theorem 3.4 (N-periodic families near the lattice).

p_i = i + x_{i mod N}, w_i = 1 + y_{i mod N};  G_j(x,y) = Delta(p_j, p_0), j=1..N-1.
(1) Jacobian D_x G(0,0) by finite differences (method B sums) vs the circulant formula
    T e_m = -A(theta_m) e_m, A(theta) = 2 beta sum n^{-1-beta}(1-cos n theta);  rank N-1.
(2) Newton: for generic y (not in span(1,(-1)^j)) solve G(x,y)=0 with x_0=0; the solution must have
    non-constant x (non-equally spaced); re-verify the solution with the Hurwitz-kernel method A.
(3) N=2: solution set near 0 is {x_0=x_1} (two-weight lattices).
(4) Lemma 3.5: S(theta)=sum n^-beta sin(n theta) > 0 on (0,pi) via polylog, and the integral formula.
"""
import numpy as np
import mpmath as mp
from periodic_tools import delta_B, field_A

mp.mp.dps = 20


def config(x, y, N):
    atoms = [i + x[i] for i in range(N)]
    wts = [1 + y[i] for i in range(N)]
    return atoms, wts


def G(x, y, N, beta, M=20000):
    atoms, wts = config(x, y, N)
    return np.array([delta_B(atoms[j], atoms[0], atoms, wts, float(N), beta, M) for j in range(1, N)])


def A_theta(theta, beta, nmax=2_000_000):
    n = np.arange(1, nmax + 1, dtype=float)
    s = np.sum(n ** (-1 - beta) * (1 - np.cos(n * theta)))
    # tail: 1-cos averages to 1 -> sum_{n>nmax} n^{-1-beta} ~ nmax^{-beta}/beta (oscillating part negligible)
    s += (nmax + 0.5) ** (-beta) / beta
    return 2 * beta * s


def T_matrix(N, beta, nmax=200000):
    """(T xi)_j = sum_{n!=0} k'(n)(xi_j - xi_{j-n}), k'(n) = -beta|n|^{-1-beta}."""
    T = np.zeros((N, N))
    n = np.arange(1, nmax + 1, dtype=float)
    kp = -beta * n ** (-1 - beta)
    tailc = -beta * (nmax + 0.5) ** (-beta) / beta  # sum_{n>nmax} k'(n), both signs of n handled below
    for j in range(N):
        for sgn in (+1, -1):
            T[j, j] += np.sum(kp) + tailc
            idx = (j - sgn * n.astype(int)) % N
            np.add.at(T[j], idx, -kp)
            # tail of -k'(n) xi_{j-n}: equidistributed over residues
            T[j] += -tailc / N
    return T


if __name__ == "__main__":
    for beta in [0.3, 0.7]:
        for N in [2, 3, 4, 5]:
            h = 1e-5
            J = np.zeros((N - 1, N))
            for l in range(N):
                e = np.zeros(N); e[l] = h
                J[:, l] = (G(e, np.zeros(N), N, beta) - G(-e, np.zeros(N), N, beta)) / (2 * h)
            T = T_matrix(N, beta)
            Jpred = T[1:, :] - T[0:1, :]
            sv = np.linalg.svd(J, compute_uv=False)
            eig = np.sort(np.linalg.eigvalsh((T + T.T) / 2))
            Apred = np.sort([-A_theta(2 * np.pi * m / N, beta) for m in range(N)])
            print(f"beta={beta} N={N}: |J - (T_j - T_0)|_max={np.abs(J - Jpred).max():.2e}; sing.vals of D_xG={np.round(sv,6)}; "
                  f"eig(T)={np.round(eig,6)} vs -A(theta_m)={np.round(Apred,6)}")

    print("(2) Newton for non-lattice solutions")
    rng = np.random.default_rng(1)
    for beta in [0.3, 0.7]:
        for N, y in [(3, np.array([0.0, 0.1, -0.05])), (4, np.array([0.08, -0.04, 0.03, 0.0])),
                     (5, np.array([0.05, -0.1, 0.07, 0.02, -0.03]))]:
            x = np.zeros(N)
            for it in range(12):
                g = G(x, y, N, beta)
                h = 1e-6
                J = np.zeros((N - 1, N - 1))
                for l in range(1, N):
                    e = np.zeros(N); e[l] = h
                    J[:, l - 1] = (G(x + e, y, N, beta) - G(x - e, y, N, beta)) / (2 * h)
                dx = np.linalg.solve(J, -g)
                x[1:] += dx
                if np.abs(g).max() < 1e-12:
                    break
            atoms, wts = config(x, y, N)
            FA = [field_A(j, atoms, wts, N, beta) for j in range(N)]
            spread = max(FA) - min(FA)
            gaps = np.diff(atoms + [N + atoms[0]])
            print(f"   beta={beta} N={N} y={y}: x={np.round(x,6)}  |G|={np.abs(G(x,y,N,beta)).max():.1e}  "
                  f"zeta-kernel field spread={float(spread):.1e}  gaps={np.round(gaps,6)}")

    print("(3) N=2: G_1 on the line x0=x1 and transversal derivative")
    for beta in [0.3, 0.7]:
        for y in [np.array([0.2, -0.1]), np.array([-0.3, 0.4])]:
            g_on = G(np.array([0.05, 0.05]), y, 2, beta)[0]
            h = 1e-5
            der = (G(np.array([0.0, h]), y, 2, beta)[0] - G(np.array([0.0, -h]), y, 2, beta)[0]) / (2 * h)
            print(f"   beta={beta} y={y}: G1(x0=x1)={g_on:+.1e}, dG1/dx1 at (0,0,y)={der:+.4f}")

    print("(4) Lemma 3.5")
    for beta in [0.05, 0.3, 0.5, 0.8, 0.99]:
        mins = []
        for th in np.linspace(0.001, np.pi - 0.001, 200):
            Sp = mp.im(mp.polylog(beta, mp.exp(1j * th)))
            mins.append(float(Sp))
        th = 1.0
        integ = mp.sin(th) / mp.gamma(beta) * mp.quad(lambda u: u ** (beta - 1) * mp.exp(-u) /
                                                      (1 - 2 * mp.exp(-u) * mp.cos(th) + mp.exp(-2 * u)), [0, 1, mp.inf])
        print(f"   beta={beta}: min_theta S = {min(mins):.4e} (>0); S(1) polylog={float(mp.im(mp.polylog(beta, mp.exp(1j)))):.12f} integral={float(integ):.12f}")
