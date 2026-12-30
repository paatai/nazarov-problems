# Curated by Paata Ivanisvili
# Non-vacuous test of the mechanism of S6: the proof uses only real-analyticity of p, so take trigonometric sums p
# with more than m+1 terms (then V > m log 4 is possible) and look at the maximum point (a,b).
import numpy as np
rng = np.random.default_rng(11)
th = (np.arange(3000)+0.5)/3000*np.pi/2; s2 = np.sin(th)**2
def run(phi, m, rmax):
    rho = np.exp(np.linspace(np.log(2e-2), np.log(rmax), 700))
    h = phi(rho) - m*np.log(rho)
    f = phi(np.outer(rho, s2)).mean(axis=1) - m*np.log(rho/4)
    hs = np.maximum.accumulate(h[::-1])[::-1]; D = hs - f
    i = int(np.argmax(D)); j = i + int(np.argmax(h[i:]))
    lo, hi = rho[max(j-1, i)], rho[min(j+1, len(rho)-1)]
    for _ in range(60):                      # golden-type refinement of beta for fixed rho_i
        a1 = lo+(hi-lo)/3; a2 = hi-(hi-lo)/3
        if phi(a1)-m*np.log(a1) < phi(a2)-m*np.log(a2): lo = a1
        else: hi = a2
    b = (lo+hi)/2; dl = 1e-5*b
    return D[i], rho[i], b, (phi(b+dl)-phi(b-dl))/(2*dl)*b/m, i, j, len(rho)
n = eq = 0; worst = 0
for t in range(300):
    m = int(rng.integers(1, 4)); d = m + int(rng.integers(1, 4))
    al = rng.uniform(0, 2*np.pi, d); et = rng.uniform(0.05, 0.6, d)
    phi = lambda y: 0.5*sum(np.log(np.cosh(e)-np.cos(np.asarray(y)-a)) for a, e in zip(al, et))
    V, r, b, sl, i, j, N = run(phi, m, 30.0)
    if V >= 0 and 2 < i and j < N-3:
        n += 1; eq += (i == j)
        worst = max(worst, abs(sl-1))
        if n <= 8: print('m', m, 'terms', d+1, 'V-m log 4 = %.4f' % V, 'e-a = %.4f' % r, 'e-b = %.4f' % b, 'quotient -(log|p|)\'(b)(e-b)/m = %.6f' % sl)
print('cases V >= m log 4 with interior maximum:', n, ' with a = b on the grid:', eq, ' largest |quotient-1|:', worst)
