# Curated by Paata Ivanisvili
# Proposition 8.1 on the line (there C_delta = 0): sum_j | int f (f*eta_j)(f*rho_j) dx | <= C |f|_inf^2 |f|_1, although each term is linear in the average with cancellation.
# f = bounded functions with oscillation at all scales; printed: the sum for an increasing number of scales, and for comparison sum_j int f |f*eta_j| (f*rho_j).
import numpy as np
def bump(v, a, b):
    y = (2*v-a-b)/(b-a); o = np.zeros_like(v); k = np.abs(y) < 1; o[k] = np.exp(1-1/(1-y[k]**2)); return o
N = 2**20; x = np.arange(N)/N                       # period 1
fr = np.fft.fftfreq(N, 1/N)
def conv(ker, F): return np.fft.ifft(np.fft.fft(ker)/N*F).real
d = np.minimum(x, 1-x)
def family(kind):
    ks = np.arange(1, 17)
    if kind == 'logistic of lacunary series': return 1/(1+np.exp(-3*sum(np.cos(2*np.pi*(2**k*x+.37*k*k)) for k in ks)/2))
    if kind == 'clipped random walk':
        g = np.zeros(N); rng = np.random.default_rng(2)
        f = np.full(1, .5)
        for k in range(20):
            f = np.repeat(f, 2); s = rng.choice([-1, 1], len(f)//2); h = np.minimum(f[::2], 1-f[::2])*.7; f[::2] += s*h; f[1::2] -= s*h
        return f
    if kind == 'indicator of a Cantor type set, stages of ratio 0.9':
        f = np.ones(N)
        for k in range(1, 17): f *= ((x*2**k) % 1) < 1-.35/k
        return f
for kind in ('logistic of lacunary series', 'clipped random walk', 'indicator of a Cantor type set, stages of ratio 0.9'):
    f = family(kind); F = np.fft.fft(f); tot = 0; ab = 0; row = []; rowa = []
    for j in range(5, 17):
        t = 2.**(-j); a, b = bump(d/t, .5, 2.), bump(d/t, 1., 3.); eta = a/(a.sum())-b/(b.sum()); eta *= N; rho = bump(d/t, .5, 2.); rho *= N/rho.sum()
        U, n = conv(eta, F), conv(rho, F); tot += abs((f*U*n).mean()); ab += (f*np.abs(U)*n).mean(); row.append(tot/f.mean()); rowa.append(ab/f.mean())
    print(kind, '\n    partial sums over j:            ', ' '.join('%.3f' % v for v in row), '\n    with absolute values inside:    ', ' '.join('%.3f' % v for v in rowa))
