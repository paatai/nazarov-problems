"""Exact check of the test functions of the two-ended chain (Section 2 of the report), infinite chain.

Sites (sig, j): sig=1: position u = D-2^j, target end D; sig=0: position u = 2^j, target end 0; D = 2^L.
Coin at (sig, j): j < L: up (to j+1) with prob. 1/4, down (to j-1) with 3/4; j = 0, down: one unit step to the end, stop.
j = L: with prob. p0 = 2^-m cross to (1-sig, L), else down.
State (F0, F1), f = F0+F1, y = D F1 = f u - A.  A coin at position u changes (F0, F1) by (1-u/D, u/D) * df.
Strategy: down -> the component of the wrong end becomes 0; up -> compensated.
Printed: sup over all start positions u of E|b|^s, the defect of E b = 1, the largest |A| at a stop.
usage: chain_check.py s m L
"""
import sys
from collections import defaultdict
s = float(sys.argv[1]); m = int(sys.argv[2]); L = int(sys.argv[3]); D = 2 ** L; p0 = 2.0 ** -m


def coin(sig, j, F0, F1, up):
    """returns [(prob, sig', j', F0', F1')], j' = -1 is the stop"""
    d = 2.0 ** (j - L)
    G, H = (F0, F1) if sig == 1 else (F1, F0)          # G: component of the wrong end, moves by d*df
    out = []
    for pr, isup in ((1 - up, False), (up, True)):
        if pr == 0:
            continue
        df = -G / d if not isup else (1 - up) / up * G / d
        G1 = 0.0 if not isup else G / up
        H1 = H + (1 - d) * df
        F = (G1, H1) if sig == 1 else (H1, G1)
        if isup:
            out.append((pr, 1 - sig, L) + F if j == L else (pr, sig, j + 1) + F)
        else:
            out.append((pr, sig, j - 1) + F)
    return out


def cost(sig, j, F0, F1, up=None, tol=1e-7):
    """E|b|^s, E b, max |A| when arriving at site (sig, j) with (F0, F1)"""
    tot = mean = 0.0; amax = 0.0; left = 0.0
    todo = [(1.0, sig, j, F0, F1, up)]
    memo = defaultdict(float)
    while todo:
        new = defaultdict(float)
        for w, a, i, x, y, u0 in todo:
            pu = u0 if u0 is not None else (p0 if i == L else 0.25)
            for pr, a1, i1, x1, y1 in coin(a, i, x, y, pu):
                if x1 == 0 and y1 == 0:
                    continue
                if i1 == -1:
                    tot += w * pr * abs(x1 + y1) ** s; mean += w * pr * (x1 + y1)
                    A = x1 * D if a1 == 1 else -y1 * D
                    amax = max(amax, abs(A))
                    continue
                if w * pr * max(abs(x1), abs(y1)) ** s < tol * 1e-3:
                    left += w * pr * (abs(x1) + abs(y1)) ** s; mean += w * pr * (x1 + y1)
                    continue
                new[(a1, i1, round(x1, 12), round(y1, 12))] += w * pr
        todo = [(w,) + k + (None,) for k, w in new.items()]
    return tot, mean, amax, left


worst = (0,); defect = 0; Amax = 0; LEFT = 0
for sig in (1, 0):
    for u in range(D + 1):
        x = u / D; dist = D - u if sig == 1 else u
        for j in range(L + 1):
            # nodes that move from level j+1 or j-1 to level j, or stand at level j, or cross
            if not (2 ** (j - 1) <= dist <= 2 ** (j + 1) or j == L):
                continue
            t, mean, a, left = cost(sig, j, 1 - x, x)
            defect = max(defect, abs(mean - 1)); Amax = max(Amax, a); LEFT = max(LEFT, left)
            if t > worst[0]:
                worst = (t, sig, j, u)
print(f's={s} m={m} L={L}: sup E|b|^s = {worst[0]:.3f} at (sig,j,u)={worst[1:]}, |E b - 1| <= {defect:.1e}, max|A| at stops = {Amax:.1e}, cut part {LEFT:.1e}; '
      f'p0^(2-s) = {p0**(2-s):.3f}')
