"""Phase portrait in normalised w-coordinates (numerical illustration only; images written to /tmp)."""
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from n3lib import *
from scan_chamber import Mc, analyse_c

def traj(x0, A, sign, T=12, rtrap=0.02, crit=()):
    def f(t, x):
        g = sign * (-sgrad(x, A)); n = np.linalg.norm(g) + 1e-300
        return g / n - x * (x @ (g / n))
    evs = []
    for c in list(A) + list(crit):
        rr = rtrap if any(c is a for a in A) else 2e-3
        ev = (lambda c, rr: (lambda t, x: np.sum((x - c) ** 2) - rr ** 2))(c, rr); ev.terminal = True; ev.direction = -1; evs.append(ev)
    sol = solve_ivp(f, (0, T), x0, method='RK45', rtol=1e-7, atol=1e-9, events=evs, max_step=0.02)
    return sol.y.T

def squash(w):
    r = np.abs(w)
    return np.where(np.isfinite(r), 2 * w / (1 + r), 0)

def plot(s, th, ph, fname):
    rng = np.random.default_rng(0)
    M = Mc(s, np.radians(th), np.radians(ph)); Minv = np.linalg.inv(M)
    A, out = analyse_c(s, np.radians(th), np.radians(ph), rng)
    tow = lambda X: squash(np.array([mob(Minv, stereo(x)) for x in X]))
    fig, ax = plt.subplots(figsize=(7, 7))
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), 'k-', lw=0.8); ax.plot(2 * np.cos(t), 2 * np.sin(t), 'k:', lw=0.5)
    for k in range(6):
        ax.plot([0, 2 * np.cos(k * np.pi / 3)], [0, 2 * np.sin(k * np.pi / 3)], 'k-', lw=0.4)
    for j in range(3):
        z = squash(np.array([om ** j])); ax.plot(z.real, z.imag, 'bs', ms=8)
    for r in out:
        x = r['x']; z = tow([x])[0]
        ax.plot(z.real, z.imag, 'r^' if r['kind'] == 'max' else 'go', ms=8)
        if r['kind'] == 'sad':
            H, E = shess(x, A); ev, V = np.linalg.eigh(H)
            for col, v, sign in (('g', E @ V[:, 0], 1), ('m', E @ V[:, 1], -1)):
                for sg in (1, -1):
                    Y = traj(x * np.cos(1e-2) + sg * v * np.sin(1e-2), A, sign, crit=[rr['x'] for rr in out if rr is not r])
                    W = tow(Y); ax.plot(W.real, W.imag, col + '-', lw=1.2)
    # trajectory through w=0 and w=inf
    for wpt, col in ((0, 'c'), (np.inf, 'y')):
        x0 = istereo(mob(M, wpt))
        for sign in (1, -1):
            Y = traj(x0, A, sign, crit=[rr['x'] for rr in out]); W = tow(Y); ax.plot(W.real, W.imag, col + '--', lw=1)
    ax.set_aspect('equal'); ax.set_xlim(-2.1, 2.1); ax.set_ylim(-2.1, 2.1)
    ax.set_title(f"s={s} theta={th} phi={ph}: " + ", ".join(f"{r['kind']}{r['sector']}{'i' if r['inside'] else 'o'}{r.get('zeros','')}" for r in out), fontsize=8)
    fig.savefig(fname, dpi=90); plt.close(fig)

if __name__ == '__main__':
    s, th, ph = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3])
    plot(s, th, ph, sys.argv[4])
