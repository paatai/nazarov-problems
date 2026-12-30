# Curated by Paata Ivanisvili
# (1) Remark 6 of the text: H = J = 0, tau = reflections of countably many intervals with ONE point of accumulation, lengths ~ k^{-p}.
#     Lower bound for s: bumps on the first n intervals, phi = 0 on the rest (inside V).  Upper bound: the rest of the circle free.
# (2) Winding numbers of the curves P^t(u_0,.) for a Cantor comb (injectivity, part (a)).
import numpy as np
from span_bounds import build, span, cantor, matrix, cantor_self
def countable(p, n):
    big = np.arange(1, 400001.)**(-p); tot = big.sum()+(400000.5)**(1-p)/(p-1); x = np.r_[0, np.cumsum(big[:n])]/tot*2*np.pi
    gaps = list(zip(x[:-1], x[1:])); rest = [[(x[-1], 2*np.pi)]]; M, g = 24, .4          # 32 nodes in every half interval, the smallest one 3e-10
    B = []
    for free, sub in ((False, 1), (True, 60)):
        B.append(span(*build(gaps, rest, M+8, free, sub, g))[0])
    return B
if __name__ == "__main__":
    r, n, k = .4, 5, 2; gaps, arcs = cantor(r, n); fine = []
    for x in arcs:
        g = [x]
        for _ in range(k): g = [y for x0, x1 in g for y in ((x0, x0+r*(x1-x0)), (x1-r*(x1-x0), x1))]
        fine.append(g)
    a, b, B = build(gaps, fine, 8, False); L = b-a; T = matrix(a, b); i = np.arange(len(a)-2**(n+k), len(a)); T[i, i] = (cantor_self(r)-np.log(L[i]))/np.pi
    K = B.T @ T @ B; N = np.arange(1, 1201); F = (np.exp(1j*np.outer(N, b))-np.exp(1j*np.outer(N, a)))/(1j*N[:, None]*L[None]); coef = []
    for R in (-(np.cos(a)-np.cos(b))/L, (np.sin(b)-np.sin(a))/L):
        ch = 2*B @ np.linalg.solve(K, B.T @ R); m = F @ ch                         # m_n = int phi' e^{inv} dv = -i n int phi e^{inv}
        al = 1j*m/(np.pi*N); coef.append(al-(N == 1)*(1 if not coef else 1j))   # phi = Re sum al_n e^{-inv}
    P, Q = coef[0], 1j*coef[1]                                            # Q = i(x_{pi/2}+ip)
    print("Cantor comb, ratio 0.4: a_1(P) = %.4f%+.1ei, a_1(Q) = %.4f%+.1ei, sum n|a_n|^2 (exact 1, area 0): %.4f, %.4f; (1/2pi)D(P-Q) = %.4f" % (P[0].real, P[0].imag, Q[0].real, Q[0].imag, (N*abs(P)**2).sum(), (N*abs(Q)**2).sum(), (N*abs(P-Q)**2).sum()/2))
    rng = np.random.default_rng(1); z = rng.uniform(-2.2, 2.2, 3000)+1j*rng.uniform(-2.2, 2.2, 3000); v = np.linspace(0, 2*np.pi, 24001); u0 = .01
    for t in (0, np.pi/4, np.pi/2):
        c = (P+Q)/2+np.exp(2j*t)*(P-Q)/2; w = np.exp(u0+1j*v)
        for m_, cc in zip(N, c): w = w+cc*np.exp(-m_*(u0+1j*v))
        W = [int(np.rint(np.angle((w[1:]-s)/(w[:-1]-s)).sum()/(2*np.pi))) for s in z]; val, cnt = np.unique(W, return_counts=True)
        print("  t = %.2f: winding numbers of P^t(0.01,.) at 3000 random points:" % t, dict(zip(val.tolist(), cnt.tolist())), " box of the curve: %.3f x %.3f" % (np.ptp(w.real), np.ptp(w.imag)), flush=True)
    for p in (2., 1.5):
        for n in (5, 10, 20, 40): print("lengths k^-%.1f, first %2d intervals: %.4f <= s <= %.4f" % ((p, n)+tuple(countable(p, n))), flush=True)
