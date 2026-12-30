# Curated by Paata Ivanisvili
# Own test of Lemma 2.1 of the text R2.  S_l(eta) = A(a+M)+A(a+N)-A(a)-A(a+M+N), A(x) = Im log Gamma(x+i eta), a = l/2, M = (s-1)/2, N = (d-s+1)/2.
# b_l > 0 for all xi != 0 if and only if 0 < S_l < pi (mod 2 pi) for all eta > 0.
import numpy as np
from scipy.special import loggamma, gamma
pi = np.pi
eta = np.concatenate([np.logspace(-4, 0, 400), np.linspace(1, 60, 3000), np.logspace(np.log10(60), 4, 300)])
def S(d, s, l, e=eta):
    a, M, N = l/2, (s-1)/2, (d-s+1)/2
    A = lambda x: loggamma(x + 1j*e).imag if x > 0 else loggamma(1 + 1j*e).imag - pi/2   # log Gamma(i eta) = log Gamma(1+i eta) - log(i eta)
    return A(a+M) + A(a+N) - A(a) - A(a+M+N)
def ext(d, s, L=12):
    hi = [(S(d, s, l).max(), l) for l in range(L)]; lo = min(S(d, s, l).min() for l in range(L))
    m, l = max(hi); return m, l, lo
if __name__ == '__main__':
    print('1. sup over s of max_{l<12, eta} S_l - pi, by dimension (s in (1,d-1), step 0.05)')
    for d in list(range(3, 23)):
        best = max((ext(d, s)[0] - pi, s, ext(d, s)[1]) for s in np.arange(1.05, d-1.001, 0.05))
        print('   d = %2d: max S - pi = %+.4f at s = %.2f, l = %d; %s' % (d, best[0], best[1], best[2], 'positive form' if best[0] < 0 else 'FORM NOT POSITIVE for some s'))
    print('2. border of (C): s = 5 and s = d-3 in large dimensions')
    for d in (16, 20, 30, 50, 100, 400):
        a, b = ext(d, 5.0), ext(d, d-3.0)
        print('   d = %3d: s = 5: max S - pi = %+.5f (l = %d);  s = d-3: %+.5f (l = %d)' % (d, a[0]-pi, a[1], b[0]-pi, b[1]))
    print('3. for which s > 5 does positivity fail in dimension d?')
    for d in (20, 21, 24, 30, 50):
        bad = [s for s in np.arange(5.0, d-3+1e-9, 0.05) if ext(d, s, 4)[0] > pi]
        print('   d = %3d: ' % d + ('bad s from %.2f to %.2f' % (min(bad), max(bad)) if bad else 'none'))
    print('4. min of S_l over the grid (must be > 0):', min(ext(d, s)[2] for d in (3, 5, 8, 11, 15) for s in np.linspace(1.05, d-1.05, 9)))
    print('5. asymptotics of b_0 for large xi: b_0 xi^{d+1-s} and b_0(0)')
    for d, s in ((3, 1.5), (5, 3.5), (11, 6.5), (15, 8.0)):
        M, N = (s-1)/2, (d-s+1)/2; out = []
        for xi in (1e-3, 1., 10., 100., 1000.):
            e = xi/2; lg = loggamma(M+1j*e)+loggamma(-1j*e)-loggamma(N-1j*e)-loggamma(M+N+1j*e)
            out.append((-1j*xi*np.exp(lg)).real*max(1, xi)**(d+1-s))
        print('   d = %2d, s = %.1f: b_0(0) formula %.5g; values %s; limit 2^{2N} * 2MN = %.5g' % (d, s, 2*gamma(M)/gamma(N)/gamma(M+N), ' '.join('%.5g' % x for x in out), 2**(2*N)*2*M*N))
