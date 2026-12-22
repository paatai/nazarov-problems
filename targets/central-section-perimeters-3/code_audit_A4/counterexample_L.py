# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, Section 7: explicit curves S in the class S(rho0) with a(S) far below the table L (lower_table.txt), checked by direct quadrature.
import numpy as np, os
from scipy.integrate import quad
from search_lower import beta, MU, MS
here = os.path.dirname(os.path.abspath(__file__)); T = np.loadtxt(os.path.join(here, '../code_A4/lower_table.txt'))
def report(name, V):   # V: vertices of the closed upper half from -E to E, clockwise; polar angle r measured from A0=(0,rho0)
    V = np.array(V, float); r0 = V[np.argmin(np.abs(V[:, 0]))][1]; F = np.concatenate([V, -V[1:]]); 
    def rho(r):
        u = np.array([np.sin(r), np.cos(r)])
        for a, b in zip(F[:-1], F[1:]):
            e = b - a; den = u[0] * e[1] - u[1] * e[0]
            if abs(den) < 1e-15: continue
            t = (a[0] * e[1] - a[1] * e[0]) / den; q = t * u; s = (q - a) @ e / (e @ e)
            if t > 0 and -1e-9 <= s <= 1 + 1e-9: return t
    per = np.hypot(*np.diff(F, axis=0).T).sum(); ang = sorted(np.arctan2(v[0], v[1]) for v in V)
    I = lambda lo, hi: quad(lambda r: (rho(r) - r0) / abs(np.sin(r)), lo, hi, limit=200)[0]
    a = sum(I(lo, hi) for lo, hi in zip(ang[:-1], ang[1:])); ed = np.diff(F, axis=0); cr = [ed[i][0] * ed[(i + 1) % len(ed)][1] - ed[i][1] * ed[(i + 1) % len(ed)][0] for i in range(len(ed))]
    dist = min(abs(p[0] * e[1] - p[1] * e[0]) / np.hypot(*e) for p, e in zip(F[:-1], ed)); g = np.linspace(-np.pi / 2, np.pi / 2, 2001); R = np.array([rho(t) for t in g]); Rp = np.array([rho(t + np.pi / 2) for t in g])
    six = min(b - beta(min(x, MS)) for x, b in zip(R, Rp)); L = np.interp(np.log(r0), T[:, 0], T[:, 1])
    print('%s: rho0 %.5f  perimeter/(2 pi) %.7f  a(S) %.5f  table L %.4f  a(S)-L %.4f | convex (max cross %.1e), min edge distance %.4f, rho in [%.4f,%.4f], min of rho(r+90)-beta(rho(r)) %.1e' % (name, r0, per / (2 * np.pi), a, L, a - L, max(cr), dist, R.min(), R.max(), six))
for r0 in (1.14, 1.15, 1.17, 1.19, 1.205, MS - 1e-9):     # rhombus-like: right half is a segment A0E, left half A0, W, -E with W on the prolongation of the edge through E
    for re in ([beta(r0) + 1e-9] if r0 < MS - 1e-6 else [1.]):
        if r0 > MS - 1e-6: report('rhombus', [[-1, 0], [0, r0], [1, 0]]); continue
        d = np.array([re, r0]) / np.hypot(re, r0); f = lambda t: np.hypot(re, r0) + t + np.hypot(re + t * d[0], r0 - t * d[1]) - np.pi     # W=(re+t d0, t d1)
        lo, hi = 0., 2.
        for _ in range(200): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) < 0 else (lo, m)
        report('t=%.4f' % lo, [[-re, 0], [-(re + lo * d[0]), lo * d[1]], [0, r0], [re, 0]])
