"""Numerical sanity checks for blind_reconstruction_N146_S.md (evidence only, not proof).

Family of Part A: eps = m^2, K = [eps, 1], R = (1+m)/(1-m),
u_m = g(., inf) - m g(., 0) on C \\ K,  u_m = 0 on K.
On (0, eps): x = ((1-eps)/4)(R + 1/R - rho - 1/rho), u = log rho + m log(R-rho) - m log(R rho - 1)
             = m log x + Theta(rho).
"""
import sys
import mpmath as mp

mp.mp.dps = 40


def params(m):
    m = mp.mpf(m)
    eps = m**2
    R = (1 + m) / (1 - m)
    return m, eps, R


def rho_of_x(x, m):
    m, eps, R = params(m)
    S = R + 1 / R - 4 * x / (1 - eps)
    return (S + mp.sqrt(S**2 - 4)) / 2


def u_closed(x, m):
    m, eps, R = params(m)
    x = mp.mpf(x)
    if x >= eps:
        return mp.mpf(0)
    rho = rho_of_x(x, m)
    return mp.log(rho) + m * mp.log(R - rho) - m * mp.log(R * rho - 1)


def Theta(rho, m):
    m, eps, R = params(m)
    return (1 + m) * mp.log(rho) - 2 * m * mp.log(R * rho - 1) + m * mp.log(4 * R / (1 - m**2))


def u_direct(x, m):
    """u = m log|x| + U^nu(x) + C with nu = (1/pi)(1 - m(R^2-1)/(1+2R cos th+R^2)) dth on K."""
    m, eps, R = params(m)
    x = mp.mpf(x)
    X = lambda th: ((1 - eps) * mp.cos(th) + 1 + eps) / 2
    dens = lambda th: (1 - m * (R**2 - 1) / (1 + 2 * R * mp.cos(th) + R**2)) / mp.pi
    f = lambda th: mp.log(abs(x - X(th))) * dens(th)
    pts = [0, mp.pi]
    if eps < x < 1:
        th0 = mp.acos((2 * x - 1 - eps) / (1 - eps))
        pts = [0, th0, mp.pi]
    Unu = mp.quad(f, pts)
    C = -mp.log((1 - eps) / 4) - m * mp.log(R)
    return m * mp.log(abs(x)) + Unu + C


def nu_check(m):
    m, eps, R = params(m)
    dens = lambda th: (1 - m * (R**2 - 1) / (1 + 2 * R * mp.cos(th) + R**2)) / mp.pi
    mass = mp.quad(dens, [0, mp.pi])
    mn = min(dens(mp.pi * k / 2000) for k in range(2001))
    return mass, mn


def x_t(t, m, iters=200):
    """Solve m log x + Theta(rho(x)) = -t on (0, eps) by fixed point in log x."""
    m_, eps, R = params(m)
    t = mp.mpf(t)
    X = -(t + Theta(R, m)) / m_
    for _ in range(iters):
        Xn = -(t + Theta(rho_of_x(mp.e**X, m), m)) / m_
        if abs(Xn - X) < mp.mpf(10) ** (-30):
            X = Xn
            break
        X = Xn
    # independent check with the direct formula; R - rho ~ x/m needs about |log10 x| extra digits
    with mp.workdps(mp.mp.dps + int(abs(X) / 2.3) + 20):
        x = mp.e**X
        assert abs(u_closed(x, m) + t) < mp.mpf(10) ** (-20), (t, m)
    return X  # log x_t


class _Out(list):
    def append(self, s):
        print(s, flush=True)


def main():
    out = _Out()
    # 1. closed form vs direct potential, mass and positivity of nu
    for m in ["0.5", "0.2", "0.05"]:
        mass, mn = nu_check(m)
        mm = mp.mpf(m)
        out.append(f"m={m}: nu mass={mp.nstr(mass, 15)} (expect {mp.nstr(1 - mm, 15)}), min density={mp.nstr(mn, 6)}")
        eps = mm**2
        errs = []
        for x in [eps * mp.mpf("1e-6"), eps * mp.mpf("0.01"), eps / 2, eps * mp.mpf("0.999"),
                  eps * 2, mp.mpf("0.37"), mp.mpf("0.9")]:
            errs.append(abs(u_closed(x, mm) - u_direct(x, mm)))
        out.append(f"   max |closed - direct| over 7 test points = {mp.nstr(max(errs), 5)}")
        # u <= 0 and monotone on (0, eps) on a grid
        grid = [eps * mp.mpf(k) / 400 for k in range(1, 400)]
        vals = [u_closed(x, mm) for x in grid]
        mono = all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
        out.append(f"   max u on grid of (0,eps) = {mp.nstr(max(vals), 6)}, strictly increasing: {mono}")
    # 2. ratios
    for c in ["0.3", "0.5", "0.8"]:
        for delta in ["0.1", "1", "5"]:
            c_, d_ = mp.mpf(c), mp.mpf(delta)
            Cbound = 16 * mp.e ** (6 * c_) * (d_ + 4) ** (2 * (1 - c_))
            lim = (4 * mp.e**-2 * d_**2) ** (1 - c_)
            rows = []
            for m in ["0.5", "0.1", "0.02", "0.004", "0.0008", "0.00016"]:
                mm = mp.mpf(m)
                lE = x_t(d_, mm)
                lF = x_t(c_ * d_, mm)
                L = -lE
                ratio = mp.e ** (lF - c_ * lE) * L ** (2 * (1 - c_))
                rows.append((m, mp.nstr(L, 6), mp.nstr(ratio, 6)))
                assert ratio <= Cbound
            out.append(f"c={c}, delta={delta}: C(c,delta)={mp.nstr(Cbound, 6)}, predicted limit={mp.nstr(lim, 6)}")
            for r in rows:
                out.append(f"   m={r[0]:>8}  L=log(1/|E|)={r[1]:>10}  |F|/(|E|^c L^(-2(1-c)))={r[2]}")


if __name__ == "__main__":
    sys.exit(main())
