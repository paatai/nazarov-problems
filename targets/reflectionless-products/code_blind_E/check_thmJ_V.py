"""Evidence only (blind reconstruction E, R1).

nu = delta_{-1} + c_b t_+^{b/2} (1/(1+t) + C) dt, C = (2-b)/(2b)  (Theorem J of the paper).
Computes D(t) = W(t) - W(1) = int [k(t-tau) - k(1-tau)] dnu(tau)  (absolutely convergent),
so D = W - c = V' (c = value of the field on the support).
Expected: D ~ 0 on [0, inf); D > 0 on (-1, 0) (V increasing up to the support);
D < 0 just left of the atom -1 (so V has a strict local minimum at the atom).
"""
import mpmath as mp

mp.mp.dps = 30


def k(x, b):
    if x == 0:
        return mp.mpf(0)
    return mp.sign(x) * abs(x) ** (-b)


def D(t, b):
    t = mp.mpf(t)
    cb = mp.sin(mp.pi * b / 2) / mp.pi
    C = (2 - b) / (2 * b)
    rho = lambda s: cb * s ** (b / 2) * (1 / (1 + s) + C)
    f = lambda s: (k(t - s, b) - k(1 - s, b)) * rho(s)
    pts = sorted(set([mp.mpf(0), mp.mpf(1)] + ([t] if t > 0 else []) + [mp.mpf(4), mp.mpf(50)]))
    pts = pts + [mp.inf]
    dens = mp.quad(f, pts)
    atom = k(t + 1, b) - k(mp.mpf(2), b)
    return dens + atom


if __name__ == "__main__":
    for b in (mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("0.8")):
        print("beta =", b)
        for t in ("-1.5", "-1.1", "-1.01", "-0.99", "-0.9", "-0.5", "-0.1", "-0.01", "0.3", "2", "5"):
            print("  t = %6s   W(t)-W(1) = %s" % (t, mp.nstr(D(t, b), 12)))
