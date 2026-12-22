# Curated by Paata Ivanisvili
"""Independent check of Theorem 2 (constant 1) by the Schur--Agler / Nevanlinna--Pick route (no semidefinite programming).

For points z_j and A_j >= 0 on C^n with sum (1-|z_j|^2)(A_j f(z_j), f(z_j)) <= ||f||^2 on H^2(C^n), the left tangential
Pick problem  "Theta = col(Theta_j) contractive analytic, Theta_j(z_j) = A_j^{1/2}"  has the Pick matrix
      P_{jk} = delta_{jk}-block structure:   ( E_j E_k^* - A_j^{1/2} A_k^{1/2} ) / (1 - z_j conj(z_k)),
where E_j : (C^n)^J -> C^n is the j-th coordinate, i.e. the tangential data are E_j Theta(z_j) = A_j^{1/2}.
Since E_j E_k^* = delta_{jk} I, P >= 0 is, after multiplication by (1-|z_j|^2)^{1/2}(1-|z_k|^2)^{1/2}, exactly
"block Gram matrix of the embedding <= I".  So the embedding with constant 1 IS solvability of the Pick problem.
We solve it explicitly (a unitary colligation), check ||Theta||<=1 on the disc, Theta_j(z_j)=A_j^{1/2}, put
Psi_j = b_{z_j} Theta_j and compare (1-|z_j|^2)^2 Psi'(z_j)^* Psi'(z_j) with A_j."""
import numpy as np

rng = np.random.default_rng(0)


def psd_sqrt(X):
    w, U = np.linalg.eigh((X + X.conj().T) / 2)
    return (U * np.sqrt(np.maximum(w, 0))) @ U.conj().T


def solve_pick(z, S, n):
    """z: J points; S[j]=A_j^{1/2}. Returns a function Theta(w) (Jn x n matrix), from the lurking isometry."""
    J = len(z)
    E = [np.eye(J * n)[j * n:(j + 1) * n] for j in range(J)]
    P = np.zeros((J * n, J * n), complex)
    for j in range(J):
        for k in range(J):
            P[j * n:(j + 1) * n, k * n:(k + 1) * n] = (E[j] @ E[k].T - S[j] @ S[k].conj().T) / (1 - z[j] * np.conj(z[k]))
    w, U = np.linalg.eigh((P + P.conj().T) / 2)
    mineig = w[0]
    keep = w > 1e-13 * max(1, w[-1])
    R = U[:, keep] * np.sqrt(w[keep])                  # P = R R^*, R_j = j-th block row
    Rj = [R[j * n:(j + 1) * n] for j in range(J)]
    r = R.shape[1]
    # P_jk (1 - z_j conj z_k) = E_j E_k^* - S_j S_k^*  <=>  R_j R_k^* + S_j S_k^* = z_j conj(z_k) R_j R_k^* + E_j E_k^*
    # rows [R_j, S_j] and [z_j R_j, E_j] have the same Gram matrix: [z_j R_j, E_j] V = [R_j, S_j], V a contraction (partial isometry)
    X = np.vstack([np.hstack([z[j] * Rj[j], E[j]]) for j in range(J)])
    Y = np.vstack([np.hstack([Rj[j], S[j]]) for j in range(J)])
    V = np.linalg.lstsq(X, Y, rcond=1e-12)[0]
    res = np.abs(X @ V - Y).max()
    A_, B_ = V[:r, :r], V[:r, r:]
    C_, D_ = V[r:, :r], V[r:, r:]
    # z_j R_j A + E_j C = R_j ; z_j R_j B + E_j D = S_j  =>  R_j = E_j C (1 - z_j A)^{-1},  S_j = E_j [D + z_j C (1-z_j A)^{-1} B]
    def Theta(w):
        return D_ + w * C_ @ np.linalg.solve(np.eye(r) - w * A_, B_)
    return Theta, mineig, res, np.linalg.norm(V, 2)


def run(n, J, rmax, mode):
    z = np.sqrt(rng.uniform(0, rmax ** 2, J)) * np.exp(2j * np.pi * rng.uniform(size=J))
    A = []
    for j in range(J):
        if mode == 'rank1':
            v = rng.normal(size=n) + 1j * rng.normal(size=n)
            A.append(np.outer(v, v.conj()))
        else:
            X = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
            A.append(X @ X.conj().T)
    G = np.zeros((J * n, J * n), complex)
    S = [psd_sqrt(a) for a in A]
    for j in range(J):
        for k in range(J):
            G[j * n:(j + 1) * n, k * n:(k + 1) * n] = np.sqrt((1 - abs(z[j]) ** 2) * (1 - abs(z[k]) ** 2)) / (1 - z[j] * np.conj(z[k])) * S[j] @ S[k]
    C = np.linalg.eigvalsh(G)[-1]
    A = [a / C for a in A]
    S = [s / np.sqrt(C) for s in S]
    Theta, mineig, res, nV = solve_pick(z, S, n)
    worst_int = max(np.abs(Theta(z[j])[j * n:(j + 1) * n] - S[j]).max() for j in range(J))
    sup = max(np.linalg.norm(Theta(np.exp(2j * np.pi * t / 720)), 2) for t in range(720))

    def Psi(w):
        T = Theta(w)
        return np.vstack([(w - z[j]) / (1 - np.conj(z[j]) * w) * T[j * n:(j + 1) * n] for j in range(J)])
    h, worst_dom = 1e-5, np.inf
    for j in range(J):
        d = (Psi(z[j] + h) - Psi(z[j] - h)) / (2 * h)
        M = (1 - abs(z[j]) ** 2) ** 2 * d.conj().T @ d - A[j]
        worst_dom = min(worst_dom, np.linalg.eigvalsh((M + M.conj().T) / 2)[0])
    supPsi = max(np.linalg.norm(Psi(np.exp(2j * np.pi * t / 720)), 2) for t in range(720))
    return mineig, res, nV, worst_int, sup, supPsi, worst_dom


if __name__ == '__main__':
    print("n  J  mode   min eig Pick   |V|      interp.err   sup|Theta|  sup|Psi|   min eig[(1-|z|^2)^2 Psi'*Psi' - A]")
    for (n, J, rmax, mode) in [(1, 5, .9, 'full'), (2, 4, .8, 'rank1'), (2, 6, .9, 'full'), (3, 8, .9, 'rank1'),
                               (4, 10, .95, 'rank1'), (6, 12, .95, 'rank1'), (8, 20, .97, 'rank1'), (5, 12, .5, 'full')]:
        m, res, nV, wi, s, sp, dom = run(n, J, rmax, mode)
        print(f"{n:<2d} {J:<2d} {mode:<6s} {m: .2e}   {nV:.8f}  {wi:.1e}     {s:.8f}  {sp:.8f}  {dom: .2e}")
