"""Own test of Theorem 1.3 with large positive jumps of hu.

u = sum_j m_j L_{b_j}(x - a_j),  L_b(x) = (1/2) log(1 + b^2/x^2),
(h L_b)' = pi delta_0 - b/(x^2 + b^2),  P_e * L_b = (1/2) log((x^2+(b+e)^2)/(x^2+e^2)).
So hu has jumps pi m_j, and (hu)' >= -eta with eta = sum m_j/b_j.
f is computed from the formula (3.1); hs by exact integration of the piecewise linear
interpolant of s between the jumps.  Checked: the Fourier transform of f vanishes
outside [0, sigma]; the ratio |f| (1+|x|)^M exp(P_e*u) stays bounded; the ratio
|f| exp(v) can be large near a jump: for m = 2.7 the function f has a double
zero at a, while exp(-u) vanishes there of order 2.7.
"""
import numpy as np
SIG = 1.0; M = 1; K = M + 6
def run(ms, bs, As, T=4000.0, X=60.0, dx=0.1, fine=400):
    ms, bs, As = map(np.array, (ms, bs, As)); eta = (ms/bs).sum(); R = max(1.0, K/(np.pi*SIG - eta)*1.0001)
    assert eta < np.pi*SIG
    smooth = lambda x: np.pi*SIG*x - (ms[:, None]*np.arctan((x[None] - As[:, None])/bs[:, None])).sum(0) - K*np.arctan(x/R)
    jumps = lambda x: np.pi*(ms[:, None]*(x[None] > As[:, None])).sum(0)
    # all points where A crosses a multiple of pi: solve on each piece between the a_j
    ends = np.concatenate([[-T], np.sort(As), [T]]); order = np.argsort(As); cum = np.concatenate([[0], np.cumsum(ms[order])])*np.pi
    pieces = []
    for p in range(len(ends) - 1):
        a, b = ends[p], ends[p + 1]; g = lambda x: smooth(x) + cum[p]
        lo, hi = g(np.array([a]))[0], g(np.array([b]))[0]
        k = np.arange(np.floor(lo/np.pi) + 1, np.ceil(hi/np.pi))
        l, r = np.full(len(k), a), np.full(len(k), b)
        for _ in range(70):
            c = (l + r)/2; big = g(c) > k*np.pi; r = np.where(big, c, r); l = np.where(big, l, c)
        nodes = np.concatenate([[a], (l + r)/2, [b]])
        for i in range(len(nodes) - 1):
            y0, y1 = nodes[i], nodes[i + 1]
            if y1 - y0 < 1e-13: continue
            mid = g(np.array([(y0 + y1)/2]))[0]; n = np.floor(mid/np.pi)
            pieces.append((y0, y1, n, cum[p]))
    y0 = np.array([q[0] for q in pieces]); y1 = np.array([q[1] for q in pieces]); n = np.array([q[2] for q in pieces]); cu = np.array([q[3] for q in pieces])
    parts = []
    near = np.abs((y0 + y1)/2) < 40                 # A is curved near the origin: finer mesh there
    for sel, q in ((near, fine), (~near, 12)):
        th = np.linspace(0, 1, q + 1); nod = y0[sel][:, None] + (y1 - y0)[sel][:, None]*th[None]
        s = smooth(nod.ravel()).reshape(nod.shape) + cu[sel][:, None] - np.pi*n[sel][:, None] - np.pi/2
        parts.append((nod[:, :-1].ravel(), nod[:, 1:].ravel(), s[:, :-1].ravel(), s[:, 1:].ravel()))
    a, b, sa, sb = (np.concatenate(z) for z in zip(*parts))
    x = np.arange(-X, X, dx) + 0.0371
    hs = np.empty(len(x)); be = (sb - sa)/(b - a)
    for i, xx in enumerate(x):
        hs[i] = np.sum((sa + be*(xx - a))*np.log(np.abs((xx - a)/(xx - b))) - be*(b - a))/np.pi
    L = lambda e: sum(m*.5*np.log(((x - c)**2 + (bb + e)**2)/((x - c)**2 + e*e)) for m, bb, c in zip(ms, bs, As))
    lam = .5*np.log(1 + (x/R)**2); v = L(0) + K*lam; w = v + hs
    nn = np.floor((smooth(x) + jumps(x))/np.pi)
    f = np.where(nn % 2 == 0, 1, -1)*np.exp(-w)*np.exp(1j*np.pi*SIG*x)
    Fq = np.arange(-4.5, 5.5, .05); H = np.array([(f*np.exp(-2j*np.pi*q*x)).sum()*dx for q in Fq])
    ins = (Fq > -.026) & (Fq < SIG + .026); leak = np.abs(H[~ins]).max()/np.abs(H).max()
    neg = -hs.min()
    line = f"m={[float(q) for q in ms]} b={[float(q) for q in bs]} eta={eta:.2f} jumps of hu={[round(float(np.pi*q),1) for q in ms]} mesh={fine} | leak outside [0,1]: {leak:.1e}"
    for e in (1.0, .25, .05): line += f" | e={e}: max |f|(1+|x|)^M e^(P_e*u) = {np.max(np.abs(f)*(1 + np.abs(x))**M*np.exp(L(e))):.2e}"
    line += f" | grid maximum of |f|e^v = {np.exp(neg):.2e}"
    # (b) for p = 1.5, theta = .6 (p theta = .9)
    p, t = 1.5, .6; line += f" | (b) p=1.5, theta=.6: {np.sum(np.abs(f)**p*np.exp(p*t*L(0))*(1 + np.abs(x))**M)*dx:.2e}"
    print(line, flush=True)
if __name__ == '__main__':
    for fine in (12, 50, 400): run([0.0], [1.0], [0.3], fine=fine)      # the leak is the interpolation error of s
    run([2.7], [6.0], [0.31])
    run([5.5], [6.0], [2.2])
    run([1.5, 4.2, 0.7], [8.0, 7.0, 3.0], [-7.7, 1.13, 9.4])
    run([12.0], [6.0], [0.0])
