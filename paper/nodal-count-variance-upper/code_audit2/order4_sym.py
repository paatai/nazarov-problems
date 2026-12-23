# Curated by Paata Ivanisvili
# Audit 2.  (A) Section 7.3: supremum of ||int F_x dx||^2/(|X| ||F_x||^2) over isotropic F_x in the chaos of order 4 with |k_i| <= K,
#     for SYMMETRIC coefficient tensors (the functionals of the text) and for all tensors (what the program check_order4.py maximizes).
# (B) Lemma 6.3: ||int Y_x dx||^2 - 576 |b|^2 n^2 log n = O(n^2) for random isotropic symmetric A_k, |k_i| <= 2.
# usage: python3 order4_sym.py
import itertools, sys
import numpy as np
from scipy.special import eval_jacobi, gammaln
def tmat(n, K, th):
    """t_jk(theta), |j|,|k| <= K, from Jacobi polynomials (Wigner d-functions with the signs of (2.5)); shape (2K+1, 2K+1, len(th))"""
    out = np.zeros((2*K+1, 2*K+1, len(th)))
    for j in range(-K, K+1):
        for k in range(-K, K+1):
            a, b = abs(j-k), abs(j+k); s = n-(a+b)//2; m, M = min(abs(j), abs(k)), max(abs(j), abs(k))
            c = np.exp(.5*(gammaln(s+1)+gammaln(s+a+b+1)-gammaln(s+a+1)-gammaln(s+b+1)))
            v = c*np.sin(th/2)**a*np.cos(th/2)**b*eval_jacobi(s, a, b, np.cos(th)); out[j+K, k+K] = v if j >= k else (-1)**(j-k)*v
    return out
def gram(n, K, symmetric):
    """matrix int_X prod t dy in an orthonormal basis of isotropic (symmetric) coefficient tensors"""
    N = 2*n+4; z, w = np.polynomial.legendre.leggauss(N); t = tmat(n, K, np.arccos(z)); W = 2*np.pi*n*(n+1)*w
    ks = [k for k in itertools.product(range(-K, K+1), repeat=4) if sum(k) == 0]
    if symmetric:
        cl = {}
        for k in ks: cl.setdefault(tuple(sorted(k)), []).append(k)
        reps = list(cl); M = np.zeros((len(reps), len(reps)))
        for a, p in enumerate(reps):
            for b, q in enumerate(reps):
                s = sum(np.prod([t[p[i]+K, r[i]+K] for i in range(4)], axis=0)@W for r in cl[q]); M[a, b] = s*np.sqrt(len(cl[p])/len(cl[q]))
        return (M+M.T)/2, reps, cl
    I = np.array(ks)+K; A = [t[I[:, i]][:, I[:, i]] for i in range(4)]; M = (A[0]*A[1]*A[2]*A[3])@W
    return (M+M.T)/2, ks, None
if __name__ == "__main__":
    # check of the signs against the recurrence (2.4) and the starting values (2.5)
    n, K = 12, 4; th = np.array([.4, 1.3, 2.5]); t = tmat(n, K, th); nb = np.sqrt(n*(n+1)); al = lambda k: np.sqrt((n+k)*(n-k+1.)); e = 0
    for j in range(-K+1, K):
        for k in range(-K+1, K):
            e = max(e, np.abs(al(j+1)*t[j+1+K, k+K]+al(j)*t[j-1+K, k+K]-2*(j*np.cos(th)-k)/np.sin(th)*t[j+K, k+K]).max(),
                    np.abs(al(k+1)*t[j+K, k+1+K]+al(k)*t[j+K, k-1+K]-2*(j-k*np.cos(th))/np.sin(th)*t[j+K, k+K]).max())
    print("signs of t_jk: error in (2.4) %.1e, t_00 - P_n %.1e" % (e, np.abs(t[K, K]-eval_jacobi(n, 0, 0, np.cos(th))).max()))
    prog = {(40, 1): 74.23, (40, 2): 214.99, (40, 3): 445.74, (40, 4): 761.07, (80, 3): 555.06, (80, 4): 984.07, (160, 3): 664.02}
    print("  n  K   all tensors   program*(n+1)/n   symmetric tensors   symmetric/(K^3(1+log_+(n/K^2)))")
    for (n, K), v in prog.items():
        a = np.linalg.eigvalsh(gram(n, K, False)[0])[-1] if K <= 4 and (n, K) != (80, 4) else np.nan; s = np.linalg.eigvalsh(gram(n, K, True)[0])[-1]
        print("%4d %2d %12.2f %14.2f %16.2f %22.3f" % (n, K, a, v*(n+1)/n, s, s/(K**3*(1+max(np.log(n/K**2), 0)))), flush=True)
    print("(B) random isotropic symmetric A_k, |k_i| <= 2:  (||int Y||^2 - 576 |b|^2 n^2 log n)/n^2")
    rng = np.random.default_rng(3); g0 = gram(20, 2, True); reps, cl = g0[1], g0[2]
    for trial in range(3):
        A = {}
        for p in reps:
            q = tuple(sorted(-x for x in p)); A[p] = A[q] if q in A else rng.normal()       # real A_k = A_{-k}
        b = sum(A[p]*np.real(1j**(k[0]+k[1]-k[2]-k[3])) for p in reps for k in cl[p])/24
        row = []
        for n in (50, 100, 200, 400, 800):
            M = gram(n, 2, True)[0]; v = np.array([A[p]*np.sqrt(len(cl[p])) for p in reps]); val = 4*np.pi*n*(n+1)*(v@M@v)/24; row.append((val-576*b*b*n*n*np.log(n))/n**2)
        print("  b = %+.4f, 576 b^2 = %8.2f :" % (b, 576*b*b), " ".join("%9.3f" % r for r in row))
