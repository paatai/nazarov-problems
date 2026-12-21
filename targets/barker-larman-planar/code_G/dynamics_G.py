"""Constructor G, numerical (mpmath; evidence only unless stated otherwise in constructor_G.md).

Dynamics of the Poncelet map at the certified M256 body rho_bar (delta = 0.08) and the size of its chord defect on
complex lines.  rho(phi) = sum_k c_k cos(k phi) = sum_k c_k T_k(cos phi), c_k the exact decimal strings of
code_A/hp_gn_coeffs_d0.08_M256.txt.

For real or complex theta the chord ends are the polar angles a(theta) < theta < b(theta) with
rho(phi) cos(phi - theta) = 1;  r = tan(theta - a), r~ = tan(b - theta), ell = r + r~,
sigma(theta) = 2 b(theta) - theta,  chi = sigma - pi/2, psi = sigma(. - pi/2), tau = psi o chi (mod pi, on I0 = [0, pi/2]).

Usage: nice -n 10 python3 -u dynamics_G.py [coeff_file]  > dynamics_G.txt
"""
import sys
import mpmath as mp

fn = sys.argv[1] if len(sys.argv) > 1 else "../code_A/hp_gn_coeffs_d0.08_M256.txt"
RAW = []
for line in open(fn):
    if line.strip() and not line.startswith("#"):
        k, v = line.split()[:2]
        RAW.append((int(k), v))
KMAX = max(k for k, _ in RAW)
CF = None


def setprec(d):
    global CF
    mp.mp.dps = d
    CF = [mp.mpf(0)] * (KMAX + 1)
    for k, v in RAW:
        CF[k] = mp.mpf(v)


def rho2(p):
    """rho(p), rho'(p) via Chebyshev recurrences (T_k and U_{k-1} of cos p)."""
    u, sn = mp.cos(p), mp.sin(p)
    t0, t1 = mp.mpf(1), u
    u0, u1 = mp.mpf(0), mp.mpf(1)  # U_{-1}, U_0
    r = CF[0] * t0
    d = mp.mpf(0)
    for k in range(1, KMAX + 1):
        if k > 1:
            t0, t1 = t1, 2 * u * t1 - t0
            u0, u1 = u1, 2 * u * u1 - u0
        if CF[k]:
            r += CF[k] * t1
            d += CF[k] * k * u1
    return r, -sn * d


def root(th, side, start=None):
    p = start if start is not None else th + side * mp.acos(1 / CF[0])
    tol = mp.mpf(10) ** (-mp.mp.dps + 8)
    for _ in range(100):
        r, d = rho2(p)
        cs, sn = mp.cos(p - th), mp.sin(p - th)
        st = (r * cs - 1) / (d * cs - r * sn)
        p -= st
        if abs(st) < tol:
            break
    return p


def sigma(th):
    return 2 * root(th, +1) - th


def chi(x):
    return sigma(x) - mp.pi / 2


def psi(x):
    return sigma(x - mp.pi / 2)


def tau(x):
    return psi(chi(x))


def main():
    setprec(120)
    PI = mp.pi
    print(f"# {fn}")
    print("# 120 digits:")
    print("rho(pi/4) - sqrt2 =", mp.nstr(rho2(PI / 4)[0] - mp.sqrt(2), 5))
    s0 = sigma(mp.mpf(0))
    print("sigma(0) - pi/2 =", mp.nstr(s0 - PI / 2, 5), "  sigma(pi/2) - pi =", mp.nstr(sigma(PI / 2) - PI, 5))
    a0 = root(mp.mpf(0), -1)
    b0 = root(mp.mpf(0), +1)
    ah = root(PI / 2, -1)
    bh = root(PI / 2, +1)
    l0 = mp.tan(-a0) + mp.tan(b0)
    lh = mp.tan(PI / 2 - ah) + mp.tan(bh - PI / 2)
    print("F(rho)(0) = (ell(0) - ell(pi/2))/2 =", mp.nstr((l0 - lh) / 2, 5), "  r(0) - 1 =", mp.nstr(mp.tan(-a0) - 1, 5),
          "  r(pi/2) - 1 =", mp.nstr(mp.tan(PI / 2 - ah) - 1, 5))
    setprec(40)
    PI = mp.pi
    lam = mp.diff(chi, 0)
    lam2 = mp.diff(chi, PI / 2)
    print("# 40 digits:")
    print("lambda = chi'(0) =", mp.nstr(lam, 20), "  chi'(pi/2) =", mp.nstr(lam2, 20), "  product - 1 =", mp.nstr(lam * lam2 - 1, 5))
    print("psi'(0) =", mp.nstr(mp.diff(psi, 0), 20), "  psi'(pi/2) =", mp.nstr(mp.diff(psi, PI / 2), 20))
    tc = mp.taylor(tau, 0, 3)
    print("tau at 0: tau'(0) - 1 =", mp.nstr(tc[1] - 1, 5), "  c2 = tau''(0)/2 =", mp.nstr(tc[2], 15), "  c3 =", mp.nstr(tc[3], 10))
    tc2 = mp.taylor(tau, PI / 2, 3)
    print("tau at pi/2: tau'(pi/2) - 1 =", mp.nstr(tc2[1] - 1, 5), "  d2 = tau''(pi/2)/2 =", mp.nstr(tc2[2], 15), "  d3 =", mp.nstr(tc2[3], 10))
    cc = mp.taylor(chi, 0, 2)
    pc = mp.taylor(psi, 0, 2)
    print("chi''(0)/2 =", mp.nstr(cc[2], 15), "  psi''(0)/2 =", mp.nstr(pc[2], 15))
    setprec(25)
    PI = mp.pi
    xs = [PI / 2 * j / 800 for j in range(1, 800)]
    dc = [chi(x) - x for x in xs]
    dp = [psi(x) - x for x in xs]
    dt = [tau(x) - x for x in xs]
    print("# 25 digits, grid of 799 interior points of I0:")
    print("chi(x) - x : max", mp.nstr(max(dc), 5), " min", mp.nstr(min(dc), 5))
    print("psi(x) - x : max", mp.nstr(max(dp), 5), " min", mp.nstr(min(dp), 5))
    print("tau(x) - x : max", mp.nstr(max(dt), 5), " min", mp.nstr(min(dt), 5))
    q0 = [d / (x * (PI / 2 - x)) for d, x in zip(dt, xs)]
    print("(tau(x) - x)/(x(pi/2 - x)) : max", mp.nstr(max(q0), 6), " min", mp.nstr(min(q0), 6))
    # complex lines: D = ell(theta) - ell(theta + pi/2)
    setprec(110)
    PI = mp.pi
    print("# 110 digits: max over 21 points x in [0, pi/4] of |D(x + iy)|, D = ell(theta) - ell(theta + pi/2)")
    for ystr in ["0.05", "0.1", "0.2"]:
        y = mp.mpf(ystr)
        mx = mp.mpf(0)
        for j in range(21):
            x = PI / 4 * j / 20
            vals = []
            for th0 in (x, x + PI / 2):
                sa = sb = None
                for st in range(1, 6):
                    th = th0 + 1j * y * st / 5
                    sa = root(th, -1, sa)
                    sb = root(th, +1, sb)
                vals.append(mp.tan(th - sa) + mp.tan(sb - th))
            mx = max(mx, abs(vals[0] - vals[1]))
        print(f"  y = {ystr:>5}:  max|D| = {mp.nstr(mx, 5)}")


if __name__ == "__main__":
    main()
