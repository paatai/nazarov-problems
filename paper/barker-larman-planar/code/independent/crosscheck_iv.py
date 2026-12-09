"""Independent point check of D(theta) = l_K(theta) - l_{R_{pi/2}K}(theta) with mpmath iv intervals.

Different library and different formulas from blcert.py: no inverse function Phi, no series, no symmetry of rho used.
For each body (K: c_k; R_{pi/2}K: (-1)^{k/2} c_k) and the line L_theta = {<x,u(theta)> = 1}, the two chord ends are the roots
of f(phi) = rho(phi) cos(phi - theta) - 1 in (theta - pi/2, theta) and (theta, theta + pi/2), each enclosed by an interval
Newton step N(Y) = m - f(m)/f'(Y) subset of Y (unique root in Y). The chord length is |P - Q| (Euclidean), P, Q the boundary points.
Usage: python3 crosscheck_iv.py COEFF_FILE OUT theta1 theta2 ...   (theta as decimal strings)
"""
import sys
from mpmath import mp, iv
from blcert import load_coeffs

PREC = 440


def lo(x):
    return mp.make_mpf(x._mpi_[0])


def hi(x):
    return mp.make_mpf(x._mpi_[1])


def make_body(cstr, rotated):
    ks = sorted(cstr)
    cm = [mp.mpf(cstr[k]) * ((-1) ** (k // 2) if rotated else 1) for k in ks]
    ci = [iv.mpf(cstr[k]) * ((-1) ** (k // 2) if rotated else 1) for k in ks]
    return ks, cm, ci


def f_mp(body, phi, th):
    ks, cm, _ = body
    r = mp.fsum(c * mp.cos(k * phi) for k, c in zip(ks, cm))
    dr = -mp.fsum(c * k * mp.sin(k * phi) for k, c in zip(ks, cm))
    return r * mp.cos(phi - th) - 1, dr * mp.cos(phi - th) - r * mp.sin(phi - th)


def rho_iv(body, phi):
    ks, _, ci = body
    r = iv.mpf(0)
    dr = iv.mpf(0)
    for k, c in zip(ks, ci):
        r += c * iv.cos(k * phi)
        dr -= c * k * iv.sin(k * phi)
    return r, dr


def root(body, th_mp, th_iv, side):
    # approximate root by Newton in mp
    r0 = mp.fsum(c * mp.cos(k * th_mp) for k, c in zip(body[0], body[1]))
    x = th_mp + side * mp.acos(1 / r0)
    for _ in range(200):
        fx, dfx = f_mp(body, x, th_mp)
        dx = fx / dfx
        x -= dx
        if abs(dx) < mp.mpf(2) ** (-PREC + 20):
            break
    # interval Newton validation
    delta = mp.mpf(2) ** (-PREC + 60)
    Y = iv.mpf([x - delta, x + delta])
    m = iv.mpf(x)
    rm, _ = rho_iv(body, m)
    fm = rm * iv.cos(m - th_iv) - 1
    rY, drY = rho_iv(body, Y)
    dfY = drY * iv.cos(Y - th_iv) - rY * iv.sin(Y - th_iv)
    assert not (0 in dfY)
    NY = m - fm / dfY
    assert NY in Y, "interval Newton failed"
    # side check: root strictly on the requested side of theta, within pi/2
    if side < 0:
        assert hi(NY) < lo(th_iv) and lo(NY) > hi(th_iv - iv.pi / 2)
    else:
        assert lo(NY) > hi(th_iv) and hi(NY) < lo(th_iv + iv.pi / 2)
    return NY


def chord(body, th_str):
    th_mp = mp.mpf(th_str)
    th_iv = iv.mpf(th_str)
    p1 = root(body, th_mp, th_iv, -1)
    p2 = root(body, th_mp, th_iv, +1)
    r1, _ = rho_iv(body, p1)
    r2, _ = rho_iv(body, p2)
    dx = r1 * iv.cos(p1) - r2 * iv.cos(p2)
    dy = r1 * iv.sin(p1) - r2 * iv.sin(p2)
    return iv.sqrt(dx * dx + dy * dy)


def main():
    path, out = sys.argv[1:3]
    ths = sys.argv[3:]
    mp.prec = PREC + 40
    iv.prec = PREC
    cstr = load_coeffs(path)
    K = make_body(cstr, False)
    RK = make_body(cstr, True)
    with open(out, "w") as f:
        f.write("# crosscheck_iv.py file=%s iv.prec=%d\n# theta   l_K(theta)   D(theta) = l_K - l_RK  (interval endpoints)\n" % (path, PREC))
        for th in ths:
            lK = chord(K, th)
            lR = chord(RK, th)
            D = lK - lR
            f.write("%s  l_K in [%s, %s]   D in [%s, %s]\n" % (th, mp.nstr(lo(lK), 25), mp.nstr(hi(lK), 25),
                                                               mp.nstr(lo(D), 12), mp.nstr(hi(D), 12)))
            f.flush()


if __name__ == "__main__":
    main()
