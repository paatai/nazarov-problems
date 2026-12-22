"""Curated by Paata Ivanisvili.  Tests of Lemma 2.3, Lemma 2.4 and of the bound of Erdelyi, Magnus and Nevai (evidence only)."""
import numpy as np, mpmath as mp
from scipy.special import eval_jacobi, gammaln, roots_legendre, j0
# --- Lemma 2.4: D tau <= C K^(9/2) n^(-1/2);   tau = average of ||Pi_x Pi_y^*||^3 with the angles of both frames averaged out (norm does not depend on them)
def dmat(n, K, th):
    k = np.arange(-K, K+1); M = np.zeros((len(th), 2*K+1, 2*K+1)); t = np.cos(th)
    for i, a in enumerate(k):
        for j, b in enumerate(k):
            al, be = abs(a-b), abs(a+b); m = n-max(abs(a), abs(b)); lc = .5*(gammaln(m+1)+gammaln(m+al+be+1)-gammaln(m+al+1)-gammaln(m+be+1)); s = 1 if b >= a else (-1)**(a-b)
            M[:, i, j] = s*np.exp(lc)*np.sin(th/2)**al*np.cos(th/2)**be*eval_jacobi(m, al, be, t)
    return M
print("Lemma 2.4: D tau n^(1/2) (bounded in n) and the same divided by K^(9/2)")
for K in (1, 3, 6, 12):
    out = []
    for n in (50, 200, 600):
        x, w = roots_legendre(6*n); th = np.arccos(x); M = dmat(n, K, th); nor = np.linalg.norm(M, 2, axis=(1, 2)); hs = (M**2).sum((1, 2)); D = 2*n+1
        out.append((D*(w/2*nor**3).sum()*np.sqrt(n), (w/2*hs).sum()*D/(2*K+1)**2, nor.max()))
    print("  K=%2d:" % K, "  ".join("%.2f" % o[0] for o in out), "  /K^4.5: %.4f" % (out[-1][0]/K**4.5), "  check avg ||.||_HS^2 D/d^2 =", ["%.6f" % o[1] for o in out], " max norm", ["%.4f" % o[2] for o in out])
# --- (EMN94): max sqrt(1-t^2) w p_m^2 against 2e(2+sqrt(al^2+be^2))/pi
worst = 0
for al in (0, 1, 3, 8, 20):
    for be in (0, 2, 5, 20):
        for m in (0, 1, 2, 5, 20, 60):
            t = np.cos(np.linspace(1e-4, np.pi-1e-4, 20001)); lh = (al+be+1)*np.log(2)-np.log(2*m+al+be+1)+gammaln(m+al+1)+gammaln(m+be+1)-gammaln(m+1)-gammaln(m+al+be+1)
            v = (np.sqrt(1-t*t)*np.exp(al*np.log(1-t)+be*np.log(1+t)-lh)*eval_jacobi(m, al, be, t)**2).max(); worst = max(worst, v/(2*np.e*(2+np.hypot(al, be))/np.pi))
print("Erdelyi-Magnus-Nevai bound: largest ratio left side / right side %.3f (<1)" % worst)
# --- Lemma 2.3: size of lambda_k on the disc of radius R: lambda_k(r)^2 = 1/(2 pi) int P_n(1-2 s^2 sin^2(phi/2)) e^(-ik phi)
for n in (400,):
    nu = np.sqrt(n*(n+1)); P = lambda c: mp.legendre(n, c)
    for R in (2, 8):
        s = np.sin(R/nu); N = 512; ph = 2*np.pi*np.arange(N)/N; vals = np.array([float(P(1-2*s*s*np.sin(p/2)**2)) for p in ph]); c = np.fft.fft(vals).real/N; k0 = next(k for k in range(N//2) if c[k] < 1e-13); print("Lemma 2.3, n=%d, R=%d: lambda_k(R)^2 drops below 1e-13 at k=%d; J_k(R)^2 at k=R: %.2e" % (n, R, k0, c[R]))
