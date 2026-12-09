"""Constructor D, rademacher-exponent: follow-up numerics for twisted products.

(D) 'one free zero': X = Omega, S = {0..N-1}; adversarial twist by alternating minimisation
    with structured starts. Prediction of the one-free-zero mechanism (two terms, f = (xi_0 - xi_1 e(theta))/sqrt 2
    rotated so that the zero sits at the centre of G): ratio = 6/(pi^2 g^3) for small g.
(D') atoms X = {xi_0 = ... = xi_{s-1} = 1}: starts = untwisted optimum + random multiple of an extra frequency.
(E) window dimension (Lemma D3): X = Omega, S = {0..N-1}; adversarial twist maximising the number of
    eigenvalues of the twisted operator M below p/2 = 1/2 (phi_w = argmin_theta sum_j |<u_j, D_theta xi_w>|^2
    for the current bottom-d eigenvectors u_j, iterated).
Run with: OMP_NUM_THREADS=2 nice -n 10 python3 twist_search2.py > twist_search2_out.txt
"""
import sys
import numpy as np
from twist_search import patterns, Hmat, Mmat, lam_min, best_rotations

rng = np.random.default_rng(7)


def alt_from(S, xi, g, Nsig, a, iters=60):
    lam_prev = np.inf
    lam = np.inf
    for _ in range(iters):
        phi = best_rotations(S, xi, a, g)
        lam, a = lam_min(Hmat(S, xi, phi, g, Nsig))
        if lam > lam_prev * (1 - 1e-10):
            break
        lam_prev = lam
    return lam, a, phi


def experiment_D():
    print("=== (D) X = Omega: best twisted ratio vs N (one-free-zero prediction log(6/(pi^2 g^3))) ===")
    for g in [1 / 16, 1 / 64]:
        pred = np.log(6 / (np.pi ** 2 * g ** 3))
        for N in [2, 3, 4, 6, 8, 10, 12]:
            S = np.arange(N, dtype=float)
            xi = patterns(N)
            best = np.inf
            starts = []
            a = np.zeros(N, complex); a[0] = a[1] = 1 / np.sqrt(2); starts.append(a)
            if N >= 3:
                a = np.zeros(N, complex); a[:3] = np.array([1, -2, 1]) / np.sqrt(6); starts.append(a)
            for _ in range(8):
                a = rng.standard_normal(N) + 1j * rng.standard_normal(N); starts.append(a / np.linalg.norm(a))
            for a0 in starts:
                lam, _, _ = alt_from(S, xi, g, N, a0)
                best = min(best, lam)
            print(f"g=1/{int(round(1/g))} N={N:2d}: log ratio twisted = {np.log(1/best):6.2f}   prediction {pred:6.2f}   untwisted {np.log(1/g):5.2f}")
            sys.stdout.flush()


def experiment_Dp():
    print("\n=== (D') atoms X = {xi_0..xi_{s-1} = 1}, S = {0..N-1}: structured starts ===")
    for g in [1 / 4, 1 / 16]:
        for s in [2, 3, 4]:
            for N in [s + 1, s + 2, s + 4, 10]:
                S = np.arange(N, dtype=float)
                xi_all = patterns(N)
                X = np.all(xi_all[:, :s] == 1.0, axis=1)
                xi = xi_all[X]
                lam0, a0 = lam_min(Hmat(S, xi, np.zeros(len(xi)), g, N))
                best = lam0
                for t in range(12):
                    a = a0.copy()
                    k = rng.integers(s, N)
                    a[k] += (0.3 + 0.7 * rng.random()) * np.exp(2j * np.pi * rng.random())
                    a += 0.05 * (rng.standard_normal(N) + 1j * rng.standard_normal(N)) * (t % 2)
                    a /= np.linalg.norm(a)
                    lam, _, _ = alt_from(S, xi, g, N, a)
                    best = min(best, lam)
                print(f"g=1/{int(round(1/g)):2d} s={s} N={N:2d}: untwisted {np.log(1/lam0):6.2f}  best twisted {np.log(1/best):6.2f}")
                sys.stdout.flush()


def worst_twist_dimension(N, d, iters=30, R=None, trials=4):
    S = np.arange(N, dtype=float)
    xi = patterns(N)
    if R is None:
        R = max(512, 32 * N * N)
    th = np.arange(R) / R
    E = np.exp(2j * np.pi * np.outer(th, S))  # R x N
    best_count = 0
    for tr in range(trials):
        phi = rng.random(len(xi))
        for _ in range(iters):
            M = Mmat(S, xi, phi, N)
            M = 0.5 * (M + M.conj().T)
            w, v = np.linalg.eigh(M)
            best_count = max(best_count, int(np.sum(w < 0.5)))
            U = v[:, :d]  # bottom d eigenvectors (columns), N x d
            # Q(theta, w) = sum_j |sum_k U_kj^* e(k theta) xi_wk|^2  (M uses z_k = xi_k e(k phi); <M u,u> = E|sum_k u_k z_k|^2
            # with M(k,l) = E z_k conj(z_l) and u^* M u = sum_{k,l} conj(u_k) M(k,l) u_l = E|sum_k conj(u_k) z_k|^2)
            # so the form is E|sum_k conj(u_k) xi_k e(k phi)|^2.
            A = (xi[:, None, :] * E[None, :, :])  # W x R x N  (memory: 4096*R*N)
            Q = np.sum(np.abs(A @ U.conj()) ** 2, axis=2)  # W x R
            phi = th[np.argmin(Q, axis=1)]
        M = Mmat(S, xi, phi, N)
        w = np.linalg.eigvalsh(0.5 * (M + M.conj().T))
        best_count = max(best_count, int(np.sum(w < 0.5)))
    return best_count


def experiment_E():
    print("\n=== (E) window dimension: max #eig(M) < 1/2 found, X = Omega, S = {0..N-1} ===")
    for N in [2, 3, 4, 5, 6, 7, 8, 9, 10]:
        res = []
        for d in [1, 2, 3, 4]:
            if d < N:
                res.append(worst_twist_dimension(N, d, R=max(256, 8 * N * N)))
        print(f"N={N:2d}: best counts for target d=1..4: {res}   (log N = {np.log(N):.2f})")
        sys.stdout.flush()


if __name__ == "__main__":
    experiment_D()
    experiment_Dp()
    experiment_E()
