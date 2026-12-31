# Curated by Paata Ivanisvili
# Test of the mechanism of Theorem Y on a discrete model in which the law (1) holds exactly:
# unit atoms on a lattice Lambda, C = zeta(z) - a z, C(z+w) = C(z) + b conj(w), b = pi/covolume,
# g' = -C C'/b - C''/(2b), gamma(t) = -N/D, D = oint e^{tC}dz, N = (t/2b) oint e^{tC} C'^2 dz (loop around one atom).
# Prediction of the proof: gamma has poles, that is, D has a zero T with N(T) != 0.
import mpmath as mp
mp.mp.dps = 40
def lattice(w1, w2):
    # w1, w2 periods, Im(w2/w1) > 0
    tau = w2 / w1; q = mp.exp(1j * mp.pi * tau)
    th1p = mp.jtheta(1, 0, q, 1); th1ppp = mp.jtheta(1, 0, q, 3)
    eta1 = -mp.pi**2 / (6 * w1) * th1ppp / th1p  # zeta(z+w1) = zeta(z) + 2 eta1, half-period convention
    A = (mp.conj(w1) * w2).imag
    b = mp.pi / A
    def zeta(z):
        v = mp.pi * z / w1
        return 2 * eta1 * z / w1 + mp.pi / w1 * mp.jtheta(1, v, q, 1) / mp.jtheta(1, v, q)
    a = 2 * eta1 / w1 - b * mp.conj(w1) / w1      # so that C(z+w1)=C(z)+b conj(w1)
    C = lambda z: zeta(z) - a * z
    return C, b, a
def derivs(C, w1, w2, n=48):
    # nodes on the boundary of the cell centred at 0, Gauss-Legendre on each side
    xs, ws = [], []
    import numpy as np
    x, w = np.polynomial.legendre.leggauss(n)
    P = [(-w1 - w2) / 2, (w1 - w2) / 2, (w1 + w2) / 2, (-w1 + w2) / 2]
    Z, W = [], []
    for k in range(4):
        p, r = P[k], P[(k + 1) % 4]
        for xi, wi in zip(x, w):
            Z.append((p + r) / 2 + (r - p) / 2 * mp.mpf(xi)); W.append((r - p) / 2 * mp.mpf(wi))
    Cv = [C(z) for z in Z]; h = mp.mpf(10)**(-12)
    C1 = [(C(z + h) - C(z - h)) / (2 * h) for z in Z]
    return Z, W, Cv, C1
for name, w1, w2 in [('square', mp.mpc(1), mp.mpc(0, 1)), ('hexagonal', mp.mpc(1), mp.exp(1j * mp.pi / 3)), ('generic', mp.mpc(1), mp.mpc('0.31', '0.83'))]:
    C, b, a = lattice(w1, w2)
    z0 = mp.mpc('0.213', '0.157')
    chk = max(abs(C(z0 + w1) - C(z0) - b * mp.conj(w1)), abs(C(z0 + w2) - C(z0) - b * mp.conj(w2)), abs(C(mp.mpf('1e-9')) * mp.mpf('1e-9') - 1))
    Z, W, Cv, C1 = derivs(C, w1, w2)
    D = lambda t: mp.fsum(mp.exp(t * c) * w for c, w in zip(Cv, W))
    M = lambda t: mp.fsum(mp.exp(t * c) * d * d * w for c, d, w in zip(Cv, C1, W))
    print(name, 'quasi-periods, residue: error %s' % mp.nstr(chk, 3), ' D(0)=%s  D(1e-3)/(2 pi i 1e-3)=%s' % (mp.nstr(D(0), 3), mp.nstr(D(mp.mpf('1e-3')) / (2j * mp.pi * mp.mpf('1e-3')), 8)))
    found = []
    for r in [1.0, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6]:
        for k in range(16):
            try:
                T = mp.findroot(lambda t: D(t) / t, mp.mpc(r * mp.cos(2 * mp.pi * (k + .37) / 16), r * mp.sin(2 * mp.pi * (k + .37) / 16)), tol=1e-22, maxsteps=30)
            except Exception:
                continue
            if abs(T) > 0.3 and abs(T) < 7 and all(abs(T - s) > 1e-6 for s in found): found.append(T)
    found.sort(key=lambda s: (float(abs(s)), float(mp.arg(s))))
    for T in found[:8]:
        g = -(T / (2 * b)) * M(T)
        scale = mp.fsum(abs(mp.exp(T * c) * d * d * w) for c, d, w in zip(Cv, C1, W)) * abs(T / (2 * b))
        print('  zero T of D:', mp.nstr(T, 10), ' |T|=%s' % mp.nstr(abs(T), 6), ' N(T)=%s' % mp.nstr(-g, 6), ' size of the integrand %s' % mp.nstr(scale, 3))
