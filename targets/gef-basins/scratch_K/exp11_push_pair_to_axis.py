"""Experiment 11: build loop saddles by pushing a conjugate zero pair onto the real axis.

Real GEF polynomial P.  For a real dip s1 (real critical point with q > 1: a saddle with vertical
descending directions), trace the upper descending separatrix; it ends at a zero c.  If c is non-real,
replace the pair (c, conj c) by two real zeros b1,2 = Re c -+ eta:
        g(z) = P(z) (z-b1)(z-b2) / ((z-c)(z-conj c))      (entire; the quotient is removable).
If the dip survives (real critical point of g near s1 with q > 1) and its upper separatrix now ends at
a REAL zero b, then by the symmetry z -> conj z the lower separatrix ends at b as well: a loop saddle
of log|g| - |z|^2/2.  Loop saddles of this kind are robust (hyperbolic saddle, separatrices ending at
a simple zero), so they persist under small non-symmetric perturbations.
Usage: python3 exp11_push_pair_to_axis.py seed NS
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from gefpoly import Poly

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
NS = int(sys.argv[2]) if len(sys.argv) > 2 else 40
N, X, RMAX = 160, 3.5, 7.5
ETAS = (0.03, 0.15)
rng = np.random.default_rng(seed)


class Deformed:
    def __init__(self, P, c, b1, b2):
        self.P, self.c, self.cc, self.b1, self.b2 = P, c, np.conj(c), b1, b2

    def L(self, z):
        return (self.P.L(z) + 1 / (z - self.b1) + 1 / (z - self.b2)
                - 1 / (z - self.c) - 1 / (z - self.cc))

    def q(self, z):
        return (self.P.q(z) - 1 / (z - self.b1) ** 2 - 1 / (z - self.b2) ** 2
                + 1 / (z - self.c) ** 2 + 1 / (z - self.cc) ** 2)

    def grad(self, z):
        return np.conj(self.L(z)) - z

    def newton_zero(self, z, it=60):
        for _ in range(it):
            dz = 1 / self.L(z)
            z = z - dz
            if abs(dz) < 1e-14:
                break
        return z


def trace_down(F, z0, gstop=1e4, smax=60.0):
    def rhs(s, y):
        G = F.grad(y[0] + 1j * y[1])
        v = -G / abs(G)
        return [v.real, v.imag]

    def ev_zero(s, y):
        return gstop - abs(F.grad(y[0] + 1j * y[1]))
    ev_zero.terminal = True
    ev_zero.direction = -1

    def ev_far(s, y):
        return RMAX - abs(y[0] + 1j * y[1])
    ev_far.terminal = True
    sol = solve_ivp(rhs, (0, smax), [z0.real, z0.imag], method='DOP853', rtol=1e-10, atol=1e-12,
                    events=[ev_zero, ev_far], max_step=0.01)
    if len(sol.t_events[0]) == 0:
        return None, sol
    return F.newton_zero(sol.y[0][-1] + 1j * sol.y[1][-1]), sol


def real_dip_near(F, x0, w=0.25, n=400):
    poles = [F.b1.real, F.b2.real]
    h = lambda x: (F.L(x + 0j)).real - x
    xs = np.linspace(x0 - w, x0 + w, n)
    roots = []
    for u, v in zip(xs, xs[1:]):
        if any(min(u, v) - 1e-9 <= p <= max(u, v) + 1e-9 for p in poles):
            continue
        hu, hv = h(u), h(v)
        if np.isfinite(hu) and np.isfinite(hv) and hu * hv < 0:
            r = brentq(h, u, v, xtol=1e-15)
            if F.q(r + 0j).real > 1:
                roots.append(r)
    if not roots:
        return None
    return min(roots, key=lambda r: abs(r - x0))


stats = dict(dips=0, nonreal_end=0, tested=0, dip_survived=0, loops=0)
for it in range(NS):
    P = Poly(rng.standard_normal(N).astype(complex))
    for x in P.real_crit(-X, X):
        if P.q(x + 0j).real <= 1:
            continue
        stats['dips'] += 1
        path, st, c = P.trace_desc(x + 1e-7j, rmax=RMAX)
        if st != 'zero' or abs(c.imag) < 1e-7:
            continue
        stats['nonreal_end'] += 1
        for eta in ETAS:
            stats['tested'] += 1
            F = Deformed(P, c, c.real - eta, c.real + eta)
            xd = real_dip_near(F, x)
            if xd is None:
                continue
            stats['dip_survived'] += 1
            b, sol = trace_down(F, xd + 1e-7j)
            if b is not None and abs(b.imag) < 1e-6:
                stats['loops'] += 1
                print(f'seed {seed} sample {it}: dip x={x:.5f} (Im c={c.imag:.4f}, Re c-x={c.real - x:+.4f}), '
                      f'eta={eta}: deformed dip {xd:.5f} q={F.q(xd + 0j).real:.4f} -> REAL zero {b.real:.6f}  LOOP',
                      flush=True)
print('STATS', stats)
