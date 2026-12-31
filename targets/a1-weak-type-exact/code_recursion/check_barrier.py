# Curated by Paata Ivanisvili
"""Random test of steps 1 and 2 in the proof of Theorem 16 on the grid solution (d=1, coordinate jumps), M = 7:
g <= 2D(c0) on {a,b >= c0};  W_p(P) <= 2D(c0)-p-theta|x|;  (q-p)Q+(W_q(P+)+W_q(P-))/2 <= 2D(c0)-p-theta(|x+|+|x-|)/2 if W_q(P+)>=0, min(P)>=c1, theta = 1-c0/c1;
and of (17): D(c)/(C-c)^2 against 1/(112 C^2).   usage: check_barrier.py file.bin C nsamples seed"""
import sys; from rd import *
fn, C, N, rng = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), np.random.default_rng(int(sys.argv[4]))
d = readgrid(fn); z, tk, h, g, Q, n, K = d['z'], d['tk'], d['h'], d['g'], d['Q'], d['n'], d['K']; st = z[1]
H = np.memmap(fn, float, 'r', offset=8+8+8*n+8*(K+1)+8*n*n, shape=(K+1, n, n)); D = np.diag(g); u = 1-tk/Q
W = lambda k, i, j: tk[k]-(z[i]+z[j])/2+np.asarray(H)[k, i, j]
top = int(C/st); un = int(np.max(np.where(np.abs(np.diff(z)-st) < 1e-9)[0]))
i0 = rng.integers(top//3, top-3, N); i1 = np.minimum(i0+1+(rng.random(N)*(top-i0-1)).astype(int), top-1); th = 1-z[i0]/z[i1]; eps = 2*D[i0]
a = i1+(rng.random(N)**3*60).astype(int); b = i1+(rng.random(N)**2*150).astype(int); ok = (a <= un) & (b <= un)
s = np.array([g[i:, i:][:un-i, :un-i].max()/(2*D[i]) for i in range(top//3, top-2)]); print("Q=%g: max of g/(2D(c0)) over a,b>=c0: %.3f" % (Q, s.max()))
k = rng.integers(0, K+1, N); m = (eps-u[k]-th*abs(z[a%n]-z[b%n])/2-W(k, a%n, b%n))[ok]; print("(18): %d points, min of right-left %.2e" % (ok.sum(), m.min()))
bp = (rng.random(N)*(un+1)).astype(int); bm = 2*b-bp; kq = np.zeros(N, int); ok &= (bm >= 0) & (bm <= un) & (bp <= un)
A, Bp, Bm = a[ok], bp[ok], bm[ok]; Gp = g[A, Bp]/Q; f = Gp > 0; A, Bp, Bm, Gp = A[f], Bp[f], Bm[f], Gp[f]; kq = np.minimum(np.ceil((1-Gp)*K).astype(int)+rng.integers(0, 3, len(A)), K)
q = u[kq]; p = q*rng.random(len(A)); v = W(kq, A, Bp) >= 0; L = (q-p)*Q+.5*(W(kq, A, Bp)+W(kq, A, Bm)); R = eps[ok][f]-p-th[ok][f]*(abs(z[A]-z[Bp])+abs(z[A]-z[Bm]))/4
print("(19): %d jumps, min of right-left %.2e" % (v.sum(), (R-L)[v].min()))
c = z[top//4:top-3]; print("(17): min of D(c)/(C-c)^2 = %.4f, 1/(112C^2) = %.5f" % ((D[top//4:top-3]/(C-c)**2).min(), 1/(112*C*C)))
