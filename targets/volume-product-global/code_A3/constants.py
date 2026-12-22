# Curated by Paata Ivanisvili
"""Table for constructor_A3.md: |lam_k|, E_k|lam_k|, and the largest radius Lam for which condition (4.1) of Theorem 4 holds (floating point; the certified values are checked in verify_table.py)."""
import math
def lam(n, k):
    r = 1.0
    for i in range(k//2):
        r *= (2*i+1)/(n-1+2*i)
    return r*(-1)**(k//2)
def E(n, k):
    return k*(k+n-2)
def mu(n, K=4000):
    """sup over k = 6, 10, 14, ... of E_k |lam_k| (n >= 6)"""
    return max(E(n, k)*abs(lam(n, k)) for k in range(6, K, 4))
if __name__ == "__main__":
    for n in (3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20, 30, 50, 100, 200, 1000):
        print(n, "lam4 %.4g lam6 %.4g" % (lam(n, 4), lam(n, 6)), "E_k|lam_k| for k=6,10,14,50: ", ["%.4g" % (E(n, k)*abs(lam(n, k))) for k in (6, 10, 14, 50)])
