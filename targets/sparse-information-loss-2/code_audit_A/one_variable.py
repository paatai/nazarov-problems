# Hostile audit A, test 3. Theorem 2(a), n=2, p=2: R_1 on L^2(|x_2|^{-1+eps}). After the Fourier transform in x_1 (frequency 1; the weight is homogeneous, so the norm does not
# depend on the frequency) R_1 is, up to a unimodular factor, the convolution with K_0(|t|)/pi in t=x_2. Logarithmic grid |t|=e^s, -8/eps<s<3.
# ||A_S||: for S = all dyadic squares of [0,1)^2 that touch the line x_2=1/2, tested on the indicator of the square.  Usage: python3 one_variable.py
import numpy as np
from scipy.special import k0, gamma
for eps in (.4, .2, .1, .05, .025, .0125):
    st = max(.1, .02/eps) if eps > .02 else .5; s = np.arange(-8/eps, 3, st)+st/2; t = np.exp(s); h = t*2*np.sinh(st/2); W = t**(-1+eps)
    def K(sg):   # kernel between t_i and sg*t_j; near the diagonal the logarithm is averaged over the cell
        D = np.abs(t[:, None]-sg*t[None]); X = k0(np.maximum(D, 1e-300))/np.pi
        if sg > 0:
            for i in range(len(t)):
                for j in (i-1, i, i+1):
                    if 0 <= j < len(t): q = t[j]+h[j]*(np.arange(40)+.5-20)/40; X[i, j] = np.mean(k0(np.maximum(np.abs(t[i]-q), 1e-300)))/np.pi
        return X
    P, M = K(1), K(-1); n = 0
    for A in (P+M, P-M):
        B = np.sqrt(W*h)[:, None]*A*np.sqrt(h/W)[None]; v = np.ones(len(t))
        for _ in range(60): v = B.T@(B@v); r = np.linalg.norm(v); v /= r
        n = max(n, np.sqrt(r))
    # [w]_{A_2} for |t|^{-1+eps} on (0,1): (1/eps)(1/(2-eps)); int (log_2(1/d))^2 w / int w over the square, d=|x_2-1/2|<1/2
    q = np.linspace(np.log(2), 60/eps, 400001); num = np.trapezoid((q/np.log(2))**2*np.exp(-eps*q), q); den = np.exp(-eps*np.log(2))/eps; low = np.sqrt(num/den)
    print(f'eps={eps:.4f}: ||R_1||={n:7.3f}  ||R_1||*eps^(1/2)={n*eps**.5:.3f}   ||A_S||>={low:8.2f}  ||A_S||*eps>={low*eps:.3f}   ||A_S||/||R_1||^2>={low/n**2:.3f}  ||A_S||/([w]^(1/2)||R_1||)>={low/n/np.sqrt(1/eps/(2-eps)):.3f}')
