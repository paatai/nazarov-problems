"""Numerical check of the identity behind the proof of (F)  (section 6 of the report).

g > 0 even smooth function on S^2.  For u in S^2, C_u = S^2 cap u^perp, avg = mean over C_u,
theta' = u x theta,  G = avg g,  p = <grad g, u> on C_u,  q = avg(p theta) = - grad_S G,
qh = q/G,   P = p - 2 g <theta,qh> + g_psi <theta',qh>   (derivative of g in direction u+qh).
Identity:   mean_u [ avg(g^2)/G^2 - avg(g^2 <theta',q>^2)/G^4 ]
          = 1 - mean_u [ G^-2 * sum_{|j|>=3 odd} |P_j|^2/(j^2-1) ].
Left side = int_K h_{Pi T}, K = {|x| <= g(x/|x|)^(1/2)}, T = (IK)^o.
Also checked:  mean_u div M = 0, with div M computed from its closed form, and first moments of P vanish.
"""
import numpy as np
rng = np.random.default_rng(20261222)


def grid(nz, nf):
    z, w = np.polynomial.legendre.leggauss(nz)
    f = 2*np.pi*np.arange(nf)/nf
    Z, F = np.meshgrid(z, f, indexing='ij')
    s = np.sqrt(1-Z**2)
    u = np.stack([s*np.cos(F), s*np.sin(F), Z], -1).reshape(-1, 3)
    e1 = np.stack([Z*np.cos(F), Z*np.sin(F), -s], -1).reshape(-1, 3)
    W = np.repeat(w[:, None]/2/nf, nf, 1).ravel()
    return u, e1, np.cross(u, e1), W


class Fun:
    """g = c0 + sum_i b_i <x,n_i>^2k_i <x,m_i>^2l_i  on the sphere, rescaled to min g = floor > 0"""
    def __init__(s, terms, floor):
        s.t = terms; s.c0 = 0.
        th = rng.normal(size=(200000, 3)); th /= np.linalg.norm(th, axis=1)[:, None]
        v = s.val(th); s.c0 = -v.min() + floor*(v.max()-v.min())
    def val(s, x):
        r = np.full(x.shape[:-1], s.c0)
        for b, n, m, k, l in s.t:
            r = r + b*(x@n)**(2*k)*(x@m)**(2*l)
        return r
    def der(s, x, a):
        """derivative at x in S^2 along the tangent vector a (a orthogonal to x)"""
        r = np.zeros(x.shape[:-1])
        for b, n, m, k, l in s.t:
            X, Y = x@n, x@m; An, Am = (a*n).sum(-1), (a*m).sum(-1)
            r = r + b*(2*k*X**(2*k-1)*An*Y**(2*l) + (2*l*X**(2*k)*Y**(2*l-1)*Am if l else 0))
        return r


def check(g, nz=60, nf=120, N=128):
    u, e1, e2, W = grid(nz, nf)
    psi = 2*np.pi*np.arange(N)/N
    c, s = np.cos(psi)[None, :, None], np.sin(psi)[None, :, None]
    th = c*e1[:, None, :] + s*e2[:, None, :]
    tp = -s*e1[:, None, :] + c*e2[:, None, :]
    val = g.val(th); gp = g.der(th, tp); p = g.der(th, np.broadcast_to(u[:, None, :], th.shape))
    G = val.mean(1); q = (p[:, :, None]*th).mean(1); qh = q/G[:, None]
    tq, tpq = np.einsum('ijk,ik->ij', th, qh), np.einsum('ijk,ik->ij', tp, qh)
    left = ((val**2).mean(1)/G**2 - (val**2*tpq**2).mean(1)/G**2)
    P = p - 2*val*tq + gp*tpq
    Pj = np.fft.fft(P, axis=1)/N; j = np.fft.fftfreq(N, 1/N)
    first = np.abs(Pj[:, [1, -1]]).max()
    k = np.abs(j) > 1.5
    D = (np.abs(Pj[:, k])**2/(j[k]**2-1)).sum(1)
    # div M in closed form: 1-avg(g^2)/G^2 + G^-2 avg(p Rp) - 2 G^-2 avg(vt p <th',qh>)
    pj = np.fft.fft(p, axis=1)/N
    mult = np.zeros(N); mult[np.abs(j) == 1] = .25                # R on first modes: p=2<th,q> -> <th,q>/2
    odd = (np.abs(j) % 2 == 1) & (np.abs(j) > 1); mult[odd] = 1/(1-j[odd]**2)
    pRp = (np.abs(pj)**2*mult).sum(1)
    gj = np.fft.fft(val, axis=1)/N; vj = np.zeros_like(gj); nz_ = j != 0; vj[:, nz_] = -gj[:, nz_]/(1j*j[nz_])
    vt = np.fft.ifft(vj*N, axis=1).real
    divM = 1-(val**2).mean(1)/G**2 + pRp/G**2 - 2*(vt*p*tpq).mean(1)/G**2
    Phi = (W*left).sum(); Def = (W*D/G**2).sum()
    return Phi, Def, Phi+Def-1, (W*divM).sum(), np.abs(left-(1-divM-D/G**2)).max(), first


if __name__ == "__main__":
    print("     Phi        deficit     Phi+deficit-1   mean div M   max pointwise error   first modes of P")
    for t in range(8):
        terms = []
        for i in range(rng.integers(1, 5)):
            n, m = rng.normal(size=3), rng.normal(size=3)
            terms.append((rng.normal(), n/np.linalg.norm(n), m/np.linalg.norm(m), int(rng.integers(1, 4)), int(rng.integers(0, 3))))
        g = Fun(terms, [1, .3, .3, .1, .1, .1, .05, .05][t])
        print("%.9f  %.9f  %11.2e  %11.2e  %11.2e  %11.2e" % check(g), flush=True)
    # ellipsoid: g = 1/(quadratic form): deficit must vanish
    class Ell:
        A = np.array([[2, .3, .1], [.3, 1, -.4], [.1, -.4, .7]])
        def val(s, x): return 1/np.einsum('...i,ij,...j', x, s.A, x)
        def der(s, x, a): return -2*s.val(x)**2*np.einsum('...i,ij,...j', x, s.A, a)
    print("ellipsoid:")
    print("%.9f  %.2e  %11.2e  %11.2e  %11.2e  %11.2e" % check(Ell()))
