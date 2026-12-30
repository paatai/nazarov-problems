# Curated by Paata Ivanisvili
# Numerical test of Lemma 3.3 of paper/leja-planar-sets (one-scale far references) on the boundary of the unit square.
# Evidence only; the proof does not use it.
# The harmonic measure w of q satisfies  int log|x-Y| dw(Y) + g(q) = log|x-q|  for x on the square, with total mass 1.
# We solve this by collocation on a mesh that is refined at y and at the corners, form
#   lam = (w_{q+} + w_{q-})/2 - eps (h/rho) (w_{z0} - w_{z1}),   q+- = y +- h nu,  z0 = -rho e,  z1 = -rho e/2,
# and print the smallest value over the mesh of   gain (rho+t)/h,   t = |x-y|,
#   gain = log t + (1/2) log(1+h^2/t^2) - int log|x-Y| dlam(Y),
# once with the restart (z0, z1) and once without it (eps = 0). Expected: with restart bounded below as rho -> 0.
import numpy as np

def seglog(x, a, b):
    L = abs(b - a); u = (x - a) * np.conj(b - a) / L
    s, d = u.real, np.abs(u.imag)
    def F(t):
        r2 = t * t + d * d
        out = np.where(r2 > 0, .5 * t * np.log(np.where(r2 > 0, r2, 1)), 0) - t
        return out + d * np.arctan2(t, np.where(d > 0, d, 1e-300))
    return (F(L - s) - F(-s)) / L

def geo(L, smin, q=1.15):
    t = [0.0]; s = smin
    while t[-1] + s < L * .999:
        t.append(t[-1] + s); s = min(s * q, L / 25)
    return np.array(t + [L])

def side(A, B, brk):
    brk = sorted(brk); pts = []
    for (p, sp), (q, sq) in zip(brk[:-1], brk[1:]):
        m = (p + q) / 2
        pts += list(p + geo(m - p, sp)[:-1]) + list((q - geo(q - m, sq))[::-1][:-1])
    return A + (B - A) * np.array(pts + [brk[-1][0]])

def run(rho, fracs):
    c = [0, 1, 1 + 1j, 1j]; sm = 1e-4 * rho
    P = [side(c[0], c[1], [(0, sm), (rho, .02 * min(fracs) * rho), (1, 1e-4)]),
         side(c[1], c[2], [(0, 1e-4), (1, 1e-4)]), side(c[2], c[3], [(0, 1e-4), (1, 1e-4)]),
         side(c[3], c[0], [(0, 1e-4), (1, sm)])]
    a = np.concatenate([p[:-1] for p in P]); b = np.concatenate([p[1:] for p in P])
    mid = (a + b) / 2; n = len(mid)
    A = np.zeros((n + 1, n + 1))
    for i in range(n): A[i, :n] = seglog(mid[i], a, b)
    A[:n, n] = 1; A[n, :n] = 1
    Ainv = np.linalg.inv(A)
    def harm(q):
        s = Ainv @ np.append(np.log(abs(mid - q)), 1.0); return s[:n], s[n]
    y = rho + 0j; nu = -1j; e = (1 + 1j) / np.sqrt(2)
    w0, g0 = harm(-rho * e); w1, _ = harm(-.5 * rho * e)
    for fr in fracs:
        h = fr * rho; wp, gp = harm(y + h * nu); wm, _ = harm(y - h * nu)
        ratio = (wp / w0)[w0 > 0].min() / fr; eps = ratio / 4; t = abs(mid - y)
        def m(lam):
            return ((np.log(t) + .5 * np.log(1 + h * h / t ** 2) - A[:n, :n] @ lam) * (rho + t) / h).min()
        lam = .5 * (wp + wm) - eps * fr * (w0 - w1)
        print('rho %.4f h/rho %.2f  g(z0) %.4f  Harnack constant %.3f  min lam>0: %s  min gain(rho+t)/h with restart %.4f, without %.4f'
              % (rho, fr, g0, ratio, lam.min() > 0, m(lam), m(.5 * (wp + wm))))

for rho in [.2, .05, .01, .002, .0004]:
    run(rho, [.2, .05, .02])
