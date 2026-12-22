# Curated by Paata Ivanisvili
# H(alpha) = int W log|a|^2 dtheta/2pi from local terms; c = Fourier coefficients W_{-M},...,W_M. Used by check_line.py.
import numpy as np
def mul(a, b): return np.array([np.dot(a[:k+1], b[k::-1]) for k in range(len(a))])
def H(al, c):
    M = len(c)//2; f = np.zeros(M+1, complex); tot = 0.
    for x in al[::-1]:
        zf = np.concatenate([[0], f[:-1]]); u = np.conj(x)*zf
        inv = np.zeros(M+1, complex); inv[0] = 1; lg = np.zeros(M+1, complex)
        for k in range(1, M+1):
            inv[k] = -np.dot(u[1:k+1], inv[k-1::-1]); lg[k] = u[k]-sum(j*lg[j]*u[k-j] for j in range(1, k))/k
        tot += -c[M].real*np.log(1-abs(x)**2)+2*np.dot(c[M-1::-1], lg[1:]).real
        num = zf.copy(); num[0] += x; f = mul(num, inv)
    return tot
