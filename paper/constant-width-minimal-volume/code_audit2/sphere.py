"""Section 5 (evidence only): Lemma 5.2 for two families of functions psi_K with one-dimensional integrals (no grid in R^N); Lemma 5.1(iv) for random sets; growth of Pi_N."""
import numpy as np
from math import pi, sqrt, log, exp, cos, sin, lgamma
from scipy.special import gammaincc, gammainc, log_ndtr
from scipy.integrate import quad
rng = np.random.default_rng(2)


def report(name, N, g, delta, t):    # t = right derivative of g at 0, exact formula         # g(s) = log gamma_N{psi >= -s}
    v = exp(g(0)); l0 = -g(-1); l = 9/(2*delta**2)+N/2*log(2*pi*N); S = np.linspace(-2, 6, 81)
    conc = min(g(a)-(g(a-.1)+g(a+.1))/2 for a in S); f = lambda s: t*exp(max(g(s)-t*s, -700)); B = sum(quad(f, a, b, limit=200)[0] for a, b in zip([-60, -20, -8, -3, 0, 1, 5, 20], [-20, -8, -3, 0, 1, 5, 20, 400]))
    ok = B <= 10*(N+l+1)**2*v and t <= l0 and log(1/v) <= l0 <= l and conc > -1e-9
    print('  %-34s N = %3d: v = %.2e, t = %7.3f, log(1/v) = %7.3f, l_0 = %8.3f, l = %8.1f; E e^{t psi}/v = %7.3f <= %.1e: %s' % (name, N, v, t, log(1/v), l0, l, B/v, 10*(N+l+1)**2, ok), flush=True); assert ok


print('Lemma 5.2:')
for N in (3, 10, 50): report('orthant, w = pi/2, psi = min y_i', N, lambda s: N*float(log_ndtr(s)), 1/sqrt(N), 2*N/sqrt(2*pi))
def ball(N, w):        # K = ball of radius w/2 about p: psi(y) = |y| f(theta), f = cos(min(theta+w/2, pi))-cos w
    T = (np.arange(40000)+.5)*pi/40000; W = np.sin(T)**(N-2); W /= W.sum(); f = np.cos(np.minimum(T+w/2, pi))-cos(w); pos, neg = f > 0, f <= 0
    def G(s):
        if s <= 0: return float(np.sum(W[pos]*gammaincc(N/2, (s/f[pos])**2/2)))
        return float(W[pos].sum()+np.sum(W[neg]*gammainc(N/2, (s/np.minimum(f[neg], -1e-300))**2/2)))
    return lambda s: log(max(G(s), 1e-300))
for N, w in ((3, 1.), (3, 1.4), (10, 1.), (30, 1.2)): g = ball(N, w); report('ball of radius w/2, w = %.1f' % w, N, g, cos(w/2)-cos(w), sin(w/2)**(N-2)*exp(lgamma(N/2)-lgamma((N-1)/2))/sqrt(pi)/sin(w)*exp(lgamma((N-1)/2)-lgamma(N/2))/sqrt(2)/exp(g(0)))
low = 9
for N in (3, 4, 6):
    for c in (0., .3, .7):
        for _ in range(15):
            P = []
            for _ in range(4000):                       # greedy: random points with scalar products >= c
                z = rng.normal(size=N); z /= np.linalg.norm(z)
                if P and rng.random() < .8: z = P[0]+z*rng.random()*2; z /= np.linalg.norm(z)
                if all(z@q >= c for q in P): P.append(z)
                if len(P) > 40: break
            P = np.array(P); lam = np.ones(len(P))/len(P)
            for _ in range(3000): z = lam@P; i = np.argmin(P@z); s = P[i]-z; g = max(0, min(1, -(z@s)/(s@s+1e-300))); lam *= 1-g; lam[i] += g
            z = lam@P; low = min(low, (P@(z/np.linalg.norm(z))).min()-c-(1-c)/(2*(N+1)))
print('Lemma 5.1(iv): smallest value of min_q <p,q> - c - (1-c)/(2(N+1)) for 135 random sets with all scalar products >= c: %.4f > 0' % low); assert low > 0
Pi = lambda N, c: 10*(N+1+18*(N+1)**2/(1-c)**2+N/2*log(2*pi*N))**2
print('Pi_N^(1/N) for c = 1/2:', ', '.join('N = %d: %.4f' % (N, Pi(N, .5)**(1/N)) for N in (10, 100, 1000, 10**4, 10**6)))
B = lambda n, r: quad(lambda x: (np.sin(x)/np.sin(r))**(n-1), 0, r, limit=400)[0]*exp(lgamma((n+1)/2)-lgamma(n/2))/sqrt(pi)*np.sin(r)**(n-1)
print('normalized measure of a ball of radius .9 in S^n, n-th root divided by sin .9:', ', '.join('n = %d: %.5f' % (n, B(n, .9)**(1/n)/np.sin(.9)) for n in (10, 100, 1000)))
