# Curated by Paata Ivanisvili
# Third reading: own check, on grids, of Lemma 1, of (2.1) near a vertex and of the drop Delta_0 in Section 2 of blind_reconstruction_A.md
# (numerical evidence only; written from the formulas of that section, not from code_blind_A/)
import numpy as np
tau = 60.0
def lam(z):                      # log(1+e^z), principal branch for |Im z|<pi or Re z<0
    z = np.asarray(z, complex)
    return np.where(z.real > 0, z + np.log1p(np.exp(-np.where(z.real > 0, z, 1))), np.log1p(np.exp(np.where(z.real > 0, -1, z))))
def p(s): return 2 * lam(s - tau) - lam(s - 2 * tau)
def T(z): return 1 / (z * z + 400)
def P(z, th, kind):
    if kind == 'leaf': return z - T(z)
    if kind == 'root': return p(z) - T(z)
    return -lam(-z) + sum(np.exp(-1j * t) * p(np.exp(-1j * t) * z) for t in th) - T(z)
def grad(z, th, kind):            # V_x + i V_y ;  V = -|z|^2/2 + Re int P
    q = P(z, th, kind)
    return -z.real + q.real + 1j * (-z.imag - q.imag)
types = [('Y', (np.pi/3, -np.pi/3)), ('bend+', (np.pi/6,)), ('bend-', (-np.pi/6,))]
print("item 1: max of V_x (x^2+400) (claim <= -0.25), max of V_y sgn y + |y| (claim <= 0.01)")
x = np.concatenate([np.linspace(-400, -20, 3801), np.linspace(-20, .4, 2041)]); y = np.linspace(-1, 1, 81)
Z = (x[:, None] + 1j * y[None, :])
for nm, th in types + [('leaf', ())]:
    g = grad(Z, th, 'leaf' if nm == 'leaf' else 'v')
    print("  %-6s %.4f  %.4f" % (nm, (g.real * (Z.real**2 + 400)).max(), (g.imag * np.sign(Z.imag) + np.abs(Z.imag)).max()))
print("item 2: max of V_eta sgn eta on |eta|=3/4 outside int Tr (claim <= -0.1); item 3: min over pts of max-violations; axis")
for nm, th in types:
    for t in th:
        u = np.exp(1j * t)
        xi = np.linspace(0, 400, 80001)
        m = -9
        for s in (1, -1):
            z = u * (xi + 1j * .75 * s); g = grad(z, th, 'v') * np.conj(u)
            ok = ~((z.real < .4) & (np.abs(z.imag) < 1))
            m = max(m, (g.imag * s)[ok].max())
        xi3 = np.linspace(0, 50, 2001); et = np.linspace(-.75, .75, 61)
        z = u * (xi3[:, None] + 1j * et[None, :]); g0 = grad(z, th, 'v'); g = g0 * np.conj(u)
        viol = np.minimum(g0.real + .1, g.real + 1.0).max()          # both conditions fail iff this is > 0
        xi4 = np.concatenate([np.linspace(50, 400, 7001), np.logspace(np.log10(400), 5, 500)]); e4 = np.linspace(-1, 1, 41)
        z = u * (xi4[:, None] + 1j * e4[None, :]); g = grad(z, th, 'v') * np.conj(u)
        far = (g.real * ((xi4**2 + 400)[:, None])).max(); lat = (g.imag * np.sign(e4)[None, :] + np.abs(e4)[None, :]).max()
        ax = (grad(u * np.linspace(1e-6, 50, 100001), th, 'v') * np.conj(u)).real.max()
        print("  %-6s th=%+.3f side %.3f | xi<=50 violation %.3f (<=0 ok) | xi>=50: V_xi(xi^2+400) %.3f (<=-0.1), lateral %.4f (<=0.01) | axis max V_xi %.2e" % (nm, t, m, viol, far, lat, ax))
z = (np.linspace(0, 50, 5001)[:, None] + 1j * np.linspace(-.75, .75, 61)[None, :]); g = grad(z, (), 'root')
print("item 4: root, max |grad V + z| for xi<=50: %.4f (<=0.01); axis V_xi<0: %s" % (np.abs(g + z).max(), (g[1:, 30].real < 0).all()))
z = np.linspace(50, 400, 7001)[:, None] + 1j * np.linspace(-1, 1, 41)[None, :]; g = grad(z, (), 'root')
print("        root xi>=50: V_xi(xi^2+400) max %.3f" % (g.real * (z.real**2 + 400)).max())
# drop Delta_0
for nm, th in types + [('root', ())]:
    for t in (th or (0.0,)):
        xi = np.linspace(1e-9, 3000, 3000001); u = np.exp(1j * t)
        r = -(grad(u * xi, th, 'root' if nm == 'root' else 'v') * np.conj(u)).real
        print("  total drop on outgoing edge %s: %.1f" % (nm, np.sum(np.abs(r)) * (xi[1] - xi[0])))
