"""Exact operator norm of L_S (x) I_3 on L^2(W) for the finite model, S = active intervals at steps 0..N-1.

Terminal cells: exit cells at step j (2^{j+1} of them, length 4^{-j-1}) and final cells (2^N, length 4^{-N}).
Norm = top singular value of  D^{1/2} W^{1/2} A W^{-1/2} D^{-1/2}  (Euclidean), computed with Lanczos (svds).
The weight is constant on terminal cells and L_S f depends only on the cell averages of f, so the norm on
the finite space of cell step functions equals the norm on L^2(W) (conditional expectation is a contraction
in L^2(W) when W is constant on cells).
"""
import numpy as np
import scipy.sparse.linalg as sla
import sys


def Mmat(t):
    return np.array([[1.0, 0.0, 0.0], [-t, 1.0, 0.0], [t * t / 2.0, -t, 1.0]])


def build(N):
    # active node values of b-offset: B for node i at step j; exit cells inherit b = B + s 2^{-j/2}
    cells_p, cells_b, cells_len = [], [], []
    B = np.zeros(1)
    exit_slices = []
    off = 0
    for j in range(N):
        nb = len(B)
        s = np.tile([-1.0, 1.0], nb)
        Bc = np.repeat(B, 2) + s * 2.0 ** (-j / 2)  # b on exit cell / child offset (same value)
        cells_p.append(np.full(2 * nb, 2.0 ** j / np.sqrt(N)))
        cells_b.append(Bc)
        cells_len.append(np.full(2 * nb, 4.0 ** (-j - 1)))
        exit_slices.append((off, off + 2 * nb))
        off += 2 * nb
        B = Bc  # continuing children: same offset as the exit cell of the same half
    cells_p.append(np.full(len(B), 2.0 ** N / np.sqrt(N)))
    cells_b.append(B)
    cells_len.append(np.full(len(B), 4.0 ** (-N)))
    final_slice = (off, off + len(B))
    p = np.concatenate(cells_p)
    b = np.concatenate(cells_b)
    ln = np.concatenate(cells_len)
    return p, b, ln, exit_slices, final_slice


def make_ops(N):
    p, b, ln, exit_slices, final_slice = build(N)
    m = len(p)
    Wh = np.zeros((m, 3, 3))
    Whi = np.zeros((m, 3, 3))
    for i in range(m):
        M = Mmat(b[i])
        W = M.T @ np.diag([1 / p[i], 1.0, p[i]]) @ M
        ew, U = np.linalg.eigh(W)
        Wh[i] = U @ np.diag(np.sqrt(ew)) @ U.T
        Whi[i] = U @ np.diag(1 / np.sqrt(ew)) @ U.T
    sq = np.sqrt(ln)

    def A(f):  # f: (m,3) cell values -> L_S f cell values
        integ = [None] * (N + 1)
        fs, fe = final_slice
        integ[N] = f[fs:fe] * 4.0 ** (-N)
        for j in range(N - 1, -1, -1):
            es, ee = exit_slices[j]
            ex = f[es:ee] * 4.0 ** (-j - 1)
            ch = integ[j + 1]
            integ[j] = ex[0::2] + ex[1::2] + ch[0::2] + ch[1::2]
        out = np.zeros_like(f)
        acc = None
        for j in range(N):
            avg = integ[j] / 4.0 ** (-j)
            acc = avg if acc is None else np.repeat(acc, 2, axis=0) + avg
            es, ee = exit_slices[j]
            out[es:ee] = np.repeat(acc, 2, axis=0)
        fs, fe = final_slice
        out[fs:fe] = np.repeat(acc, 2, axis=0)
        return out

    def mv(x):  # Euclidean operator x -> D^{1/2} W^{1/2} A W^{-1/2} D^{-1/2} x
        u = x.reshape(m, 3) / sq[:, None]
        f = np.einsum('mij,mj->mi', Whi, u)
        y = A(f)
        z = np.einsum('mij,mj->mi', Wh, y) * sq[:, None]
        return z.reshape(-1)

    def rmv(x):  # adjoint: D^{-1/2} W^{-1/2} A W^{1/2} D^{1/2}  (A is self-adjoint in L^2(dx))
        u = x.reshape(m, 3) * sq[:, None]
        f = np.einsum('mij,mj->mi', Wh, u) / ln[:, None]
        y = A(f)
        z = np.einsum('mij,mj->mi', Whi, y) * ln[:, None] / sq[:, None]
        return z.reshape(-1)

    op = sla.LinearOperator((3 * m, 3 * m), matvec=mv, rmatvec=rmv, dtype=float)
    return op, m


if __name__ == "__main__":
    from recursion import run
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    for N in range(2, Nmax + 1):
        op, m = make_ops(N)
        # sanity: adjoint check
        rng = np.random.default_rng(0)
        x = rng.standard_normal(3 * m)
        y = rng.standard_normal(3 * m)
        adj_err = abs(op.matvec(x) @ y - x @ op.rmatvec(y)) / (np.linalg.norm(op.matvec(x)) * np.linalg.norm(y))
        s = sla.svds(op, k=1, return_singular_vectors=False, tol=1e-10, maxiter=20000)[0]
        Q, _, _ = run(N)
        lowb = N ** 2.5 / (6 * (N + 2))
        print(f"N={N}: cells={m}, ||L_S||_W={s:.6f}, [W]={Q:.6f}, ||L_S||/[W]^1.5={s / Q ** 1.5:.6f}, "
              f"||L_S||/N^1.5={s / N ** 1.5:.6f}, proven lower bd N^2.5/(6(N+2))={lowb:.4f}, adjoint err={adj_err:.1e}")
        sys.stdout.flush()
