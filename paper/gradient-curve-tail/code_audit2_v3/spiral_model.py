# Curated by Paata Ivanisvili
"""Direct test of the spiral model at moderate L (own code).
F^flat(z) e^{vs0} = int exp(-v(s-s0) + theta(s)) ds is evaluated by quadrature.  The conditions C1-C13 are not
satisfied for such L; we look only at the part of the arm where curvature' and neighbouring turns are small."""
import numpy as np
from math import log, sqrt, pi, exp
from scipy.interpolate import CubicSpline

def model(L, gfac=2.0):
    g = gfac * sqrt(log(L)); b = g / (2 * pi); rin = L**.25; rout = sqrt(g * L / pi); v = 1 / sqrt(g * L)
    thin, thout = rin / b, rout / b
    A = lambda th: b / 2 * (th * np.sqrt(1 + th**2) + np.arcsinh(th))
    Larm = A(thout) - A(thin)
    n = int(Larm * 12)
    th = np.linspace(thin, thout, 400001)
    sth = A(thout) - A(th)
    s = (np.arange(n) + .5) * Larm / n
    theta = np.interp(s, sth[::-1], th[::-1])
    for _ in range(4):
        theta = theta + (A(thout) - A(theta) - s) / (b * np.sqrt(1 + theta**2))
    p = b * theta * np.exp(1j * theta)
    psi = b**2 / 3 * (theta**3 - thout**3)
    t = -np.exp(1j * theta) * (1 + 1j * theta) / np.sqrt(1 + theta**2)
    return dict(L=L, g=g, b=b, rin=rin, rout=rout, v=v, Larm=Larm, s=s, theta=theta, p=p, psi=psi, t=t, ds=Larm / n)

def field(m, z, i0):
    """-grad U_F(z), and |F^flat| e^{v s0}, windowed on the turns near z"""
    p, s, v = m['p'], m['s'], m['v']
    d = np.abs(z - p)
    J = np.nonzero(d < 9)[0]
    ph = np.imag(z * np.conj(p[J])) + m['psi'][J]
    a = np.exp(-v * (s[J] - s[i0]) - d[J]**2 / 2 + 1j * ph) * m['ds']
    Fb = a.sum()
    Fs = -(a * np.conj(z - p[J])).sum()
    return -np.conj(Fs / Fb), abs(Fb)

for L in (3000., 30000.):
    m = model(L)
    print("L=%g g=%.3f v=%.5f rin=%.2f rout=%.2f Larm/L=%.4f" % (L, m['g'], m['v'], m['rin'], m['rout'], m['Larm'] / L))
    for frac in (.1, .3, .5, .7, .85, .95):
        i0 = int(frac * len(m['s'])); t = m['t'][i0]; n = 1j * t
        row = []
        for y in (-.5, -.25, 0, .25, .5):
            X, amp = field(m, m['p'][i0] + y * n, i0)
            row.append("%.3f/%.3f/%.4f" % ((X * np.conj(t)).real / m['v'], (X * np.conj(n)).real, amp / sqrt(2 * pi) / exp(-y * y)))
        print("  s/L=%.2f rho=%.1f  (tangential/v, normal, amplitude/(sqrt(2pi)e^{-y^2})):" % (frac, abs(m['p'][i0])), *row)

# backward gradient curve from s_b, and length of the forward curve
m = model(1000.)
v, s, p, t = m['v'], m['s'], m['p'], m['t']
sb = .9 * m['Larm']; i = int(sb / m['ds'])
z = p[i] + .1 * 1j * t[i]
length = time = 0.; h = .5; maxy = 0; spd = []
while s[i] > 2 * m['g'] and time < 3 * m['L'] / v:
    X, _ = field(m, z, i)
    X2, _ = field(m, z - h / 2 * X, i)
    dt = h if abs(X2) < 1 else h / abs(X2)
    dz = -dt * X2
    z += dz; length += abs(dz); time += dt
    lo, hi = max(0, i - 200), i + 50
    i = lo + int(np.argmin(np.abs(p[lo:hi] - z)))
    if time > 20: maxy = max(maxy, abs(z - p[i]))
print("backward curve from s=%.1f: reaches s=%.1f, time*v/length of arm=%.4f, length=%.1f (arm %.1f), max distance from arm after t=20: %.4f"
      % (sb, s[i], time * v / (sb - s[i]), length, sb - s[i], maxy))
