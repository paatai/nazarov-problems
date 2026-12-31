# Curated by Paata Ivanisvili
"""Curved pieces of b -> g(a,b), b>=a, on single lines a, with the active jump (Jb: a fixed; Ja: b fixed) at the ends of each piece.
A piece is a maximal run of nodes where the curvature averaged over 4 nodes exceeds thr*max.  usage: pieces.py file.bin a1,a2,... [thr]"""
import sys; from rd import *
d = readgrid(sys.argv[1]); z, tk, h, Q, n, K = d['z'], d['tk'], d['h'], d['Q'], d['n'], d['K']; st = z[1]; thr = float(sys.argv[3]) if len(sys.argv) > 3 else .02
H = np.memmap(sys.argv[1], float, 'r', offset=8+8+8*n+8*(K+1)+8*n*n, shape=(K+1, n, n))
def row(i, t):
    lo = min(int(t/Q*K), K-1); k1 = lo+1; k2 = min(lo+2, K); f_ = (tk[k1]-t)/(tk[k2]-tk[k1]) if k2 > k1 else 0; return H[k1, i]+f_*(H[k1, i]-H[k2, i])
def jump(i, j):
    best = (1e9, 0)
    for jp in range(n):
        t = (z[i]+z[jp])/2-h[i, jp]; zm = 2*z[j]-z[jp]
        if t >= Q or zm < 0 or zm > z[-1] or abs(jp-j) < 5: continue
        v = 2*h[i, j]-h[i, jp]-np.interp(zm, z, row(i, max(t, 0)))
        if v < best[0]: best = (v, z[jp])
    return best
for a in [float(x) for x in sys.argv[2].split(',')]:
    i = int(round(a/st)); c = np.zeros(n); c[1:-1] = -(h[i, 2:]-2*h[i, 1:-1]+h[i, :-2])/st**2; s = np.convolve(c, np.ones(4)/4, 'same'); on = s > thr; r = []; j = i+1; top = int(2.35*Q/st)
    while j < top:
        if on[j]:
            k = j
            while k+1 < top and on[k+1]: k += 1
            if k-j >= 2: r.append((j, k))
            j = k+1
        else: j += 1
    print("a=%.3f" % z[i])
    for j, k in r:
        out = []
        for q in (j+1, (j+k)//2, k-1):
            jb, ja = jump(i, q), jump(q, i); out.append("b=%.2f:%s" % (z[q], "Jb->%.2f(%.0e)" % (jb[1], jb[0]) if jb[0] <= ja[0] else "Ja->%.2f(%.0e)" % (ja[1], ja[0])))
        print("   [%.2f,%.2f] mass %.4f  %s" % (z[j], z[k], c[j:k+1].sum()*st, "  ".join(out)))
