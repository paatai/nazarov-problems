# Curated by Paata Ivanisvili
"""How much does the recursion (2.4)-(2.6) amplify a small perturbation of p_n(i)?   usage: amplification.py main.tex
For every round n0 and every direction (one component i, relative size 1e-60) the perturbed recursion is run to the last round
with the fixed thresholds of Table 2; 200 digits. Printed: the relative change of P_100, of the last law l_100 and of the density of I,
divided by the relative size of the perturbation (for a perturbation after round n0 that keeps the sum of the p_n0(i))."""
import re, sys
from math import comb
import mpmath as mp
mp.mp.dps = 200
tex = open(sys.argv[1], encoding="utf8").read()
eps = mp.mpf(10)**-60
for d, q in ((7, 3), (10, 4)):
    i0 = tex.index("{$d=%d$, $q=%d$}" % (d, q))
    j0 = min(x for x in (tex.find("\\midrule", i0), tex.find("\\bottomrule", i0)) if x > 0)
    th = [None]+[int(x) for x in re.findall(r"\d+", tex[i0:j0].split("\n", 1)[1])]
    J = len(th)-1
    pi = [None]+[[min(mp.mpf(1), max(mp.mpf(0), mp.mpf(th[n])/1000-i)) for i in range(d+1)] for n in range(1, J+1)]
    D = range(1, d+1)

    def step(n, p, v):                                  # p: law seen from an available neighbour; v: law of a vertex; returns also P(joins)
        P = sum(p); l = [x/P for x in p]
        a = sum(l[i]*pi[n][i] for i in D); g = sum(l[i]*pi[n][i]*(1-a)**(i-1) for i in D); s = sum(l[i]*(1-pi[n][i])*(1-g)**(i-1) for i in D)
        r = 1-g-s
        join = sum(v[i]*pi[n][i]*(1-a)**i for i in range(d+1))
        p2 = [mp.mpf(0)]+[sum(p[i]*(1-pi[n][i])*comb(i-1, k-1)*s**(k-1)*r**(i-k) for i in range(k, d+1)) for k in D]
        v2 = [sum(v[i]*(1-pi[n][i])*comb(i, k)*s**k*r**(i-k) for i in range(k, d+1)) for k in range(d+1)]
        return p2, v2, join
    traj = [([mp.mpf(0)]*d+[mp.mpf(1)], [mp.mpf(0)]*d+[mp.mpf(1)], mp.mpf(0))]
    for n in range(1, J+1):
        p2, v2, jn = step(n, traj[-1][0], traj[-1][1]); traj.append((p2, v2, traj[-1][2]+jn))
    pe, ve, Ie = traj[-1]; Pe = sum(pe); le = [x/Pe for x in pe]
    print("d=%d: density of I %s, P_%d = %s" % (d, mp.nstr(Ie, 9), J, mp.nstr(Pe, 7)))
    print("   perturbed after round: factor for P_J, for the last law l_J (largest component), for the density of I (absolute)")
    for n0 in (1, 2, 3, 5, 8, 12, 20, 40, 60, 80, 95):
        best = [mp.mpf(0)]*3
        for i in D:
            p, v, I = traj[n0]
            if p[i] < mp.mpf(10)**-30: continue
            P = sum(p); q1 = list(p); q1[i] *= 1+eps; f = P/sum(q1); q1 = [x*f for x in q1]
            V = sum(v); w = list(v); w[i] *= 1+eps; f = V/sum(w); w = [x*f for x in w]
            size = max(abs(a-b)/P for a, b in zip(q1, p))
            if size == 0: continue
            for n in range(n0+1, J+1):
                q1, w, jn = step(n, q1, w); I += jn
            Q = sum(q1); ch = (abs(Q/Pe-1), max(abs(a/Q-b) for a, b in zip(q1, le)), abs(I-Ie))
            best = [max(b, c/size) for b, c in zip(best, ch)]
        print("   %3d: %s  %s  %s" % (n0, *(mp.nstr(b, 3) for b in best)))
