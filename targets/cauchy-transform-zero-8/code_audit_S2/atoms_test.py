# Curated by Paata Ivanisvili
# Tests for N054, constructor_2, Lemma 13 and 3.1 (solutions off their atoms, discs cut out, one-sided charges on circles).
#   F(z) = G(z)/rho(z), rho = (z^2-1)^{1/2}, G = sum_j m_j rho(x_j)/(z-x_j):
# Cauchy transform of nu = sum m_j del_{x_j} + density on E = [-1,1], C(nu) = 0 on E, nu(C) = 0 (F = O(z^{-2})).  No equation at the atoms.
# Coordinates zeta = u+i al, z = cosh zeta, u >= 0 (E = {u = 0}, both sides): F dz = G dzeta, so dzeta/ds = 1/(e^{i th}G).
# Discs may meet each other and E.  Checked: (1) nu^Om(C) = 0 and flux of starts = flux of ends (E and circles, outer side);
# (2) coverage (3.1): int L dv = int_Omega |F|^2 dA for phi (th) and psi (th-pi/2);  (3) the shear lam = Re(F tau)/Im(F tau) for starts on circles.
import numpy as np
x = np.array([1.5 + 0.8j, -1.2 + 0.9j, 0.3 - 1.1j, 0.4 + 0.15j, 1.62 + 0.86j, -1.2 + 0.97j])
m = np.array([1.0, -0.7 + 0.4j, -0.3 + 0.5j, 0.2, 0.05 - 0.03j, 0.01])
rad = np.array([0.18, 0.22, 0.15, 0.30, 0.07, 0.03])      # B_4 meets E, c_5 crosses c_1, B_6 is inside of B_2
rho = lambda z: np.sqrt(z - 1) * np.sqrt(z + 1)
M = m * rho(x)
G = lambda z: (M / (z[..., None] - x)).sum(-1)
def inside(z, skip=None):
    d = np.abs(z[..., None] - x) < rad
    if skip is not None:
        d[..., skip] = False
    return d.any(-1)

def starts(th, NE=6000, NC=3000):
    e = np.exp(1j * th); Z0, W, fin = [], [], 0.0
    al = -np.pi + 2 * np.pi * (np.arange(NE) + 0.5) / NE
    z = np.cos(al) + 0j; g = (e * G(z)).real; ok = ~inside(z); w = np.abs(g) * 2 * np.pi / NE
    Z0.append(1j * al[ok & (g > 0)]); W.append(w[ok & (g > 0)]); fin += w[ok & (g < 0)].sum()
    tot = (g * 2 * np.pi / NE)[ok].sum(); nE = len(Z0[0])
    for j in range(len(x)):
        be = 2 * np.pi * (np.arange(NC) + 0.5) / NC
        z = x[j] + rad[j] * np.exp(1j * be); ok = ~inside(z, j)
        f = (e * G(z) / rho(z) * 1j * rad[j] * np.exp(1j * be)).imag; w = np.abs(f) * 2 * np.pi / NC
        ze = np.arccosh(z); ze = np.where(ze.real < 0, -ze, ze)
        Z0.append(ze[ok & (f > 0)]); W.append(w[ok & (f > 0)]); fin += w[ok & (f < 0)].sum(); tot += (f * 2 * np.pi / NC)[ok].sum()
    return np.concatenate(Z0), np.concatenate(W), fin, tot, nE

def trace(th, ze, smax=None, hmax=0.012, nmax=60000):
    e = np.exp(1j * th); ze = ze.astype(complex).copy(); N = len(ze); s = np.zeros(N); kind = np.zeros(N, int)
    act = np.arange(N); first = np.ones(N, bool)
    f = lambda q: 1 / (e * G(np.cosh(q)))
    for it in range(nmax):
        if len(act) == 0: break
        q = ze[act]; z = np.cosh(q)
        d = np.abs(z[:, None] - x).min(1) / np.maximum(np.abs(np.sinh(q)), 1e-3)
        h = np.minimum(hmax, 0.05 * d)
        a1 = f(q); sp = h / np.abs(a1)                       # step in s with |dzeta| = h
        if smax is not None: sp = np.minimum(sp, smax - s[act] + 1e-15)
        a2 = f(q + sp * a1 / 2); a3 = f(q + sp * a2 / 2); a4 = f(q + sp * a3)
        qn = q + sp * (a1 + 2 * a2 + 2 * a3 + a4) / 6; zn = np.cosh(qn)
        fr = np.ones(len(act)); k = np.zeros(len(act), int)
        cE = qn.real < 0
        fE = np.where(cE, q.real / np.where(q.real - qn.real == 0, 1, q.real - qn.real), 2.0)
        d0 = np.abs(z[:, None] - x) - rad; d1 = np.abs(zn[:, None] - x) - rad
        cr = (d1 < 0) & (d0 > 1e-9)
        fc = np.where(cr, d0 / np.where(d0 - d1 == 0, 1, d0 - d1), 2.0); jc = fc.argmin(1); fc = fc.min(1)
        hit = (fE <= 1) | (fc <= 1)
        if it == 0: hit &= False
        fr = np.where(hit, np.minimum(fE, fc), 1.0); k = np.where(hit, np.where(fE < fc, 1, 2 + jc), 0)
        s[act] += fr * sp; ze[act] = q + fr * (qn - q); kind[act] = k
        stop = hit if smax is None else (hit | (s[act] >= smax - 1e-12))
        act = act[~stop]
    return ze, s, kind, len(act)

def area(Nu=5000, Na=5000, umax=9.0):
    u = umax * (np.arange(Nu) + 0.5) / Nu; al = -np.pi + 2 * np.pi * (np.arange(Na) + 0.5) / Na; S = 0.0
    for uu in u:
        z = np.cosh(uu + 1j * al); S += (np.abs(G(z)) ** 2 * ~inside(z)).sum()
    return S * (umax / Nu) * (2 * np.pi / Na)

if __name__ == '__main__':
    A = area(); print('int_Omega |F|^2 dA = %.5f' % A)
    for name, th in (('phi, th=0.30', 0.30), ('psi, th=0.30', 0.30 - np.pi / 2), ('phi, th=1.00', 1.0), ('psi, th=1.00', 1.0 - np.pi / 2)):
        z0, w, fin, tot, nE = starts(th); ze, s, kind, left = trace(th, z0)
        print('%s: starts %.5f (E %.5f, circles %.5f), ends %.5f, 2 pi Re nu^Om(C) = %.1e | int L dv = %.5f, ratio %.5f, max L %.2f, unfinished %d'
              % (name, w.sum(), w[:nE].sum(), w[nE:].sum(), fin, tot, (w * s).sum(), (w * s).sum() / A, s.max(), left), flush=True)
    print('shear for starts on circles: (Z(s0,v0+b)-Z(s0,v0))F/b, expected lam+i, lam = Re(F tau)/Im(F tau)')
    for th in (0.3, 1.0):
        e = np.exp(1j * th)
        for j, be in ((0, 2.0), (2, 4.0)):
            tau = 1j * np.exp(1j * be); z = x[j] + rad[j] * np.exp(1j * be); Ft = e * (G(np.array([z])) / rho(np.array([z])))[0] * tau
            if Ft.imag < 0: be += np.pi; tau = -tau; z = x[j] + rad[j] * np.exp(1j * be); Ft = e * (G(np.array([z])) / rho(np.array([z])))[0] * tau
            b = 2e-5; z2 = x[j] + rad[j] * np.exp(1j * (be + b / (Ft.imag * rad[j])))        # Im int F dz = b > 0: to the left
            ze, s, k, l = trace(th, np.arccosh(np.array([z, z2])), smax=0.05, hmax=0.002)
            zz = np.cosh(ze); q = (zz[1] - zz[0]) * e * (G(zz[:1]) / rho(zz[:1]))[0] / b
            print('  th=%.1f circle %d: %8.4f %+7.4f i, lam = %8.4f, times %.3f %.3f' % (th, j + 1, q.real, q.imag, Ft.real / Ft.imag, s[0], s[1]))
