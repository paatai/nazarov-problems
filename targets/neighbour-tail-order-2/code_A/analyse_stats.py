# Curated by Paata Ivanisvili
# N066: summary of the output of separatrix_stats.cpp (files given on the command line).
# Prints the tail of the life of separatrices (clock at distance 0.1) and small-ball probabilities of |V_a| and nu_a.
import sys
import numpy as np

rows = []
for name in sys.argv[1:]:
    rows.append(np.loadtxt(name, comments="#"))
d = np.concatenate(rows)
absF, absf, life, minX, flag = d[:, 3], d[:, 4], d[:, 5], d[:, 6], d[:, 8]
V = d[:, 9::2]
nu = d[:, 10::2]
A = [0.5, 1, 2, 3, 4]
n = len(d)
print("Curated by Paata Ivanisvili")
print("separatrices:", n, " left the disc of radius 13:", int((flag == 1).sum()), " alive at time 12:", int((flag == 2).sum()))
print("\nTail of the life: t, number, P(life > t), local rate -d log P/dt (expected limit 2)")
prev = None
for t in np.arange(0, 7.01, 0.5):
    k = int((life > t).sum())
    p = k / n
    rate = float("nan") if prev is None or k == 0 else -np.log(p / prev) / 0.5
    print("%4.1f %8d %.3e %6.2f" % (t, k, p, rate))
    prev = p if k else None
for j, a in enumerate(A):
    sel = life > a + 0.5
    m = int(sel.sum())
    if m < 50:
        continue
    v, u = V[sel, j], nu[sel, j]
    print("\na = %.1f, separatrices with life > a + 0.5: %d" % (a, m))
    print("  quantiles 1e-3,1e-2,0.1,0.5 of |V_a|:", " ".join("%.3e" % q for q in np.quantile(v, [1e-3, 1e-2, 0.1, 0.5])))
    print("  quantiles 1e-3,1e-2,0.1,0.5 of nu_a :", " ".join("%.3e" % q for q in np.quantile(u, [1e-3, 1e-2, 0.1, 0.5])))
    print("  minimum of |V_a| and of nu_a: %.3e %.3e" % (v.min(), u.min()))
    for e in [0.3, 0.1, 0.03, 0.01]:
        print("  eps=%.2f: P(|V_a|<eps)=%.3e (n=%d)  P(nu_a<eps)=%.3e (n=%d)" % (e, (v < e).mean(), (v < e).sum(), (u < e).mean(), (u < e).sum()))
print("\nSmallest values of nu_a for separatrices with life > a + 0.5 (columns: |F(s)|, |f(s)|, life, min|X|, |V_a|, nu_a)")
for j, a in enumerate(A):
    sel = np.where(life > a + 0.5)[0]
    if len(sel) < 50:
        continue
    o = sel[np.argsort(nu[sel, j])[:4]]
    for i in o:
        print("  a=%.1f  %.3f %.3f %.2f %.4f %.3e %.3e" % (a, absF[i], absf[i], life[i], minX[i], V[i, j], nu[i, j]))
