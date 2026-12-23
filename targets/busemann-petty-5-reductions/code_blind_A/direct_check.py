"""Direct evaluation of int_K h_{Pi T}, T=(IK)^o, from the definitions, against 1 - deficit of formula (6.6),
for bodies that are not smooth.   Direct side: 1/4 int rho^4 |T|theta^perp| d theta, where |T|theta^perp| is the area
of the polygon with support numbers 1/A_K(u_k), u_k in theta^perp (no derivative of A_K is used).
Deficit side: (1/4pi) int G^-2 sum_{|j|>=3} |P_j|^2/(j^2-1), P from the a.e. gradient of the gauge.
"""
import numpy as np
from itertools import product
R = np.array([[.36, .48, -.8], [-.8, .6, 0], [.48, .64, .6]])     # rotation, to avoid symmetric grids


def sphere(nt, nf):
    z = (np.arange(nt)+.5)/nt; f = 2*np.pi*(np.arange(nf)+.5)/nf
    Z, F = np.meshgrid(z, f, indexing='ij'); s = np.sqrt(1-Z**2)
    return np.stack([s*np.cos(F), s*np.sin(F), Z], -1).reshape(-1, 3)@R.T


def frame(u):
    r = np.where(np.abs(u[:, :1]) > .7, [[0, 1., 0]], [[1., 0, 0]])
    a = r-(r*u).sum(1, keepdims=True)*u; a /= np.linalg.norm(a, axis=1, keepdims=True)
    return a, np.cross(u, a)


def polytope(N):
    N = np.asarray(N, float)
    def f(x):
        v = x@N.T; k = np.abs(v).argmax(-1); s = np.take_along_axis(v, k[..., None], -1)[..., 0]
        return np.abs(s), np.sign(s)[..., None]*N[k]
    return f


def cylinder(x):
    r = np.hypot(x[..., 0], x[..., 1]); z = np.abs(x[..., 2]); side = r > z
    gr = np.stack([x[..., 0]/r*side, x[..., 1]/r*side, np.sign(x[..., 2])*(~side)], -1)
    return np.maximum(r, z), gr


def cone2(x):
    r = np.hypot(x[..., 0], x[..., 1]); z = np.abs(x[..., 2])
    return r+z, np.stack([x[..., 0]/r, x[..., 1]/r, np.sign(x[..., 2])], -1)


def direct(gauge, nt=24, nf=48, na=96, nc=720):
    th = sphere(nt, nf); a, b = frame(th); w = 4*np.pi/len(th)
    ph = np.pi*np.arange(na)/na; d = np.pi/na; c = np.pi*(np.arange(nc)+.5)/nc
    tot = 0.
    for t, e, f in zip(th, a, b):
        z = -np.sin(ph)[:, None]*e+np.cos(ph)[:, None]*f
        x = np.cos(c)[None, :, None]*t+np.sin(c)[None, :, None]*z[:, None, :]
        h = 1/((gauge(x)[0]**-2).sum(1)*np.pi/nc)
        area = (h*(np.roll(h, 1)+np.roll(h, -1)-2*h*np.cos(d))/np.sin(d)).sum()
        tot += .25*gauge(t[None])[0][0]**-4*area*w
    return tot


def deficit(gauge, nt=48, nf=96, N=2048):
    u = sphere(nt, nf); a, b = frame(u); psi = 2*np.pi*(np.arange(N)+.5)/N
    c, s = np.cos(psi)[:, None], np.sin(psi)[:, None]; j = np.fft.fftfreq(N, 1/N); k = np.abs(j) > 1.5
    tot = 0.; big = 0.
    for v, e, f in zip(u, a, b):
        th = c*e+s*f; tp = -s*e+c*f
        n, gr = gauge(th); g = n**-2; G = g.mean()
        dg = -2*n[:, None]**-3*gr                   # gradient of the (-2)-homogeneous extension
        q = ((dg@v)[:, None]*th).mean(0); P = dg@(v+q/G)
        Pj = np.fft.fft(P)/N
        big = max(big, abs(Pj[1])/G)
        tot += (np.abs(Pj[k])**2/(j[k]**2-1)).sum()/G**2
    return tot/len(u), big


if __name__ == "__main__":
    K0 = [n for n in product((-1, 0, 1), repeat=3) if sum(map(abs, n)) == 2]
    K0 = [np.array(n)/80 for n in K0]
    for p in ((0, 17, 27), (0, 27, 17), (17, 0, 27), (27, 0, 17), (17, 27, 0), (27, 17, 0)):
        for s in product((1, -1), repeat=3):
            K0.append(np.array(p)*s/1890)
    bodies = [("ball", lambda x: (np.linalg.norm(x, axis=-1), x/np.linalg.norm(x, axis=-1)[..., None])),
              ("cube", polytope(np.eye(3))), ("octahedron", polytope([[1, a, b] for a in (1, -1) for b in (1, -1)])),
              ("cylinder", cylinder), ("double cone", cone2), ("K0", polytope(K0))]
    print("%-12s %10s %12s %10s   first modes of P" % ("body", "direct", "1-deficit", "diff"))
    for name, f in bodies:
        A = direct(f); D, big = deficit(f)
        print("%-12s %10.5f %12.5f %10.1e   %.1e" % (name, A, 1-D, A-1+D, big), flush=True)
