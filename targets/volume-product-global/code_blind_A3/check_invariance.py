"""Curated by Paata Ivanisvili
Invariance test for the bodies of check_ratio.py (evidence only).  D(M) and delta(K,M) do not change if K is replaced by its image under diag(I_p, tau I_q).
Every l_1.5-sum, l_4-sum and product of two balls of check_ratio.py is computed in three positions (relative size of the q-block multiplied by 0.75, 1, 1.3)."""
import numpy as np
from check_ratio import run
from check_more import lsum
def prod(c):                                       # |x_p| <= 1, |x_q| <= c
    A = np.arctan2(1.0, c); return (lambda x: np.where(x > A, -np.log(np.sin(x)), np.log(c)-np.log(np.maximum(np.cos(x), 1e-300)))), (lambda x: np.where(x > A, -1/np.tan(x), np.tan(x))), A
if __name__ == "__main__":
    worst = 0
    for n in (12, 20, 50, 200):
        for q in (1, 2, n//2):
            p = n-q; c0 = np.sqrt(3/(p+2)) if q == 1 else np.sqrt((q+2)/(p+2))
            for nm, mk, base in (("l_1.5-sum", lambda c: (*lsum(1.5, c), None), 1.0), ("l_4-sum", lambda c: (*lsum(4.0, c), None), 1.0), ("product", prod, c0)):
                R = [run(p, q, *mk(base*t))[:2] for t in (0.75, 1.0, 1.3)]; D, d = np.array(R).T; sp = max(D.max()/D.min(), d.max()/d.min())-1; worst = max(worst, sp)
                print(f"n={n:3d} q={q:3d} {nm:10s} n^2 D/delta = {', '.join(f'{n*n*a/b:.4f}' for a, b in R)}   largest relative difference of D or delta: {sp:.1e}", flush=True)
    print(f"largest relative difference in the table: {worst:.1e}")
