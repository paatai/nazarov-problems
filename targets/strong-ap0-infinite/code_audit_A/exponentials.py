# Curated by Paata Ivanisvili
# Independent checks of Lemmas 4-7 (hostile audit A): exponentials e^{iks} in L^2(|cot(s/2)|^beta ds/2pi).
import numpy as np
from scipy.linalg import toeplitz, eigh
from scipy.integrate import quad
def coef(beta, N):           # hat w(n) = (1/2) sec(pi beta/2) [z^n] ((1+z)/(1-z))^beta, n >= 1; hat w(0) = sec(pi beta/2)
    a = np.array([1.]+[0.]*(N-1)); b = a.copy()
    for n in range(1, N): a[n] = a[n-1]*(beta-n+1)/n; b[n] = b[n-1]*(beta+n-1)/n
    g = np.convolve(a, b)[:N]/2; g[0] = 1; return g/np.cos(np.pi*beta/2)
print("Lemma 4: (1/2pi) int w by quadrature versus sec(pi beta/2); first coefficients by quadrature versus the formula")
for beta in (.1, .5, .9):
    I = lambda n: (quad(lambda s: np.cos(n*s)/np.tan(s/2)**beta, 0, np.pi/2, limit=500, weight=None)[0]+quad(lambda s: np.cos(n*s)*np.tan((np.pi-s)/2)**beta, np.pi/2, np.pi, limit=500)[0])/np.pi
    print(f"  beta={beta}: {I(0):.6f} {1/np.cos(np.pi*beta/2):.6f};  n=1..3 "+" ".join(f"{I(n):.5f}/{coef(beta, 5)[n]:.5f}" for n in (1, 2, 3)))
print("Lemma 5 and Lemma 6: max_m ||P_m||^2 / Q, increasing to 1 with N;  max_k g0 (G^-1)_kk / Q")
for beta in (.1, .3, .5, .7, .9):
    row = []
    for N in (8, 32, 128, 512):
        G = toeplitz(coef(beta, N)); Gi = np.linalg.inv(G); Q = 1/np.cos(np.pi*beta/2)**2; best = 0
        for m in sorted(set([1, N//8, N//4, N//2, 3*N//4, N-1])):
            if 1 <= m < N: L = np.linalg.cholesky(G[:m, :m]); best = max(best, np.linalg.eigvalsh(L.T@Gi[:m, :m]@L)[-1])
        row.append(f"{best/Q:.4f}, {G[0,0]*Gi.diagonal().max()/Q:.4f}")
    print(f"  beta={beta}:  "+"   |   ".join(row))
print("Lemma 7: smallest ratios left/right of (8.2), (8.3), (8.5) and largest ratio of (8.4) over beta in (0,1) and N=2..1024")
r2 = r3 = r5 = 9e9; r4 = 0
for beta in np.linspace(.01, .99, 50):
    g = coef(beta, 1024)
    for N in (2, 3, 4, 5, 8, 16, 33, 64, 200, 512, 1024):
        k = np.arange(1, N); one = N*g[0]+2*np.sum((N-k)*g[1:N]); alt = N*g[0]+2*np.sum((-1.)**k*(N-k)*g[1:N])
        r2 = min(r2, one/((4/np.pi**2)*2**(-beta)*N**(1+beta)/(1-beta))); r3 = min(r3, one/((2/np.pi**2)*N**beta*N*g[0]))
        r4 = max(r4, alt/(2*N**(1-beta)/(1-beta))); r5 = min(r5, one/alt/(N**(2*beta)/np.pi**2))
print(f"  (8.2) >= 1: {r2:.4f};  (8.3) >= 1: {r3:.4f};  (8.4) <= 1: {r4:.4f};  (8.5) >= 1: {r5:.4f}")
print("growth of the unconditional constant: log-log slope of the alternating multiplier norm between N=256 and N=1024, against beta(Q)")
for beta in (.1, .3, .5, .7, .9):
    v = []
    for N in (256, 1024):
        G = toeplitz(coef(beta, N)); S = (-1.)**np.arange(N); v.append(np.sqrt(eigh(S[:, None]*G*S[None], G, eigvals_only=True, subset_by_index=[N-1, N-1])[0]))
    print(f"  beta={beta}: slope {np.log(v[1]/v[0])/np.log(4):.4f}; norm at N=1024 {v[1]:.3f}, N^beta/pi={1024**beta/np.pi:.3f}")
