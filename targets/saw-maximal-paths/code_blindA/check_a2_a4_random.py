"""Evidence: on random environments (d=2, n=9, Theta={0,1/2,1}) check
 (A2) |Pi_max| >= 2^ceil(k/(2d+1)) for every pi in Pi_max with k bifurcations;
 (A4) after raising all sub-1 weights of some pi in Pi_max to 1, Pi_max(omega') is a subset of Pi_max(omega)."""
import random, math
from fractions import Fraction
from check_a2 import saws, free_turns

def main():
    rnd = random.Random(3)
    n, d = 9, 2
    P = list(saws(n, d))
    Theta = [Fraction(0), Fraction(1, 2), Fraction(1)]
    probs = [0.3, 0.3, 0.4]
    bad2 = bad4 = 0
    for trial in range(150):
        w = {}
        def om(x):
            if x not in w: w[x] = rnd.choices(Theta, probs)[0]
            return w[x]
        W = [sum(om(x) for x in p) for p in P]
        M = max(W)
        Pm = [p for p, v in zip(P, W) if v == M]
        for p in Pm:
            ft = free_turns(p)
            k = sum(1 for kk, ys in ft.items() if om(p[kk]) == om(ys))
            if len(Pm) < 2 ** math.ceil(k / (2 * d + 1)): bad2 += 1
        p0 = rnd.choice(Pm)
        w2 = dict(w)
        for x in p0:
            if w2[x] < 1: w2[x] = Fraction(1)
        W2 = [sum(w2.get(x, om(x)) for x in p) for p in P]
        M2 = max(W2)
        Pm2 = {tuple(p) for p, v in zip(P, W2) if v == M2}
        if M2 != n + 1 or not Pm2 <= {tuple(p) for p in Pm}: bad4 += 1
    print("trials=150, A2-consequence failures:", bad2, " A4-inclusion failures:", bad4)

if __name__ == "__main__":
    main()
