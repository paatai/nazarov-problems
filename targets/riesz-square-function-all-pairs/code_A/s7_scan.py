# Curated by Paata Ivanisvili
# s=7 (H=4): multiplier = const*(d-6)*tau^2*P(X,Y), Y=tau^2, X=lambda_l+Y; P = A(X)+Y*B(X) (from odd_cert.py)
# sufficient for all l: A(X)>=0 and A(X)+X*B(X)>=0 for all X>=0. Find the k-window for each d.
import numpy as np, sys
def AB(d, k):
    A = np.poly1d([k + 2, -(6*d*k - 12*d - 19*k + 58), -(15*d**2*k - 14*d**2 - 100*d*k + 112*d + 157*k - 230),
                   4*d**3*k - 4*d**3 - 47*d**2*k + 70*d**2 + 170*d*k - 284*d - 175*k + 290])
    B = np.poly1d([d**2*k - 2*d**2 + 24*d - 32, 4*d**3*k - 4*d**3 - 31*d**2*k + 54*d**2 + 64*d*k - 136*d - 32])
    return A, B
def ok(d, k, Xmax=None):
    A, B = AB(d, k)
    C = A + np.poly1d([1, 0]) * B
    Xs = np.concatenate([np.linspace(0, 4 * d * d, 20001), np.geomspace(4 * d * d, 1e9, 2000)])
    return min(A(Xs).min(), C(Xs).min()) >= 0
if __name__ == "__main__":
    for d in [8, 9, 10, 12, 13, 14, 16, 20, 25, 30, 40, 60, 100, 200, 1000]:
        ks = np.linspace(-1.9, 20, 4380)
        good = [k for k in ks if ok(d, k)]
        print(d, 'k-window (sufficient test):', (round(min(good), 3), round(max(good), 3)) if good else None, flush=True)
