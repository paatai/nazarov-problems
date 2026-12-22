# Curated by Paata Ivanisvili
"""The chain used in Theorem J of audit_hostile_A.md: a near block [1,L], blocks of arbitrary structure inside one scale (step of Lemma 8.2, no gap condition)
and short clusters with x_j - max(previous) - 1 >= x_{j-r} (first bound of Lemma 2.4 and Lemma 2.3), in any order, delta=psi:
   cost(K') <= cost([1,L]) prod_P 2(e(5+2l/d_i)/eta_i)^{d_i} prod_{last min(m,r) short} D([x,x+w])^{1/2},
and the summed form (8.1): prod_P 2(e(5+2l/d_i)/eta)^{d_i} <= (8/(th eta))^n prod (n/d_i)^{d_i} rho^{-th}, th<=1/8, eta=min eta_i."""
import random, sys
import mpmath as mp
mp.mp.dps = 50
from check_psi_core import psi_coeffs, ld
random.seed(int(sys.argv[1])); CASES = int(sys.argv[2])
w1 = w2 = -mp.inf; blocks = [0, 0]
for case in range(CASES):
    q0 = random.randint(1, 3); pts = sorted(random.random() for _ in range(2*q0))
    arcs = [(mp.mpf(pts[2*i]), mp.mpf(pts[2*i+1])) for i in range(q0)]
    l = mp.mpf(random.choice([.5, 2, 6, 15])); r = random.choice([1, 2]); w = random.randint(0, 2); L = random.randint(0, 3)
    kinds = [random.choice("PPs") for _ in range(random.randint(2, 5))]
    K, prev, xs = [], L, []
    for kd in kinds:
        if kd == "s":
            lo = prev+1 if len(xs) < r else max(prev+1, xs[len(xs)-r]+prev+1)
            B = [lo]+[lo+t for t in range(1, w+1) if random.random() < .5]; xs.append(lo)
        else:
            lo = prev+1; hi = max(lo, int(random.uniform(1.2, 2.5)*lo)); B = sorted(random.sample(range(lo, hi+1), random.randint(1, min(5, hi-lo+1))))
        if B[-1] > 55:
            if kd == "s": xs.pop()
            break
        K.append((kd, B)); prev = B[-1]
    if not K: continue
    head = list(range(1, L+1)); A = head+[k for _, B in K for k in B]
    d = psi_coeffs(arcs, l, prev+w+2); lc = lambda S: (ld(d, S)-ld(d, [0]+S))/2
    P = [(B[-1], len(B), mp.mpf(B[0])/B[-1]) for kd, B in K if kd == "P"]
    step = [mp.log(2)+n*(1+mp.log(5+2*l/n)-mp.log(e)) for _, n, e in P]
    short = xs[max(0, len(xs)-r):]
    bound = lc(head)+sum(step)+sum(ld(d, list(range(x, x+w+1)))/2 for x in short)
    w1 = max(w1, lc(A)-bound); assert lc(A) <= bound+mp.mpf(10)**-20
    if P:
        n = sum(p[1] for p in P); e = min(p[2] for p in P); th = mp.mpf(random.uniform(.01, .125))
        big = n*mp.log(8/(th*e))+sum(p[1]*mp.log(mp.mpf(n)/p[1]) for p in P)+th*l
        w2 = max(w2, sum(step)-big); assert sum(step) <= big
    blocks[0] += len(P); blocks[1] += len(xs)
print("seed", sys.argv[1], "cases", CASES, "blocks of a scale / short clusters:", blocks, "; chain: max(log cost - log bound) =", mp.nstr(w1, 5), "; (P'): max =", mp.nstr(w2, 5))
