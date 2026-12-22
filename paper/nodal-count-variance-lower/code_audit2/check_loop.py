# Curated by Paata Ivanisvili
# Numerical control (no proof depends on it) of Lemma 5.3 and of rule (ii) in Lemma 2.2: w = w0 + eta*w1 and random small perturbations u of w.
# When the critical value at the central saddle increases through 0, the negative domain around (pi,0) is cut off: before, it is joined through the
# saddle to the domain around (-pi,0); after, it is bounded by one closed zero curve in the disc |y| < 8.
import numpy as np
from scipy import ndimage
rng = np.random.default_rng(5); pi = np.pi
Lq = np.array([(pi*a, pi*b) for a in range(-4, 5) for b in range(-4, 5) if (a+b) % 2 == 0 and 0 < np.hypot(a, b)*pi <= 11])
M = 240; th = 2*pi*np.arange(M)/M; K = np.stack([np.cos(th), np.sin(th)], 1)
row = lambda q: np.concatenate([np.cos(K@q), np.sin(K@q)])
A = [row(np.zeros(2)), np.concatenate([0*th, K[:, 0]]), np.concatenate([0*th, K[:, 1]])]+[row(q) for q in Lq]; b = [0., 0., 0.]+[1.]*len(Lq)
c = np.linalg.lstsq(np.array(A), np.array(b), rcond=None)[0]; cc = c[:M]-1j*c[M:]
print('w1: %d conditions, residual %.0e' % (len(b), np.max(np.abs(np.array(A)@c-b))))
n = 4801; g = np.linspace(-8, 8, n); h = g[1]-g[0]
wave = lambda k, a: ((np.exp(1j*np.outer(g, k[:, 0]))*a)@np.exp(1j*np.outer(k[:, 1], g))).real      # sum_j Re a_j exp(i k_j.y) on the grid
W1 = wave(K, cc); W0 = np.cos(g)[:, None]-np.cos(g)[None, :]; R2 = g[:, None]**2+g[None, :]**2; disc = R2 < 64; rim = disc & (R2 > (8-3*h)**2)
eta = 0.2/np.max(np.abs(W1[disc])); print('sup|w1| = %.1f, eta = %.1e, step = %.1e' % (np.max(np.abs(W1[disc])), eta, h))
ix = lambda x, y: (int(round((x+8)/h)), int(round((y+8)/h)))
good = 0; N = 20
for t in range(N):
    m = 10; k = rng.normal(size=(m, 2)); k /= np.maximum(1, np.linalg.norm(k, axis=1))[:, None]; co = rng.normal(size=m); co *= eta/40/np.abs(co).sum()
    U = W0+eta*W1+wave(k, co*np.exp(1j*rng.uniform(0, 2*pi, m)))
    i0 = n//2; s = U[i0-12:i0+13, i0-12:i0+13]; y = h*np.arange(-12, 13); Yx, Yy = np.meshgrid(y, y, indexing='ij')     # critical value at the central saddle by a local quadratic fit
    B = np.stack([np.ones(s.size), Yx.ravel(), Yy.ravel(), Yx.ravel()**2/2, (Yx*Yy).ravel(), Yy.ravel()**2/2], 1); q = np.linalg.lstsq(B, s.ravel(), rcond=None)[0]
    H = np.array([[q[3], q[4]], [q[4], q[5]]]); z = -np.linalg.solve(H, q[1:3]); val = q[0]+.5*q[1:3]@z
    r = []
    for d in (-eta/4, eta/4):                                     # critical value at the centre: below 0, above 0
        lab, _ = ndimage.label((U-val+d < 0) & disc); a, b2 = lab[ix(pi, 0)], lab[ix(-pi, 0)]
        hole = ndimage.binary_fill_holes(lab == a) if a else None
        r.append((a == b2, bool(np.any(lab[rim] == a)), bool(hole is not None and (hole == (lab == a)).all())))
    good += r[0][0] and (not r[1][0]) and (not r[1][1]) and r[1][2]
print('critical value < 0: joined; critical value > 0: closed off by one curve: %d of %d perturbations' % (good, N))
