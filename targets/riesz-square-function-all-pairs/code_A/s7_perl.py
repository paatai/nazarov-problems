# Curated by Paata Ivanisvili
# s=7: exact per-l condition P(X, X-lambda_l) >= 0 for X >= lambda_l (a cubic in X for each l)
import numpy as np, sys
from s7_scan import AB
def window(d, ks, lmax=60):
    good = []
    for k in ks:
        A, B = AB(d, k)
        fine = True
        for l in range(lmax + 1):
            lam = l * (l + d - 2)
            # P(X, X-lam) = A(X) + (X-lam) B(X)
            C = A + np.poly1d([1, -lam]) * B
            Xs = np.concatenate([np.linspace(lam, lam + 4 * d * d, 4001), np.geomspace(lam + 4 * d * d, 1e9, 400)])
            if C(Xs).min() < 0: fine = False; break
        if fine: good.append(k)
    return (round(min(good), 4), round(max(good), 4)) if good else None
if __name__ == "__main__":
    ks = np.linspace(0.8, 2.2, 281)
    for d in [int(x) for x in sys.argv[1].split(',')]:
        print(d, 'per-l k-window:', window(d, ks), flush=True)
