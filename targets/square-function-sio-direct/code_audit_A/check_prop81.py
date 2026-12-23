# Curated by Paata Ivanisvili
# Proposition 8.1 on the line (there C_delta = 0): sum_j | int f (f*eta_j)(f*rho_j) dx | <= C |f|_inf^2 |f|_1, although each term is linear in the average with cancellation.
# Printed for functions with J active scales; for comparison the quadratic sum and sum_j int f |f*eta_j| (f*rho_j), which grows like J^{1/2}.
import numpy as np
def bump(v, a, b):
    y = (2*v-a-b)/(b-a); o = np.zeros_like(v); k = np.abs(y) < 1; o[k] = np.exp(1-1/(1-y[k]**2)); return o
N = 2**20; x = np.arange(N)/N                       # period 1
fr = np.fft.fftfreq(N, 1/N)
def conv(ker, F): return np.fft.ifft(np.fft.fft(ker)/N*F).real
d = np.minimum(x, 1-x)
print('f = logistic function of a lacunary series with J active frequencies: totals over all scales')
for J in (2, 4, 8, 16):
    f = 1/(1+np.exp(-1.5*np.sqrt(8/J)*sum(np.cos(2*np.pi*(2**k*x+.37*k*k)) for k in range(1, J+1)))); F = np.fft.fft(f); tot = ab = sq = 0
    for j in range(0, 19):
        t = 2.**(-j)/4; a, b = bump(d/t, .5, 2.), bump(d/t, 1., 3.); eta = (a/a.sum()-b/b.sum())*N; rho = bump(d/t, .5, 2.); rho *= N/rho.sum()
        U, n = conv(eta, F), conv(rho, F); tot += abs((f*U*n).mean()); ab += (f*np.abs(U)*n).mean(); sq += (f*U*U).mean()
    print('  J=%2d: sum_j |int f U_j n_j| = %.4f   sum_j int f U_j^2 = %.4f   (absolute value inside: %.4f)' % (J, tot, sq, ab))
