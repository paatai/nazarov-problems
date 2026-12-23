# Test that does not use Lemma 1: caps by clipping polygons, centroids by the shoelace formula.
# (a) Lemma 1 and formula (1) for a polygon (no smoothness); (b) Theorem E from the curve of centroids; (c) Omega^3/|K| for det T < 0.
import numpy as np
from math import pi
from scipy.optimize import brentq
from scipy.spatial import ConvexHull
from numerics_F import Body, quantities, N


def cap(P, th, tau):
    """area, int y, chord ends r-, r+ of P cap {<y,e(th)> >= tau}; P counterclockwise"""
    c, s = np.cos(th), np.sin(th)
    H, Rr = P@[c, s]-tau, P@[-s, c]
    H2, R2 = np.roll(H, -1), np.roll(Rr, -1)
    cut = (H >= 0) != (H2 >= 0)
    lam = np.where(cut, H/np.where(cut, H-H2, 1), 0)
    ends = (Rr+lam*(R2-Rr))[cut] if cut.any() else np.array([np.nan])
    a1h, a1r = np.maximum(H, 0), np.where(H >= 0, Rr, Rr+lam*(R2-Rr))
    b1h, b1r = np.maximum(H2, 0), np.where(H2 >= 0, R2, Rr+lam*(R2-Rr))
    keep = (H >= 0) | (H2 >= 0)
    x1, y1, x2, y2 = a1h[keep], a1r[keep], b1h[keep], b1r[keep]
    # the closing chord lies on {H=0}, a line through the origin of these coordinates: it contributes 0 to all three sums
    cr = x1*y2-x2*y1
    A = cr.sum()/2; MH = ((x1+x2)*cr).sum()/6; Mr = ((y1+y2)*cr).sum()/6
    h, r = MH+tau*A, Mr
    return A, np.array([h*c-r*s, h*s+r*c]), ends.min(), ends.max()


def level(P, th, s):
    h = P@[np.cos(th), np.sin(th)]
    f = lambda tau: cap(P, th, tau)[0]-s
    return brentq(f, h.min()+1e-12, h.max()-1e-12, xtol=1e-15, rtol=8.9e-16, maxiter=300)


def Phi(P, th, s):
    tau = level(P, th, s)
    A, M, r0, r1 = cap(P, th, tau)
    return M@[np.cos(th), np.sin(th)], tau, r0, r1, M


rng = np.random.default_rng(11)
P = rng.normal(size=(12, 2)); P = P[ConvexHull(P).vertices]
area = .5*np.sum(P[:, 0]*np.roll(P[:, 1], -1)-np.roll(P[:, 0], -1)*P[:, 1])
print(f"(a) polygon with {len(P)} vertices, area {area:.4f}: errors of Phi_s=t, t_s=-1/l, t_th=m, Phi+Phi_thth=l^3/12, formula (1)")
cent = cap(P, 0., (P@[1., 0.]).min()-1e-9)[1]            # |K| c
for q, th0 in [(.03, .3), (.2, 1.7), (.5, 4.4), (.8, 5.9)]:
    s, e = q*area, 2e-4
    F0, t0, r0, r1, M = Phi(P, th0, s)
    Fp, tp, *_ = Phi(P, th0+e, s); Fm, tm, *_ = Phi(P, th0-e, s)
    Sp, tsp, *_ = Phi(P, th0, s+e); Sm, tsm, *_ = Phi(P, th0, s-e)
    l, m = r1-r0, (r1+r0)/2
    M2 = Phi(P, th0+pi, area-s)[4]
    print(f"   s/|K|={q:4}: {abs((Sp-Sm)/(2*e)-t0):.1e} {abs((tsp-tsm)/(2*e)+1/l):.1e} {abs((tp-tm)/(2*e)-m):.1e} "
          f"{abs(F0+(Fp-2*F0+Fm)/e**2-l**3/12):.1e} {np.max(abs(M+M2-cent)):.1e}   (l^3/12 = {l**3/12:.4f})")

print("(b) Theorem E from the curve of centroids: Omega = int |det(g',g'')|^{1/3}, |B| = 1/2 int det(g,g')")
n = 64; th = 2*pi*np.arange(n)/n; k = np.fft.fftfreq(n, 1/n)
dif = lambda f: np.fft.ifft(1j*k[:, None]*np.fft.fft(f, axis=0), axis=0).real
det = lambda a, b: a[:, 0]*b[:, 1]-a[:, 1]*b[:, 0]
for seed, size in [(1, .5), (3, .9), (5, .95)]:
    K = Body(seed, size)
    Pk = np.stack(K.X(2*pi*np.arange(2**14)/2**14), 1)
    for q in (.05, .3, .5, .8):
        g = np.array([Phi(Pk, t, q*K.A)[4] for t in th])/(q*K.A)
        g1 = dif(g); g2 = dif(g1)
        Om, Ar = 2*pi*np.mean(np.abs(det(g1, g2))**(1/3)), pi*np.mean(det(g, g1))
        _, _, l, t, _ = K.chords(q*K.A, np.full(N, 1.), np.full(N, 1.))
        print(f"   seed {seed}, delta/|K| = {q}: ratio of Omega^3/|.| = {Om**3/Ar/(K.Om**3/K.A):.6f}, by Lemma 1 (numerics_F) {quantities(K, q*K.A, l, t)['ratio']:.6f}")

print("(c) h_TK(e) = h_K(T^t e), R by Fourier differentiation: Omega(TK)/(|det T|^{1/3} Omega(K)) - 1, |TK|/(|det T||K|) - 1, min R_TK")
n = 4096; th = 2*pi*np.arange(n)/n; k = np.fft.fftfreq(n, 1/n)
for seed in range(3):
    K = Body(seed, .7); T = np.random.default_rng(seed).normal(size=(2, 2))
    if np.linalg.det(T) > 0: T = T@np.diag([1, -1.])
    v = T.T@np.array([np.cos(th), np.sin(th)])
    h = np.hypot(*v)*K.h(np.arctan2(v[1], v[0]))
    R = np.fft.ifft((1-k**2)*np.fft.fft(h)).real
    d = np.linalg.det(T)
    print(f"   det T = {d:.3f}: {2*pi*np.mean(np.abs(R)**(2/3))/(abs(d)**(1/3)*K.Om)-1:.1e} {pi*np.mean(h*R)/(abs(d)*K.A)-1:.1e} {R.min():.3f}")
