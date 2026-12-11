"""Hostile audit L: grid test of L.2 with mpmath (30 digits).
margin(t,W,kappa) = Phi_1(t+kappa W) - (1/W) int_t^{t+W} Phi_1, using the antiderivative
A(y) = (zeta(b-1,y) + zeta(b-1,1-y))/(1-b) of Phi_1(y) = zeta(b,y) - zeta(b,1-y) on (0,1)."""
import mpmath as mp

mp.mp.dps = 30


def Phi1(y, b):
    return mp.zeta(b, y) - mp.zeta(b, 1 - y)


def A(y, b):
    # antiderivative on (0,1]; at y=1 use the limit (zeta(b-1,1)+zeta(b-1,0)) with zeta(s,0) := zeta(s,1) (0^{-s} = 0 for s<0)
    if y == 1:
        return (mp.zeta(b - 1, 1) + mp.zeta(b - 1, 1)) / (1 - b)
    if y == 0:
        return (mp.zeta(b - 1, 1) + mp.zeta(b - 1, 1)) / (1 - b)
    return (mp.zeta(b - 1, y) + mp.zeta(b - 1, 1 - y)) / (1 - b)


def margin(t, W, kap, b):
    mean = (A(t + W, b) - A(t, b)) / W
    return Phi1(t + kap * W, b) - mean, abs(mean) + abs(Phi1(t + kap * W, b))


if __name__ == "__main__":
    # sanity: int_0^1 Phi_1 = 0
    for b in [mp.mpf("0.3"), mp.mpf("0.9")]:
        print("int_0^1 Phi_1 =", mp.nstr(A(1, b) - A(0, b), 5), " quad:", mp.nstr(mp.quad(lambda y: Phi1(y, b), [0, 0.5, 1]), 5))
    worst = {}
    for bs in ["0.02", "0.1", "0.3", "0.5", "0.7", "0.9", "0.97", "0.995"]:
        b = mp.mpf(bs)
        kb = (1 - b) ** (1 / b)
        wmin = mp.inf
        arg = None
        for W in [mp.mpf(10) ** (-k) for k in range(1, 9)] + [mp.mpf(x) / 20 for x in range(1, 21)]:
            for frac in [0, mp.mpf("1e-6"), mp.mpf("0.01"), mp.mpf("0.1"), mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8"), mp.mpf("0.99"), 1]:
                t = frac * (1 - W)
                m, sc = margin(t, W, kb, b)
                rel = m / sc
                if rel < wmin:
                    wmin, arg = rel, (mp.nstr(t, 4), mp.nstr(W, 4))
        # sharpness: kappa slightly above kappa_beta should fail for small W at t=0
        m_hi, sc = margin(mp.mpf(0), mp.mpf("1e-8"), kb * mp.mpf("1.02"), b)
        print(f"beta={bs}: kappa_beta={mp.nstr(kb,6)}  min relative margin over grid = {mp.nstr(wmin,4)} at (t,W)={arg};"
              f"  with 1.02*kappa_beta at t=0,W=1e-8: rel margin {mp.nstr(m_hi/sc,4)}", flush=True)
