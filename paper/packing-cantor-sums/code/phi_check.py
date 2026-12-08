"""Independent numerical check of the bound (5.2) of Theorem 5.1 of the paper. Evidence only.

C_lam(r) = P(|A + lam*B| <= r), A = (1-a) sum eps_j a^j, B = (1-b) sum eps'_k b^k,
eps i.i.d. with P(+-1)=1/4, P(0)=1/2.  Exact pruned enumeration in float64 with a
rigorous truncation sandwich (independent re-implementation, not a copy of bb.py):
digits are processed in decreasing size; a partial sum S is dropped when |S| > r + T,
T = a^{j'} + lam b^{k'} (bound on all unprocessed digits); stop when T <= tol*r; then
    P(|S| <= r - T) <= C(r) <= P(|S| <= r + T).
Usage: python3 phi_check.py crosscheck | theoremA
"""
import sys
import numpy as np


def corr(a, b, lam, r, tol=2e-3, cap=3e7):
    S = np.zeros(1)
    W = np.ones(1)
    j = k = 0
    while True:
        ta, tb = a ** j, lam * b ** k
        if ta + tb <= tol * r:
            break
        if (1 - a) * ta >= (1 - b) * tb:
            c = (1 - a) * ta
            j += 1
        else:
            c = (1 - b) * tb
            k += 1
        S = np.concatenate((S - c, S, S + c))
        W = np.concatenate((0.25 * W, 0.5 * W, 0.25 * W))
        T = a ** j + lam * b ** k
        keep = np.abs(S) <= r + T
        S, W = S[keep], W[keep]
        if S.size > cap:
            raise MemoryError
    T = a ** j + lam * b ** k
    return float(W[np.abs(S) <= r - T].sum()), float(W[np.abs(S) <= r + T].sum())


def dims(x):
    return np.log(2) / np.log(1 / x)


def crosscheck():
    # compare with bb_irr1_output.txt (a=0.1, b=0.13, lam=1)
    a, b = 0.1, 0.13
    s = dims(a) + dims(b)
    for n in range(1, 12):
        r = 10.0 ** (-n)
        lo, hi = corr(a, b, 1.0, r)
        print(f"crosscheck a=0.1 b=0.13 n={n:2d} E in [{lo / r ** s:.4f}, {hi / r ** s:.4f}]")


def theoremA(a=0.1, b1=0.1, b2=0.2, nb=200, seed=1):
    c1 = 1 - 2 * b2
    m = int(np.ceil(4 / c1))
    rng = np.random.default_rng(seed)
    bs = np.sort(rng.uniform(b1, b2, nb))
    da = dims(a)
    # explicit constant C_{a,I,m} of (5.6), printed as C_A
    l1, l2 = np.log(1 / b1), np.log(1 / b2)
    C3 = 3 / (2 * c1)
    C4 = l1 / l2 * (1 + (np.log(2) + l2 + np.log(C3)) / (m * l1))
    C2 = 3 / (2 * c1 * b1 ** m)
    dp = dims(b2)
    sig = da + dp
    CA = 6 * (b2 - b1) / ((1 - 2 * a) * c1 * b1 ** m) + C2 ** dp * C4 / (c1 * (1 - 2 * a) * (1 - a ** (1 - sig)))
    print(f"# Theorem A check: a={a} I=[{b1},{b2}] m={m} sigma_+={sig:.4f} C_A={CA:.4e}")
    print("# r  mean_b E_b(r)(lo,hi)  median  max   Phi_est=|I|*mean (upper)")
    for n in range(2, 12):
        r = 10.0 ** (-n)
        Elo, Ehi = [], []
        for b in bs:
            s = da + dims(b)
            lo, hi = corr(a, b, b ** m, r)
            Elo.append(lo / r ** s)
            Ehi.append(hi / r ** s)
        Elo, Ehi = np.array(Elo), np.array(Ehi)
        print(f"{r:.0e}  {Elo.mean():9.3f} {Ehi.mean():9.3f}  {np.median(Ehi):9.3f}  {Ehi.max():9.3f}  "
              f"{(b2 - b1) * Ehi.mean():9.4f}")
        sys.stdout.flush()


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "crosscheck"
    if what == "crosscheck":
        crosscheck()
    else:
        theoremA()
