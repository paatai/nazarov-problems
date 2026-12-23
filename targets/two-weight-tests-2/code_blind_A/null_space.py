# Test of the mechanism of Lemma 1 (n = 2), without truncations: densities f on [-1,1]^2 that are constant on the cells of a K x K grid, vanish where |y|_inf < r0,
# and satisfy int_Q f = 0 for all squares Q containing 0 in the interior whose corners lie on the grid refined by the factor q.
# Output: number of unknowns, number of squares, rank, dimension of the null space. For q = 1 (squares of the same grid) the null space is not trivial;
# for q = 2, 3 it is trivial: enough squares determine f. Not used in the proofs (there the truncations separate the corners).
import numpy as np, sys
def run(K, r0, q):
    N = K*q; h = 2./K; z = N//2
    cen = [(-1+h*(i+.5), -1+h*(j+.5)) for i in range(K) for j in range(K)]
    act = [c for c, (x, y) in enumerate(cen) if max(abs(x), abs(y)) >= r0]
    rows = []
    for side in range(1, N+1):
        for i in range(N-side+1):
            if not i < z < i+side: continue
            for j in range(N-side+1):
                if not j < z < j+side: continue
                # overlap of [i,i+side] with coarse column a (= [a*q,(a+1)*q]) in fine units
                ox = np.maximum(0, np.minimum(i+side, (np.arange(K)+1)*q)-np.maximum(i, np.arange(K)*q))/q
                oy = np.maximum(0, np.minimum(j+side, (np.arange(K)+1)*q)-np.maximum(j, np.arange(K)*q))/q
                rows.append(np.outer(ox, oy).ravel()[act])
    M = np.array(rows); s = np.linalg.svd(M, compute_uv=False)
    rank = int((s > 1e-9*s[0]).sum()); return len(act), M.shape[0], rank, len(act)-rank
if __name__ == "__main__":
    for K in (4, 6, 8):
        for q in (1, 2, 3):
            print(f'K={K} r0=0.5 q={q}: unknowns, squares, rank, null dimension =', run(K, 0.5, q), flush=True)
