"""Constructor D, rademacher-exponent: numerics for twisted products.

Model: frequencies S (finite), signs xi_k (k in S) enumerated exactly (2^|S| patterns),
X = {first s signs = +1} (p = 2^-s), G = arc [-g/2, g/2], twist phi: patterns -> T.
For f = sum_k a_k xi_k e(k theta):
    int_E |f|^2 = a^* H a,   H(l,k) = M(k,l) B(k,l),
    M(k,l) = 2^-N sum_{w in X} xi_k xi_l e((k-l) phi_w),  B(k,l) = int_G e((k-l) theta) d theta.
Ratio = ||f||^2 / int_E |f|^2; best ratio = 1 / lambda_min(H).

Experiments:
 (A) digit alignment (Proposition D5): S = {M^j}, X = Omega, phi = sum beta_i M^-i:
     count eigenvalues of the twisted operator M (no G) below p/2.
 (B) adversarial twist by alternating minimisation: f <- bottom eigenvector of H(phi);
     phi_w <- argmin_t int_{G+t} |f(w, .)|^2 (exact on a fine grid of rotations).
     Compare with the untwisted product X x G (phi = 0), whose ratio is rotation invariant.
Run with: OMP_NUM_THREADS=2 nice -n 10 python3 twist_search.py > twist_search_out.txt
"""
import itertools
import sys
import numpy as np

rng = np.random.default_rng(20261209)


def patterns(N):
    return np.array(list(itertools.product([1.0, -1.0], repeat=N)))


def Bmat(S, g):
    d = S[:, None] - S[None, :]
    with np.errstate(invalid="ignore", divide="ignore"):
        B = np.where(d == 0, g, np.sin(np.pi * d * g) / (np.pi * np.where(d == 0, 1, d)))
    return B


def Mmat(S, xi, phi, Nsig):
    # z_wk = xi_wk e(k phi_w);  M(k,l) = 2^-N sum_w z_wk conj(z_wl)
    Z = xi * np.exp(2j * np.pi * np.outer(phi, S))
    return (Z.T @ Z.conj()) / 2.0 ** Nsig


def Hmat(S, xi, phi, g, Nsig):
    M = Mmat(S, xi, phi, Nsig)
    H = (M * Bmat(S, g)).T  # H(l,k) = M(k,l) B(k,l)
    return 0.5 * (H + H.conj().T)


def lam_min(H):
    w, v = np.linalg.eigh(H)
    return w[0], v[:, 0]


def best_rotations(S, xi, a, g, R=None):
    """phi_w = argmin_t int_{G+t} |f_w|^2, G = [-g/2, g/2], on a grid of R rotations."""
    Kmax = int(S.max()) + 1
    if R is None:
        R = 1024
        while R < 8 * Kmax:
            R *= 2
    assert R >= 2 * Kmax
    coef = np.zeros((xi.shape[0], R), dtype=complex)
    coef[:, S.astype(int)] = xi * a[None, :]
    vals = np.fft.ifft(coef, axis=1) * R  # f_w(j/R) = sum_k c_k e(k j/R)
    dens = np.abs(vals) ** 2
    w = max(1, int(round(g * R)))
    # circular moving sum of width w, centred: window [j - w/2, j + w/2)
    ext = np.concatenate([dens, dens[:, :w]], axis=1)
    cs = np.cumsum(ext, axis=1)
    cs = np.concatenate([np.zeros((dens.shape[0], 1)), cs], axis=1)
    win = cs[:, w:w + R] - cs[:, 0:R]  # window starting at j
    j = np.argmin(win, axis=1)
    return (j + w / 2.0) / R  # centre of the best window


def experiment_A():
    print("=== (A) digit alignment: eigenvalues of the twisted operator, X = Omega (p = 1) ===")
    print("M  d  #eig<1/2  d-1  lam_min  lam_max  bound pi^2 d/(M-1)^2")
    for M in [4, 8, 16, 32]:
        for d in [2, 4, 6, 8, 10]:
            S = np.array([M ** j for j in range(1, d + 1)], dtype=float)
            xi = patterns(d)
            beta = (1 - xi) / 4.0
            phi = (beta * (float(M) ** -np.arange(1, d + 1))[None, :]).sum(axis=1)
            Mm = Mmat(S, xi, phi, d)
            w = np.linalg.eigvalsh(0.5 * (Mm + Mm.conj().T))
            print(f"{M:2d} {d:2d} {np.sum(w < 0.5):5d} {d-1:5d}  {w[0]:.2e}  {w[-1]:.3f}  {np.pi**2*d/(M-1)**2:.3f}")
    sys.stdout.flush()


def alt_min(S, xi, g, Nsig, iters=40, starts=6):
    phi0 = np.zeros(xi.shape[0])
    lam0, a0 = lam_min(Hmat(S, xi, phi0, g, Nsig))
    best = (lam0, phi0, a0)
    for st in range(starts):
        if st == 0:
            a = a0.copy()
        else:
            a = rng.standard_normal(len(S)) + 1j * rng.standard_normal(len(S))
            a /= np.linalg.norm(a)
        lam_prev = np.inf
        for it in range(iters):
            phi = best_rotations(S, xi, a, g)
            lam, a = lam_min(Hmat(S, xi, phi, g, Nsig))
            if lam > lam_prev * (1 - 1e-9):
                break
            lam_prev = lam
        if lam < best[0]:
            best = (lam, phi, a)
    return lam0, best


def experiment_B():
    print("\n=== (B) adversarial twists vs untwisted product, frequencies S = {0..N-1} ===")
    print("columns: N s g | log ratio untwisted | log ratio best twist found | log(1/p) log(1/g)")
    for g in [1 / 4, 1 / 16]:
        for s in [0, 2, 4]:
            for N in [4, 6, 8, 10, 12]:
                if s > N:
                    continue
                S = np.arange(N, dtype=float)
                xi_all = patterns(N)
                X = np.all(xi_all[:, :s] == 1.0, axis=1) if s > 0 else np.ones(len(xi_all), bool)
                xi = xi_all[X]
                lam0, (lam, phi, a) = alt_min(S, xi, g, N)
                p = 2.0 ** -s
                print(f"N={N:2d} s={s} g=1/{int(round(1/g)):2d} | {np.log(1/lam0):7.2f} | {np.log(1/lam):7.2f} |"
                      f" {np.log(1/p)*np.log(1/g):6.2f}  (log(1/mu) = {np.log(1/(p*g)):.2f})")
                sys.stdout.flush()


def experiment_C():
    print("\n=== (C) adversarial twists on lacunary frequencies S = {0} u {M^j}, X = Omega ===")
    print("columns: M d g | log ratio untwisted | best twist found | digit-alignment twist")
    for M in [4, 8]:
        for d in [3, 5, 7, 9]:
            S = np.array([0.0] + [float(M) ** j for j in range(1, d + 1)])
            if S.max() > 4096:
                continue
            for g in [1 / 4, 1 / 16]:
                xi_all = patterns(d + 1)
                lam0, (lam, phi, a) = alt_min(S, xi_all, g, d + 1, iters=30, starts=4)
                beta = (1 - xi_all[:, 1:]) / 4.0
                phid = (beta * (float(M) ** -np.arange(1, d + 1))[None, :]).sum(axis=1)
                lamd, _ = lam_min(Hmat(S, xi_all, phid, g, d + 1))
                print(f"M={M} d={d} g=1/{int(round(1/g)):2d} | {np.log(1/lam0):6.2f} | {np.log(1/lam):6.2f} | {np.log(1/lamd):6.2f}")
                sys.stdout.flush()


if __name__ == "__main__":
    experiment_A()
    experiment_B()
    experiment_C()
