# Curated by Paata Ivanisvili
# D(p;b)/m for p = (exp(i s (x-t)) - 1)^m, canonical measure of E, compared with log(4/|E|).
# Midpoint rule: about three correct digits near the zeros of p (interior case: exact value 1.50606, here 1.5057). Evidence only.
import numpy as np
def nodes(E, N=4000):
    # canonical measure of a finite union of intervals: preimages of the arcsine law under G
    a = np.array([e[0] for e in E]); b = np.array([e[1] for e in E]); d = (b-a).sum(); K = len(E)
    th = (np.arange(N)+.5)*np.pi/N; y = np.cos(th); X = []; W = []
    for yy in y:
        # (y-1) prod(x-a) - (y+1) prod(x-b) = 0
        c = (yy-1)*np.poly(a)-(yy+1)*np.poly(b); r = np.sort(np.roots(c).real)
        Gp = []
        for x in r:
            T = np.prod((x-a)/(x-b)); dT = T*np.sum(1/(x-a)-1/(x-b)); Gp.append(-2*dT/(T-1)**2)
        X += list(r); W += list(2/(d*np.array(Gp))/N)
    return np.array(X), np.array(W), d
def D(E, s, t, b, X, W):
    return np.log(abs(2*np.sin(s*(b-t)/2)))-np.sum(W*np.log(np.abs(2*np.sin(s*(X-t)/2))+1e-300))
X, W, d = nodes([(0., 1.)])
print('mass', W.sum(), 'interior: E=[0,1], b=1/2, s=2pi, t=0:', D([(0,1)], 2*np.pi, 1e-9, .5, X, W), 'log4', np.log(4))
for E in ([(0., 1.)], [(0.,.5)], [(.5, 1.)], [(0., .25), (.75, 1.)], [(.25, .5), (.75, 1.)], [(.2, .3), (.7, .8)], [(.1, .4), (.6, .9)], [(.8, 1.)], [(.4, .5), (.9, 1.)]):
    X, W, d = nodes(E); best = (-9, 0, 0)
    for s in np.concatenate([np.linspace(.05, 12.5, 180), np.linspace(12.6, 60, 120)]):
        for e in E:
            for t in np.linspace(e[0], e[1], 41):
                if abs(np.sin(s*t/2)) < 1e-6: continue
                v = D(E, s, t, 0., X, W)
                if v > best[0]: best = (v, s, t)
    print(E, 'max D/m - log(4/|E|) = %.4f' % (best[0]-np.log(4/d)), 'at s=%.2f t=%.3f' % best[1:])
