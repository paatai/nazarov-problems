"""Statement E (classical Cantor measure): the facts used in the proof.  x = sum x_i 3^-i with digits 0,1."""
import numpy as np
from math import log
rng = np.random.default_rng(7)
def xi(s):                      # odd, 1-periodic; 0 on [0,1/6], 1 on (1/6,1/2)
    u = s-np.round(s); return np.where(np.abs(u) > 1/6, np.sign(u), 0.0)
def Theta(L, s):
    v = sum(xi(3.0**(i-1)*s) for i in range(1, L+1))/L
    return np.where(np.abs(s) < 0.5, v, 0.0)

# 1. Theta_L(3^k (x-y)) = (1/L) sum_{i<=L} (x_{k+i}-y_{k+i}) if x,y agree in the first k digits, and 0 otherwise
n = 30; w = 3.0**-np.arange(1, n+1); bad = 0; tot = 0
for k in (0, 1, 2, 3):
    for L in (1, 2, 4, 6):
        X = rng.integers(0, 2, (40000, n)); Y = rng.integers(0, 2, (40000, n))
        same = rng.random(40000) < .7; Y[same, :k] = X[same, :k]
        agree = (X[:, :k] == Y[:, :k]).all(1); beta = np.where(agree, (X[:, k:k+L]-Y[:, k:k+L]).mean(1), 0.0)
        val = Theta(L, 3.0**k*((X-Y)@w)); bad += (np.abs(val-beta) > 1e-9).sum(); tot += len(val)
print('1. pairs tested %d, violations of the digit formula: %d' % (tot, bad))

# 2. I_j = int_0^{3^j/2} xi(s) ds/s decreases to log 2;  c_L = mean of I_0..I_{L-1} >= log 2
def I(j):
    K = (3**j-1)//2; k = np.arange(0, K+1.0)
    return np.log((k+.5)/(k+1/6)).sum()-np.log((k[:-1]+5/6)/(k[:-1]+.5)).sum()
v = [I(j) for j in range(0, 12)]
print('2. I_0..I_4 =', np.round(v[:5], 6), ' I_11 - log 2 = %.1e' % (v[-1]-log(2)), ' decreasing:', all(np.diff(v) < 0))

# 3. critical pairs: if 3^k(x-y) is within 3^-(L+q) of 3^-L(1/2+Z), the digits k+L+1..k+L+q of x are equal, and those of y are equal
viol = cnt = 0
for (k, L, q) in ((0, 1, 2), (1, 2, 3), (2, 2, 4), (0, 3, 3)):
    X = rng.integers(0, 2, (200000, n)); Y = rng.integers(0, 2, (200000, n))
    f = rng.random(200000) < .5; b = rng.integers(0, 2, 200000); X[f, k+L:k+L+q] = b[f, None]; Y[f, k+L:k+L+q] = 1-b[f, None]
    s = 3.0**(k+L)*((X-Y)@w); near = np.abs(np.abs(s-np.round(s))-.5) < 3.0**-q
    ex = X[:, k+L:k+L+q]; ey = Y[:, k+L:k+L+q]; ok = (ex == ex[:, :1]).all(1) & (ey == ey[:, :1]).all(1)
    viol += (near & ~ok).sum(); cnt += near.sum()
print('3. critical pairs %d, violations %d' % (cnt, viol))

# 4. bound |(B f,g)| <= ||X|| |f|_oo |g|_oo L^{-1/2}, B = (1/L) sum [P_{k+i}, Delta_k X], random X on level-9 functions
n = 9; D = np.array([[(a >> (n-1-i)) & 1 for i in range(n)] for a in range(2**n)]); N = 2**n; worst = 0
for t in range(12):
    A = rng.normal(size=(N, N)) if t % 2 else np.array([[0 if a == b else 1/(a-b) for b in range(N)] for a in range(N)])
    A = A/np.linalg.norm(A, 2)
    for k in (0, 2, 4):
        L = n-k; blk = (D[:, None, :k] == D[None, :, :k]).all(2); dig = (D[:, None, k:]-D[None, :, k:]).mean(2)
        B = A*blk*dig; f = np.sign(rng.normal(size=N)) if t > 3 else np.ones(N); g = np.sign(B@f)
        worst = max(worst, abs(g@B@f)/N*np.sqrt(L))
print('4. largest |(B f,g)| sqrt(L)/(||X|| |f| |g|) = %.3f (must be <= 1)' % worst)
