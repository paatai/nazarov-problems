"""Inspect an optimizer output (theta saved by opt_xy.py): where the T0-1 charge sits, as seen by the w-walk."""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])


def unpack(th, N, lim=0.999999):
    nint = 2 ** N - 1
    tx = np.tanh(th[:nint]) * lim
    ty = np.tanh(th[nint:]) * lim
    X, Y, off = [], [], 0
    for k in range(N):
        X.append(tx[off:off + 2 ** k]); Y.append(ty[off:off + 2 ** k]); off += 2 ** k
    S = [np.ones(1)]
    PW = [np.ones(1)]; PV = [np.ones(1)]
    for k in range(N):
        S.append(np.stack([S[k] * (1 + X[k]) * (1 + Y[k]), S[k] * (1 - X[k]) * (1 - Y[k])], 1).reshape(-1))
        PW.append(np.stack([PW[k] * (1 + Y[k]) / 2, PW[k] * (1 - Y[k]) / 2], 1).reshape(-1))
        PV.append(np.stack([PV[k] * (1 + X[k]) / 2, PV[k] * (1 - X[k]) / 2], 1).reshape(-1))
    Xb = [None] * (N + 1); Xb[N] = np.zeros(2 ** N)
    ELL = [None] * N
    for k in range(N - 1, -1, -1):
        axy = np.abs(X[k] * Y[k])
        XL, XR = Xb[k + 1][0::2], Xb[k + 1][1::2]
        ELL[k] = 4 * axy * (4 * axy * S[k] + XL + XR)
        Xb[k] = 4 * axy * S[k] + (XL + XR) / 2
    return X, Y, S, PW, PV, Xb, ELL


if __name__ == "__main__":
    path = sys.argv[1]
    N = int(sys.argv[2])
    th = np.load(path)
    X, Y, S, PW, PV, Xb, ELL = unpack(th, N)
    print("depth | w-walk T1 charge | v-walk T2 charge | w-walk P2 charge | v-walk P3 charge | mean s(w) | mean |x|(w) | mean |y|(w)")
    for k in range(N):
        t1 = np.sum(PW[k] * ELL[k]); t2 = np.sum(PV[k] * ELL[k])
        p2 = np.sum(PW[k] * 4 * Y[k] ** 2 * S[k]); p3 = np.sum(PV[k] * 4 * X[k] ** 2 * S[k])
        print("%2d | %8.3f | %8.3f | %8.3f | %8.3f | %7.3f | %5.3f | %5.3f" % (
            k, t1, t2, p2, p3, np.sum(PW[k] * S[k]), np.sum(PW[k] * np.abs(X[k])), np.sum(PW[k] * np.abs(Y[k]))))
    # top nodes by w-walk T1 charge
    rows = []
    for k in range(N):
        for i in range(2 ** k):
            rows.append((PW[k][i] * ELL[k][i], k, i))
    rows.sort(reverse=True)
    print("\ntop nodes by w-walk T1 contribution: (contrib, depth, index, piw, piv, s, x, y, Xbar, m/sqrt(s))")
    for c, k, i in rows[:25]:
        m = (Xb[k + 1][2 * i] + Xb[k + 1][2 * i + 1]) / 2
        print("%8.3f %2d %5d  piw=%.3e piv=%.3e s=%.3e x=%+.3f y=%+.3f Xbar=%.3e m/sqrt(s)=%.3f" % (
            c, k, i, PW[k][i], PV[k][i], S[k][i], X[k][i], Y[k][i], Xb[k][i], m / np.sqrt(S[k][i])))
