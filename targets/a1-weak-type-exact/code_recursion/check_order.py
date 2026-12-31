# Curated by Paata Ivanisvili
"""Systematic check of the picture in Section 6.2: for every node b of every curved piece on many lines a = const with a jump that keeps a fixed:
is the target b+ < a or in a curved piece (tolerance 2 nodes)?  is that piece an earlier one?  is b+ nondecreasing in b inside a piece (tolerance 1 node)?
usage: check_order.py file.bin amin amax step [thr]"""
import sys; import numpy as np
import io, contextlib
argv = sys.argv; sys.argv = [argv[0], argv[1], "", argv[5] if len(argv) > 5 else ".02"]
src = open(__file__.replace("check_order", "pieces")).read().split("for a in [float(x)")[0]; exec(src)
tot = dict(nodes=0, Ja=0, cross=0, earlier=0, same=0, gap=0, dec=0); exc = []; decl = []
for a in np.arange(float(argv[2]), float(argv[3])+1e-9, float(argv[4])):
    i = int(round(a/st)); c = np.zeros(n); c[1:-1] = -(h[i, 2:]-2*h[i, 1:-1]+h[i, :-2])/st**2; on = np.convolve(c, np.ones(4)/4, 'same') > thr; top = int(2.25*Q/st); r = []; j = i+1
    while j < top:
        if on[j]:
            k = j
            while k+1 < top and on[k+1]: k += 1
            if k-j >= 2: r.append((j, k))
            j = k+1
        else: j += 1
    for m, (j, k) in enumerate(r):
        last = -1
        for q in range(j, k+1):
            jb, ja = jump(i, q), jump(q, i); tot['nodes'] += 1
            if ja[0] < jb[0]-1e-12: tot['Ja'] += 1; continue
            t = int(round(jb[1]/st))
            if t < last-1: tot['dec'] += 1; decl.append((round(z[i], 2), round(z[q], 2)))
            last = max(last, t)
            if t < i+1: tot['cross'] += 1; continue
            w = [s for s, (u, v) in enumerate(r) if u-2 <= t <= v+2]
            if any(s < m for s in w): tot['earlier'] += 1
            elif w: tot['same'] += 1; exc.append((round(z[i], 2), round(z[q], 2), round(z[t], 2)))
            else: tot['gap'] += 1; exc.append((round(z[i], 2), round(z[q], 2), round(z[t], 2)))
print("Q=%g, lines a = %s..%s step %s:" % (Q, argv[2], argv[3], argv[4]), tot)
if exc: print("  targets not in an earlier piece (a,b,b+): number %d, smallest a %.2f; examples %s" % (len(exc), min(e[0] for e in exc), [tuple(float(x) for x in e) for e in exc[::max(1, len(exc)//6)][:7]]))
if decl: print("  b+ decreasing inside a piece: number %d, examples %s" % (len(decl), [tuple(float(x) for x in e) for e in decl[::max(1, len(decl)//6)][:7]]))
