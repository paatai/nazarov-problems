# Curated by Paata Ivanisvili
"""The families of bodies that the paper uses for sharpness, as polytopes in dimension 3 (exact formulas) and as integrals: the quotients must approach the constants from below. Evidence only."""
import sys, os, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['x', '3', '0', '5']
exec(open(HERE+'/random_bodies.py').read().split("if __name__ == '__main__':")[0])
def show(name, P, pr, col, C):
    c, D, mw, R, rad, gauge, V, vol, S, E = data(P); X, Y = pr
    a, b = c[X], c[Y]
    if 'i' in pr:
        Z = X if Y == 'i' else Y; w = c[Z]-c['i']; w = w/max(1e-12, np.linalg.norm(w)); cc = [c['inc'](w), c['inc'](-w)]; a = c[Z]; b = max(cc, key=lambda q: np.linalg.norm(a-q))
    z = a-b; l = np.linalg.norm(z); v = [-gauge(z).fun, l/D, l/mw, l/R]
    print("  %-34s %s,%s "%(name, X, Y)+"  ".join("%s %.4f (<%.4f)"%(n, v[k], q) for n, k, q in zip(('width', 'diam', 'mw', 'R'), range(4), C) if k in col))
sph = lambda n: (lambda i: np.stack([np.cos(math.pi*(3-math.sqrt(5))*i)*np.sqrt(1-((2*i+1)/n-1)**2), np.sin(math.pi*(3-math.sqrt(5))*i)*np.sqrt(1-((2*i+1)/n-1)**2), (2*i+1)/n-1], 1))(np.arange(n))
disc = lambda n: np.stack([np.cos(2*math.pi*np.arange(n)/n), np.sin(2*math.pi*np.arange(n)/n)], 1)
print("d=3"); T3 = T
for e in (.1, .03):
    E1 = np.vstack([e*e*sph(60), [[1, sy*(1-e)*e*e, sz*e] for sy in (-1, 1) for sz in (-1, 1)]])       # (3.1)
    for pr in ('gi', 'bi', 'si'): show("(3.1), eps=%.2f"%e, E1, pr, (0, 1, 2, 3), T['gi'] if pr != 'si' else (1, 9, 1/(2*gd), 9))
    q = np.array([[math.cos(2*math.pi*k/3), math.sin(2*math.pi*k/3), 0] for k in range(3)])
    show("3.5 simplex, eps=%.2f"%e, np.vstack([q, (1-e)*q[0]+e*e*sph(60)]), 'io', (1,), T['io']); show("3.5 segment, eps=%.2f"%e, np.vstack([[1, 0, 0], [-1, 0, 0], np.array([1-2*e, 0, 0])+e*e*sph(60)]), 'io', (2, 3), T['io'])
    K = np.array([[1, 0, 0], [-1, 0, 0]]+[[s*(1-e), z*e, e*e] for s in (-1, 1) for z in (-1, 1)])
    for pr in ('go', 'bo'): show("4.5 two centroids, eps=%.2f"%e, K, pr, (0,), T[pr])
    show("4.5 incentre, eps=%.2f"%e, np.vstack([[1, 0, 0], [-1, 0, 0], np.array([0, 0, 1-2*e])+e*e*sph(60)]), 'io', (0,), T['io'])
    show("4.5 Steiner, delta=%.2f"%e, np.vstack([[1, 0, 0], [-1, 0, 0], np.hstack([(1-e)*disc(60), np.full((60, 1), e*math.sqrt(2*e-e*e))])]), 'so', (0,), T['so'])
    L = .5/e; show("5.4 s,i, L=%.0f"%L, np.vstack([.05*sph(60), [[1, a*.025, b*L] for a in (-1, 1) for b in (-1, 1)]]), 'si', (0,), T['si'])
    show("5.6 s,b, L=%.0f"%L, np.array([[0, a*L, b*L**3] for a in (-1, 1) for b in (-1, 1)]+[[1, 0, b*(L**3+L*L)] for b in (-1, 1)]), 'sb', (0,), T['sb'])
    eta = 4/3*cd; a0 = math.acos(eta); arc = [[math.sin(x), math.cos(x)] for x in np.linspace(-a0, a0, 25)]; th = 2.*e
    show("(6.11) circumradius, theta=%.2f"%th, np.array([[1, 0, 0], [-1, 0, 0]]+[[x, y*math.cos(t), y*math.sin(t)] for x, y in arc for t in np.linspace(-th, th, 5)]), 'go', (3,), T['go'])
print("exact ratios for the double cone of Section 7.5, d = 4, 6, 9, 12: (|g-o|/mean width) / constant -> 1; mean width by quadrature")
from scipy.integrate import quad
from scipy.special import beta as Beta
for dd in (4, 6, 9, 12):
    g_ = Gam(dd/2)/(math.sqrt(math.pi)*Gam((dd+1)/2)); r = []
    for e in (.1, .01, .001):
        s0 = math.sqrt(1-e*e); h1, h2 = 1+s0, 1-s0; g = (h1*(-1+dd/(dd+1)*h1)+h2*(1-dd/(dd+1)*h2))/2
        hK = lambda x: max(abs(math.cos(x)), s0*math.cos(x)+e*math.sin(x)); w = 2*quad(lambda x: hK(x)*math.sin(x)**(dd-2), 0, math.pi, points=[math.pi/2], limit=400)[0]/Beta((dd-1)/2, .5); r.append(g/w/((dd-1)/(2*(dd+1)*g_)))
    print("  d=%d: "%dd+"  ".join("%.5f"%x for x in r))
