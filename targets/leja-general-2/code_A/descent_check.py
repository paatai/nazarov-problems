# Curated by Paata Ivanisvili
# Numerical check of the descent (Lemma 8, Proposition 9) on the boundary of the unit square (evidence only).
# 1. tau-Leja sequences on a fine grid of the boundary (random or adversarial choice within the tolerance).
# 2. For a base point y on the bottom side: far measure lambda from the linear programme of lp_scales.py (constant cs = 0.4 or 0.45
#    instead of c_kappa/4; for t >= b the near references have the cost <= -ab/(2t(t+a))).
# 3. Descent with pi_{a,b} = (1-ab|lam|)(b/(a+b) d_{y-a} + a/(a+b) d_{y+b}) + ab lam.  The script checks that all costs outside
#    the switching interval are <= 0 and that inequality (6.1) holds.
import numpy as np
import lp_scales as L
rng = np.random.default_rng(3)
KAP = 0.2


def square_grid(N):
    s = (np.arange(N) + 0.5) / N
    return np.concatenate([s + 0j, 1 + 1j * s, 1 - s + 1j, 1j * (1 - s)])


def leja(G, n, tau, mode):
    V = np.zeros(len(G))
    pts = []
    cur = int(rng.integers(len(G)))
    for j in range(n):
        pts.append(G[cur])
        d = np.abs(G - G[cur])
        d[cur] = 1e-300
        V = V + np.log(d)
        m = V.max()
        cand = np.nonzero(V >= m + np.log(tau) - 1e-12)[0]
        if mode == 'random':
            cur = int(rng.choice(cand))
        else:
            cur = int(cand[np.argmin(np.abs(G[cand] - mode))])
    return np.array(pts), V


def descent(nodes, y, Yl, wl, a0, b0, hfun, tau):
    S = wl.sum()
    a, b = a0, b0
    lhs = hfun(np.array([y]))[0]
    start = (1 - a * b * S) * (b * hfun(np.array([y - a]))[0] + a * hfun(np.array([y + b]))[0]) / (a + b) + a * b * (wl * hfun(Yl)).sum()
    tot, ns, worst = 0.0, 0, -np.inf
    for j in range(len(nodes) - 1, -1, -1):
        x = nodes[j]
        l1, l2 = np.log(abs(x - (y - a)) + 1e-300), np.log(abs(x - (y + b)) + 1e-300)
        c = (1 - a * b * S) * (b * l1 + a * l2) / (a + b) + a * b * (wl * np.log(np.abs(x - Yl) + 1e-300)).sum() - np.log(abs(x - y))
        t = x - y
        inside = abs(t.imag) < 1e-12 and -np.exp(-KAP) * a < t.real < np.exp(-KAP) * b
        tot += c
        if inside and j >= 1:
            ns += 1
            if t.real > 0:
                b = t.real
            else:
                a = -t.real
        elif not inside:
            worst = max(worst, c)
    return lhs, start, tot, ns, worst, start + tot + ns * np.log(1 / tau)


if __name__ == '__main__':
    fm = {}
    for rho, cs, lo in [(0.5, 0.4, 1e-3), (0.2, 0.45, 1e-2), (0.05, 0.45, 1e-1), (0.02, 0.45, 1e-1)]:
        r = L.run(rho, cs, lo)
        if r is not None:
            k = r[1] > 1e-10 * r[1].sum()
            fm[rho] = (r[0][k], r[1][k])
    G = square_grid(4000)
    for tau, mode in [(1.0, 'random'), (0.3, 'random'), (0.3, 0.05 + 0j), (0.1, 0.5j)]:
        nodes, V = leja(G, 400, tau, mode)
        M = V.max()
        hfun = lambda z: M - np.array([np.log(np.abs(zz - nodes) + 1e-300).sum() for zz in z])
        fine = np.linspace(0, 1, 40001)[1:-1] + 0j
        bot = nodes[np.abs(nodes.imag) < 1e-12].real
        dist = np.min(np.abs(fine.real[:, None] - bot[None, :]), axis=1) if len(bot) else np.ones(len(fine))
        goodf = fine[dist > 4e-5]
        far = np.min(np.abs(G[:, None] - nodes[None, :]), axis=1) > 5e-5
        print('tau', tau, 'mode', mode, ' H (grid) %.2f, log n = %.2f' % (hfun(G[far]).max(), np.log(len(nodes))))
        for rho, (Y0, wl) in fm.items():
            y = goodf[np.argmin(np.abs(goodf.real - rho))]
            Yl = y + Y0
            on = np.abs(Yl.imag) < 1e-12
            Yl[on] = np.clip(Yl[on].real, 0, 1)
            a0 = b0 = min(0.45 * rho, 0.15 / np.sqrt(wl.sum()))
            lhs, start, tot, ns, worst, rhs = descent(nodes, y, Yl, wl, a0, b0, hfun, tau)
            print('   rho=%.3f a0/rho=%.3f: h(y)=%.2f <= %.2f = start %.2f + costs %.2f + switches %d*log(1/tau);  worst cost outside J = %.1e  %s'
                  % (rho, a0 / rho, lhs, rhs, start, tot, ns, worst, 'OK' if worst <= 1e-9 and lhs <= rhs + 1e-6 else 'CHECK'))
