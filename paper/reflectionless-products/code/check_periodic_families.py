"""Numerical check of Theorem D (N-periodic families near the lattice) and Lemma 4.2, Section 8.3(b).

p_i = i + x_{i mod N}, w_i = 1 + y_{i mod N};  G_j(x, y) = W(p_j) - W(p_0), j = 1..N-1, computed with
method (B) of periodic_tools (absolutely convergent sums).
(1) The Jacobian D_x G(0,0) by finite differences against the circulant matrix J of the proof of Theorem D,
    (J xi)_j = sum_{n != 0} k'(n) (xi_j - xi_{j-n}),  k'(n) = -beta |n|^(-1-beta),
    whose eigenvalues are lambda_m = -A(theta_m), A(theta) = 2 beta sum_{n>=1} n^(-1-beta) (1 - cos n theta),
    theta_m = 2 pi m / N; rank N-1.
(2) Newton's method for weights y not of the form w_{i+2} = w_i, with x_0 = 0; the solution has non-constant x
    (support not an arithmetic progression); the field is re-evaluated with the Hurwitz kernel (method (A)).
(3) N = 2: G_1 vanishes on the line x_0 = x_1, with nonzero transversal derivative.
(4) Lemma 4.2: S(theta) = sum n^(-beta) sin(n theta) > 0 on a grid of (0, pi) (polylogarithm), and the
    integral formula of Lemma 4.2 at theta = 1.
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
    if np.isclose(np.cos(theta), 1.0):
        return 0.0
    n = np.arange(1, nmax + 1, dtype=float)
    s = np.sum(n ** (-1 - beta) * (1 - np.cos(n * theta)))
    # tail n > nmax: 1 - cos(n theta) has mean 1 for theta not in 2 pi Z; the oscillating part is negligible
    s += (nmax + 0.5) ** (-beta) / beta
    return 2 * beta * s


def J_matrix(N, beta, nmax=200000):
    """(J xi)_j = sum_{n != 0} k'(n) (xi_j - xi_{j-n}), truncated at |n| <= nmax with an averaged tail."""
    T = np.zeros((N, N))
    n = np.arange(1, nmax + 1, dtype=float)
    kp = -beta * n ** (-1 - beta)
    tailc = -(nmax + 0.5) ** (-beta)  # approximately sum_{n > nmax} k'(n)
    for j in range(N):
        for sgn in (+1, -1):
            T[j, j] += np.sum(kp) + tailc
            idx = (j - sgn * n.astype(int)) % N
            np.add.at(T[j], idx, -kp)
            T[j] += -tailc / N  # tail of -k'(n) xi_{j-n}, equidistributed over residues
    return T


def S_integral(theta, beta):
    """Integral formula of Lemma 4.2; on (0,1) the substitution u = v^(1/beta) removes u^(beta-1)."""
    f = lambda u: mp.exp(-u) / (1 - 2 * mp.exp(-u) * mp.cos(theta) + mp.exp(-2 * u))
    near = mp.quad(lambda v: f(v ** (1 / beta)), [0, 1]) / beta
    far = mp.quad(lambda u: u ** (beta - 1) * f(u), [1, 2, 10, mp.inf])
    return mp.sin(theta) / mp.gamma(beta) * (near + far)


if __name__ == "__main__":
    print("(1) Jacobian D_xG(0,0) vs the circulant matrix J")
    for beta in [0.3, 0.7]:
        for N in [2, 3, 4, 5]:
            h = 1e-5
            DG = np.zeros((N - 1, N))
            for l in range(N):
                e = np.zeros(N); e[l] = h
                DG[:, l] = (G(e, np.zeros(N), N, beta) - G(-e, np.zeros(N), N, beta)) / (2 * h)
            T = J_matrix(N, beta)
            pred = T[1:, :] - T[0:1, :]
            sv = np.linalg.svd(DG, compute_uv=False)
            eig = np.sort(np.linalg.eigvalsh((T + T.T) / 2))
            Apred = np.sort([-A_theta(2 * np.pi * m / N, beta) for m in range(N)])
            print(f"   beta={beta} N={N}: max|D_xG - (J_j - J_0)|={np.abs(DG - pred).max():.2e}; "
                  f"singular values of D_xG={np.round(sv, 6)}; eig(J)={np.round(eig, 6)} vs -A(theta_m)={np.round(Apred, 6)}")

    print("(2) Newton's method for configurations whose support is not an arithmetic progression")
    for beta in [0.3, 0.7]:
        for N, y in [(3, np.array([0.0, 0.1, -0.05])), (4, np.array([0.08, -0.04, 0.03, 0.0])),
                     (5, np.array([0.05, -0.1, 0.07, 0.02, -0.03]))]:
            x = np.zeros(N)
            for it in range(12):
                g = G(x, y, N, beta)
                if np.abs(g).max() < 1e-12:
                    break
                h = 1e-6
                DG = np.zeros((N - 1, N - 1))
                for l in range(1, N):
                    e = np.zeros(N); e[l] = h
                    DG[:, l - 1] = (G(x + e, y, N, beta) - G(x - e, y, N, beta)) / (2 * h)
                x[1:] += np.linalg.solve(DG, -g)
            atoms, wts = config(x, y, N)
            FA = [field_A(j, atoms, wts, N, beta) for j in range(N)]
            spread = max(FA) - min(FA)
            gaps = np.diff(atoms + [N + atoms[0]])
            print(f"   beta={beta} N={N} w={np.round(1 + y, 4)}: x={np.round(x, 6)}  |G|={np.abs(G(x, y, N, beta)).max():.1e}  "
                  f"Hurwitz-kernel field spread={float(spread):.1e}  gaps={np.round(gaps, 6)}")

    print("(3) N=2: G_1 on the line x0=x1, and the transversal derivative")
    for beta in [0.3, 0.7]:
        for y in [np.array([0.2, -0.1]), np.array([-0.3, 0.4])]:
            g_on = G(np.array([0.05, 0.05]), y, 2, beta)[0]
            h = 1e-5
            der = (G(np.array([0.0, h]), y, 2, beta)[0] - G(np.array([0.0, -h]), y, 2, beta)[0]) / (2 * h)
            print(f"   beta={beta} w={1 + y}: G1(0.05,0.05)={g_on:+.1e}, dG1/dx1 at (0,0)={der:+.4f}")

    print("(4) Lemma 4.2")
    for beta in [0.05, 0.3, 0.5, 0.8, 0.99]:
        vals = [float(mp.im(mp.polylog(beta, mp.exp(1j * th)))) for th in np.linspace(0.001, np.pi - 0.001, 200)]
        b = mp.mpf(beta)
        Sp = mp.im(mp.polylog(b, mp.exp(1j)))
        Si = S_integral(mp.mpf(1), b)
        print(f"   beta={beta}: min of S on the grid = {min(vals):.4e};  S(1): polylog={float(Sp):.14f}  "
              f"integral={float(Si):.14f}  difference={float(Sp - Si):.1e}")
