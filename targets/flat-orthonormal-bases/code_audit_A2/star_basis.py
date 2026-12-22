# Curated by Paata Ivanisvili
# Hostile audit A2 of N187, Theorem 5: the inner product <v,u>_* = sum_i int_{I_1} v_i conj(u_i), I_1=[-3/4,7/4], groups from the recipe with
# eps=1/4 (a=1/8).  Printed: best constants with C1 |v|^2_{L2(I)} <= <v,v>_* <= C2 |v|^2_{L2(3I)} (1/C1 and C2 should be bounded), and the
# smallest sup_I |u_j| found by p-norm descent over U(N) for a <.,.>_*-orthonormal basis (upper bound for the best one; evidence only).
import numpy as np, sys, time
sys.path.insert(0, '../code_audit_A')
from flint import acb_mat, acb, arb, ctx
from split_check import groups, gram, block, topeig
from flat_opt import opt, haar
def group_basis(Xi, al, be, grid, bits):
    """values on grid of an orthonormal basis of H(Xi) in L^2(al,be) (Cholesky of the Gram matrix at high precision)."""
    G = gram(Xi, al, be, bits); n = G.nrows(); L = [[acb(0)]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            s = G[i, j]-sum((L[i][k]*L[j][k].conjugate() for k in range(j)), acb(0))
            L[i][j] = acb(s.real.mid()).sqrt() if i == j else (s/L[j][j])
            L[i][j] = acb(L[i][j].real.mid(), L[i][j].imag.mid())
    vals = []
    for x, m in Xi:
        for r in range(m): vals.append([(acb(0, 1)*acb(arb(x))*acb(arb(s)-0.5)).exp()*(acb(arb(s)-0.5)**r)*acb(arb(2)**r/arb(r).fac() if False else 1) for s in grid])
    # same scaling of the monomials as in gram(): t^r * prod_{q=1..r} 2/q
    idx = 0
    for x, m in Xi:
        c = arb(1)
        for r in range(m):
            if r > 0: c = c*arb(2)/arb(r)
            vals[idx] = [v*acb(c) for v in vals[idx]]; idx += 1
    out = []
    for i in range(n):          # G_{ij} = int conj(f_i) f_j ; with G = L L^*, the functions L^{-T}-combination: solve conj(L) u = f
        f = vals[i]; cur = [f[g] for g in range(len(grid))]
        for k in range(i): lk = L[i][k].conjugate(); cur = [cu-lk*o for cu, o in zip(cur, out[k])]
        out.append([cu/L[i][i] for cu in cur])
    return np.array([[complex(v) for v in row] for row in out]).T
def run(name, Xi, seed=0):
    Xi = sorted(Xi); N = sum(m for _, m in Xi); gr, diam, om, V, t = groups(Xi, 0.25); bits = 400+26*N
    ow = {x: i for i, q in enumerate(gr) for x in q}; owner = [ow[x] for x, m in Xi for _ in range(m)]
    G1 = block(gram(Xi, -0.75, 1.75, bits), owner); GI = gram(Xi, 0.0, 1.0, bits); G3 = gram(Xi, -1.0, 2.0, bits)
    c2, e1 = topeig(G3.solve(G1)); c1, e2 = topeig(G1.solve(GI)); Lam = max(x for x, _ in Xi)-min(x for x, _ in Xi)
    grid = np.linspace(0, 1, int(6*(max(abs(Xi[0][0]), abs(Xi[-1][0]))/6+N))+60); Phi = np.hstack([group_basis([(x, m) for x, m in Xi if ow[x] == i], -0.75, 1.75, grid, bits) for i in range(len(gr))])
    rng = np.random.default_rng(seed); rd = abs(Phi@haar(N, True, rng)).max(); b, U = opt(Phi, True, rng, its=120, ps=(4, 8, 16, 32, 64))
    print('%-34s N=%3d spread/N=%6.1f groups=%2d sum diam/N=%5.1f (<=40) | |v|^2_I <= %.3f <v,v>_* , <v,v>_* <= %.3f |v|^2_3I | sup_I: raw %.2f random %.2f found %.2f' % (name, N, Lam/N, len(gr), diam/N, c1, c2, abs(Phi).max(), rd, abs(Phi@U).max()), flush=True)
if __name__ == '__main__':
    from hard_examples_sets import SETS
    t0 = time.time()
    for name, Xi in SETS: run(name, Xi)
    print('time %.0f s' % (time.time()-t0))
