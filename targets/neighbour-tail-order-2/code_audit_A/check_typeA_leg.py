# Curated by Paata Ivanisvili
# Hostile audit of N066 T3, 7.8 (type A, points (sl)): slow leg through the "ghost" of a degenerate critical point. X(z)=z-conj(phi(z)), phi cubic polynomial
# (f=exp(int phi)), phi'(0)=1: slow direction = real axis. The trajectory is computed backward (it is attracted transversally in this direction).
# h=exp(zeta u), V~(r)=-int_r^{that} dV, that = a time deep in the ghost. Claims: sign Q(h,h) = sign Im y at the maximum of J_zeta (y=zeta X), Q close to the main
# term int a^2 |y|^2/|y-2|^2 (Im y+c_I) dr, and cross terms Q(h_j,h_l) of two separated zeta are small.
import numpy as np, numba as nb, sys
from multiprocessing import Pool
@ nb.njit
def back(c, z, dt, n):
    def X(z): return z - np.conj(((c[3] * z + c[2]) * z + c[1]) * z + c[0])
    out = np.empty(n + 1, np.complex128); out[n] = z
    for i in range(n, 0, -1):
        a = X(z); b = X(z - dt / 2 * a); d = X(z - dt / 2 * b); e = X(z - dt * d); z = z - dt / 6 * (a + 2 * b + 2 * d + e); out[i - 1] = z
        if abs(z) > .35: return out[i - 1:]
    return out[:0]
@ nb.njit
def rec(g, fac, dt):
    n = len(g); W = np.zeros(n, np.complex128); v = 0j
    for i in range(n - 2, -1, -1): v = fac[i] * (v - dt / 2 * g[i + 1]) - dt / 2 * g[i]; W[i] = v
    return W
def form(ys, Js, th, r, x, al, dt):      # ys: list of y_j(r), Js: J_j-max, th: phases Im(zeta u); returns Q matrix and main terms
    J = len(ys); n = len(r); W = np.zeros((J, n), complex); cur = [y / x * np.exp(j + 1j * t) for y, j, t in zip(ys, Js, th)]    # w^{1/2} V~'
    lr = np.log(x)
    for j in range(J):
        W[j] = rec(cur[j], np.exp(-dt + np.diff(lr)), dt)          # factor (w(r_i)/w(r_{i+1}))^{1/2} = e^{-dt} x_{i+1}/x_i
    Q = np.array([[np.sum((np.conj(W[a]) * cur[b] - W[b] * np.conj(cur[a])) / 2j + np.conj(W[a]) * W[b] * al) * dt for b in range(J)] for a in range(J)])
    main = np.array([np.sum(np.exp(2 * j) / x ** 2 * abs(y) ** 2 / abs(y - 2) ** 2 * (y.imag + al)) * dt for y, j in zip(ys, Js)]); return Q, main
def job(arg):
    seed, lg = arg; rng = np.random.default_rng(seed); La = 10 ** lg; k2 = rng.uniform(.6, 2.); eps = 1e-14
    c = np.array([-eps, 1., -k2 + 1j * rng.normal() * .5, .5 * (rng.normal() + 1j * rng.normal())]); dt = .02; n = int(12 * La ** .5 / dt) + 4000
    t1, t2 = rng.uniform(.1, 1.2, 2) * rng.choice([-1, 1], 2); a_max = max(La * np.cos(t1), 1.5 * La * np.cos(t2)); a_min = min(La * np.cos(t1), 1.5 * La * np.cos(t2))
    G = back(c, -(.4 / (a_max * k2)) ** .5 + 0j, dt, n)           # ends deep in the slow leg (speed .4/a_max), starts at |z|=.35
    if len(G) < 1000: return None
    X = G - np.conj(((c[3] * G + c[2]) * G + c[1]) * G + c[0]); x = abs(X); F = (3 * c[3] * G + 2 * c[2]) * G + c[1]; al = (F * X / np.conj(X)).imag; r = np.arange(len(G)) * dt; e = 1.
    zs = [La * np.exp(1j * t) * f / e for t, f in ((t1, 1.), (t2, 1.5))]; ys, Js, th, sg = [], [], [], []
    for z in zs:
        J = (z * (G - G[0])).real - r; i = J.argmax()
        if i < 200 or J.max() - J[-1] < 14 or J.max() - J[0] < 14: return None
        ys.append(z * X); Js.append(J - J.max()); th.append((z * (G - G[0])).imag); sg.append(np.sign(ys[-1][i].imag))
    Q, main = form(ys, Js, th, r, x, al, dt); d = np.diag(Q).real
    return [bool(np.sign(d[j]) == sg[j]) for j in (0, 1)], [d[j] / main[j] for j in (0, 1)], abs(Q[0, 1]) / np.sqrt(abs(d[0] * d[1])), [complex(ys[j][Js[j].argmax()]) for j in (0, 1)], round(La)
if __name__ == "__main__":
    for lg in (3., 4., 5., 6., 7.):
        with Pool(8) as P: R = [r for r in P.map(job, [(k, lg) for k in range(int(sys.argv[1]))], chunksize=1) if r]
        if not R: print("Lambda=1e%g: no case" % lg); continue
        a = np.array([x for r in R for x in r[1]]); q = np.array([r[2] for r in R]); print("Lambda=1e%g: cases %d (two zeta each); sign rule true in all: %s; Q/(main term) in [%.4f, %.4f]; normalised cross term: median %.2g, 90%% quantile %.2g, max %.2g" % (lg, len(R), all(all(r[0]) for r in R), a.min(), a.max(), np.median(q), np.quantile(q, .9), q.max()))
