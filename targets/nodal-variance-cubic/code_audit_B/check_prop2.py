"""Independent numerical test of the steps of Proposition 2 in blind_reconstruction_B.md (sphere).
(i)  identity and inequality (3.1): random projections P,Q in R^d, random symmetric t in Sym^4(ran P), s in Sym^4(ran Q):
     |<t,s>| <= |PQ|^2 |Q^(1) t| |P^(1) s|.
(ii) t_m = n^2 int w(b) sum_{|l|<=M} |d^n_{lm}(b)|^2 dsigma, w=min(1,C2 M^2/(n sin b)), C2=1: max_m t_m/(M^3(1+log+(n/M^2))) and, for M^2>n, max_m t_m/(M^2... ) = t_m/(M n)*(1/M)*M.
(iii) Lemma 1: sup over rho of mass{r<=rho}/(rho+M) for the modes |m|<=M (mass normalized to total 4 pi n^2/(2n+1))."""
import numpy as np, itertools
from scipy.linalg import eigh_tridiagonal
rng = np.random.default_rng(3); worst = 0
def sym4(B):                       # random symmetric tensor of order 4 in the range of the orthonormal columns of B
    k = B.shape[1]; c = rng.standard_normal((k,)*4); c = sum(np.transpose(c, p) for p in itertools.permutations(range(4)))/24
    return np.einsum('abcd,ia,jb,kc,ld->ijkl', c, B, B, B, B)
for tr in range(300):
    d = rng.integers(3, 8); a, b = rng.integers(1, d), rng.integers(1, d)
    P = np.linalg.qr(rng.standard_normal((d, a)))[0]; Q = np.linalg.qr(P[:, :1]@np.ones((1, b))*rng.choice([0, .7, 5])+rng.standard_normal((d, b)))[0]
    t, s = sym4(P), sym4(Q); PP, QQ = P@P.T, Q@Q.T
    lhs = abs((t*s).sum()); rhs = np.linalg.norm(PP@QQ, 2)**2*np.linalg.norm(np.einsum('ai,ijkl->ajkl', QQ, t))*np.linalg.norm(np.einsum('ai,ijkl->ajkl', PP, s))
    worst = max(worst, lhs/rhs)
print("(i) largest quotient in (3.1) over 300 random cases: %.4f (must be <= 1)" % worst)
for n in (64, 144, 256):
    k = np.arange(-n, n+1); off = 0.5*np.sqrt((n-k[:-1])*(n+k[:-1]+1.0)); w0, U = eigh_tridiagonal(np.zeros(2*n+1), off); w0 = np.round(w0)
    x, wt = np.polynomial.legendre.leggauss(1200); u = (x+1)/2; b = np.pi/2*u**2; db = np.pi/2*wt/2*2*u
    for M in (2, 4, 8, 16, 32):
        if M > n//4: continue
        V = U[n-M:n+M+1]; t = np.zeros(2*M+1)
        for bb, ww in zip(b, db):
            T2 = abs((V*np.exp(-1j*bb*w0))@V.T)**2; t += 2*2*np.pi*n*n*ww*np.sin(bb)*min(1, M*M/(n*np.sin(bb)))*T2.sum(0)
        print("(ii) n=%3d M=%2d  max t_m/(M^3(1+log+(n/M^2)))=%6.2f   max t_m/(M^2 n)=%6.2f" % (n, M, t.max()/(M**3*(1+max(0, np.log(n/M**2)))), t.max()/(M*M*n)))
from scipy.special import lpmv, gammaln
n = 200; th = (np.arange(200000)+.5)*np.pi/2/200000; dth = np.pi/2/200000; mx = 0
for M in (1, 4, 16, 40):
    for m in sorted({0, 1, M//2, M}):
        P = lpmv(m, n, np.cos(th))*np.exp(.5*(gammaln(n-m+1)-gammaln(n+m+1))); mass = 2*2*np.pi*n*n*np.cumsum(P*P*np.sin(th))*dth; r = n*np.sin(th)
        mx = max(mx, (mass/(r+M)).max())
print("(iii) n=200, M in {1,4,16,40}: sup mass{r<=rho}/(rho+M) = %.2f" % mx)
