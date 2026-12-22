# Curated by Paata Ivanisvili
# Hostile audit A3 of N187, Theorem 9: smallest max_j sup_I |u_j| found for an orthonormal basis of H(Xi) in L2(w_N), A = log(4N), and in L2(3I).
# Start: Loewdin orthonormalisation of the union of bases of the fine groups (recipe of A2, eps=1/2), and a Haar-random basis; then p-norm descent.
# Also printed: the coarse groups of Section 3 with radius r_c = A (n_c+A) (constant C4' replaced by 1).  Upper bounds for the best basis; evidence only.
import sys, time
import numpy as np
from flint import acb_mat, acb, arb, ctx
sys.path.insert(0, '../code_audit_A2'); sys.path.insert(0, '../code_audit_A')
from split_check import groups
from flat_opt import haar
from weight_check import gram
from hard_examples_sets import SETS
def onb(Xi, A, grid, bits):
    G = gram(Xi, Xi, -1.0, 2.0, bits, A); n = G.nrows(); L = [[acb(0)]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            s = G[i, j].conjugate()-sum((L[i][k]*L[j][k].conjugate() for k in range(j)), acb(0))   # <f_i,f_j> = int f_i conj(f_j)
            L[i][j] = acb(arb(s.real.mid()).sqrt().mid()) if i == j else acb((s/L[j][j]).real.mid(), (s/L[j][j]).imag.mid())
    vals = []
    for x, m in Xi:
        f = [(acb(0, 1)*acb(arb(x))*acb(arb(s)-0.5)).exp() for s in grid]
        for r in range(m): vals.append(f); f = [u*acb(arb(s)-0.5)*(2.0/(r+1)) for u, s in zip(f, grid)]
    out = []
    for i in range(n):
        cur = vals[i]
        for k in range(i): lk = L[i][k]; cur = [a-lk*b for a, b in zip(cur, out[k])]
        out.append([a/L[i][i] for a in cur])
    return np.array([[complex(v) for v in row] for row in out]).T
def descend(Phi, U, its=120, ps=(4, 8, 16, 32, 64)):
    t = 1.0
    for p in ps:
        def val(U):
            M = abs(Phi@U); m = M.max(); return np.log(m)+np.log(((M/m)**p).sum())/p
        f = val(U)
        for _ in range(its):
            M = Phi@U; a = abs(M); m = a.max(); w = (a/m)**(p-2)*M/m; w /= ((a/m)**p).sum()
            G = (Phi.conj().T@w)/m; Om = G@U.conj().T; Om = (Om-Om.conj().T)/2; ng = np.linalg.norm(Om)
            if ng < 1e-9: break
            while t > 1e-7:
                Q, R = np.linalg.qr(U-t*(Om/ng)@U); d = np.diag(R); V = Q*(d/abs(d)); g = val(V)
                if g < f-1e-4*t*ng: U = V; f = g; t *= 1.7; break
                t /= 2
            if t <= 1e-7: t = 1e-2; break
    return U
def run(name, Xi):
    Xi = sorted(Xi); N = sum(m for _, m in Xi); A = np.log(4.0*N); bits = 400+30*N; gr = groups(Xi, 0.5)[0]; mult = dict(Xi)
    iv = sorted((q[0]-A*(sum(mult[x] for x in q)+A), q[-1]+A*(sum(mult[x] for x in q)+A)) for q in gr); nc = 1; end = iv[0][1]
    for a, b in iv[1:]:
        if a > end: nc += 1
        end = max(end, b)
    c = np.linspace(-1, 1, 5); g3 = np.linspace(-1, 2, 7); out = []
    grid = np.linspace(0, 1, int(6*(max(abs(Xi[0][0]), abs(Xi[-1][0]))/6+N))+60); qx, qw = np.polynomial.legendre.leggauss(int(1.5*(abs(Xi[0][0])+abs(Xi[-1][0]))+4*N)+200); qx = 0.5+1.5*qx; qw = 1.5*qw
    for lab, a in (('w_N', A), ('3I', None)):
        W = qw*(np.exp(-np.exp(2*A*(qx-1.5))-np.exp(-2*A*(qx+0.5))) if a else 1.0)
        B = onb(Xi, a, np.concatenate([grid, qx]), bits); Phi, Pq = B[:len(grid)], B[len(grid):]; defect = abs((Pq.conj().T*W)@Pq-np.eye(N)).max()
        F = np.hstack([onb([(x, mult[x]) for x in q], a, qx, bits) for q in gr]); T = (Pq.conj().T*W)@F; Gm = T.conj().T@T; e, V = np.linalg.eigh(Gm)
        s = []
        if e[0] > 1e-8: U0 = T@(V/np.sqrt(e))@V.conj().T; Q, R = np.linalg.qr(U0); U0 = Q@np.diag(np.diag(R)/abs(np.diag(R))); s.append(abs(Phi@descend(Phi, U0)).max())
        H = haar(N, True, np.random.default_rng(0)); s.append(abs(Phi@descend(Phi, H)).max())
        out.append('%s: found %.2f (Loewdin start %s, random %.2f), min eig of the group Gram matrix %.1e, defect %.0e' % (lab, min(s), '%.2f' % s[0] if len(s) > 1 else '-', abs(Phi@H).max(), e[0], defect))
    print('%-34s N=%2d fine %2d coarse %2d | %s' % (name, N, len(gr), nc, ' | '.join(out)), flush=True)
if __name__ == '__main__':
    t0 = time.time(); sel = [int(i) for i in sys.argv[1].split(',')] if len(sys.argv) > 1 else range(len(SETS))
    for i in sel: run(*SETS[i])
    print('time %.0f s' % (time.time()-t0))
