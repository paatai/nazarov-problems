# Evidence only: the dilated-max majorant chain of Sec. 4 (I2) for one bump.
# d^(nu)_k = h psi((k/n - x0)/w); d^(l)_i = A_n max{d^(l+1)_k : |k-2i|<=R_n}, n=2^l, A_n=1/(1-2n^-2), R_n=ceil(2 sqrt(n ln n)).
# Check: sum_i H_{2n,n}(k,i) d^(l)_i >= d^(l+1)_k for all k (consistency), and report the per-bump moment sum S(p).
import numpy as np
from math import comb, ceil, sqrt, log, exp
from scipy.stats import hypergeom, binom

r = 2; alpha = 0.6
psi = lambda z: np.where(np.abs(z) < 1, (1 - z*z)**(r+1), 0.0)
nu = 12; N = 2**nu; w = 2.0/sqrt(N); x0 = 0.43; h = w**(2*alpha)
d = {nu: h*psi((np.arange(N+1)/N - x0)/w)}
for l in range(nu-1, 1, -1):
    n = 2**l; A = 1/(1 - 2/n**2); R = ceil(2*sqrt(n*log(n))); up = d[l+1]
    d[l] = np.array([A*max(up[k] for k in range(max(0, 2*i-R), min(2*n, 2*i+R)+1)) for i in range(n+1)])
worst = np.inf
for l in range(2, nu):
    n = 2**l
    for k in range(2*n+1):
        i = np.arange(max(0, k-n), min(k, n)+1)
        el = np.dot(hypergeom.pmf(i, 2*n, k, n), d[l][i])
        if d[l+1][k] > 0: worst = min(worst, el/d[l+1][k])
        assert el >= d[l+1][k]*(1-1e-12), (l, k)
print("min ratio elevated/next over support:", round(worst, 4), "(>=1 required)")
print("max coefficient / h at each level:", [round(d[l].max()/h, 3) for l in range(2, nu+1)])
def S(p):
    s = 2**0*0 + 1*max(d[2]) + 2**alpha*max(d[2])          # levels n=1,2 (constant)
    for l in range(2, nu):
        n = 2**l; s += 2**(l*alpha)*np.dot(d[l], binom.pmf(np.arange(n+1), n, p))
    return s
for p in [x0, x0+0.02, x0+0.05, x0+0.1, x0+0.2, 0.9]:
    dist = abs(p-x0)
    print(f"p={p:.3f} d={dist:.3f} S(p)={S(p):.4f}  h*N^alpha={h*N**alpha:.3f}  (N d^2)^-alpha={(N*max(dist,1e-9)**2)**-alpha:.4f}")
