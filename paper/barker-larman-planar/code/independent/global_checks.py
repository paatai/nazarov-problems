"""Rigorous global checks for rho(phi) = sum_k c_k cos(k phi) (k even), in two independent libraries:
python-flint (arb balls) and mpmath iv (intervals).

(G1) min rho >= r_in, (G2) max rho <= r_out, (G3) kappa~ = rho^2 + 2 rho'^2 - rho rho'' > 0, all on [0, pi/2]
     (enough: rho(-phi) = rho(phi) = rho(pi - phi) for even-frequency cosine polynomials, and kappa~ inherits both symmetries);
(G4) |a'| <= S1 / (rho_min sqrt(rho_min^2 - 1)) < 1 with S1 = sum k|c_k| >= sup|rho'|, a = arccos(1/rho)
     (so id + a and id - a are increasing bijections of R: unique chord ends);
(G5) rho(0) - rho(pi/2) >= gap, which equals |rho_K(pi/2) - rho_{R_{pi/2}K}(pi/2)|, rho_{RK}(phi) = rho(phi - pi/2).
Taylor form on Y = [y_c - w, y_c + w]:  rho >= rho(y_c) - |rho'(y_c)| w - S2 w^2/2  (S2 = sum k^2|c_k| >= sup|rho''|), and
kappa~ >= kappa~(y_c) - K1 w with K1 = 2 r_out S1 + 3 S1 S2 + r_out S3 >= sup|kappa~'|  (kappa~' = 2 rho rho' + 3 rho' rho'' - rho rho''').
Usage: python3 global_checks.py COEFF_FILE r_in r_out gap OUT
"""
import sys, time
from flint import arb, ctx
from blcert import load_coeffs


def arb_part(cstr, r_in, r_out, gap, wexp, f):
    ctx.prec = 300
    ks = sorted(cstr)
    c = [arb(cstr[k]) for k in ks]
    S = [sum((abs(ci) * arb(k) ** p for k, ci in zip(ks, c)), arb(0)) for p in range(4)]

    def derivs(phi):
        r0 = r1 = r2 = arb(0)
        for k, ci in zip(ks, c):
            co, si = (k * phi).cos(), (k * phi).sin()
            r0 += ci * co
            r1 -= ci * k * si
            r2 -= ci * k * k * co
        return r0, r1, r2

    w = arb(2) ** (-wexp)
    n = int((arb.pi() / 2 / (2 * w)).upper().floor().unique_fmpz()) + 1
    assert bool(2 * n * w > arb.pi() / 2)
    rmin, rmax, kmin = arb(10), arb(0), arb(10)
    K1 = 2 * arb(r_out) * S[1] + 3 * S[1] * S[2] + arb(r_out) * S[3]
    for i in range(n):
        yc = (2 * i + 1) * w
        r0, r1, r2 = derivs(yc)
        lo = r0 - abs(r1) * w - S[2] * w * w / 2
        hi = r0 + abs(r1) * w + S[2] * w * w / 2
        kap = r0 * r0 + 2 * r1 * r1 - r0 * r2 - K1 * w
        rmin = min(rmin, arb(lo.lower()))
        rmax = max(rmax, arb(hi.upper()))
        kmin = min(kmin, arb(kap.lower()))
    rho0 = derivs(arb(0))[0]
    rhop = derivs(arb.pi() / 2)[0]
    g = rho0 - rhop
    aprime = S[1] / (rmin * (rmin * rmin - 1).sqrt())
    f.write("[arb, 300 bits] subintervals of [0,pi/2]: %d of half-width 2^-%d\n" % (n, wexp))
    f.write("  S1=sum k|c_k| = %s, S2 = %s, S3 = %s, K1 = %s\n" % (S[1].str(8), S[2].str(8), S[3].str(8), K1.str(6)))
    f.write("  (G1) min rho >= %s   -> >= %s : %s\n" % (rmin.str(12), r_in, bool(rmin >= arb(r_in))))
    f.write("  (G2) max rho <= %s   -> <= %s : %s\n" % (rmax.str(12), r_out, bool(rmax <= arb(r_out))))
    f.write("  (G3) min kappa~ >= %s  -> > 0 : %s\n" % (kmin.str(8), bool(kmin > 0)))
    f.write("  (G4) sup|a'| <= %s  -> < 1 : %s\n" % (aprime.str(8), bool(aprime < 1)))
    f.write("  (G5) rho(0) - rho(pi/2) = %s  -> >= %s : %s\n" % (g.str(20, radius=True), gap, bool(g >= arb(gap))))
    f.write("  rho(0) = %s, rho(pi/2) = %s\n" % (rho0.str(16), rhop.str(16)))


def iv_part(cstr, r_in, r_out, gap, nsub, f):
    from mpmath import iv, mp
    iv.prec = 200
    ks = sorted(cstr)
    c = [iv.mpf(cstr[k]) for k in ks]  # decimal string -> enclosing interval
    S1 = sum((abs(ci) * k for k, ci in zip(ks, c)), iv.mpf(0))
    S2 = sum((abs(ci) * k * k for k, ci in zip(ks, c)), iv.mpf(0))
    S3 = sum((abs(ci) * k ** 3 for k, ci in zip(ks, c)), iv.mpf(0))
    pi = iv.pi
    half = pi / 2
    rmin, rmax, kmin = None, None, None
    K1 = 2 * iv.mpf(r_out) * S1 + 3 * S1 * S2 + iv.mpf(r_out) * S3
    for i in range(nsub):
        # midpoints y_c = (2i+1) * (pi/2) / (2 nsub), half-width w = (pi/2)/(2 nsub) (intervals: rigorous cover)
        w = half / (2 * nsub)
        yc = (2 * i + 1) * w
        r0 = r1 = r2 = iv.mpf(0)
        for k, ci in zip(ks, c):
            co, si = iv.cos(k * yc), iv.sin(k * yc)
            r0 += ci * co
            r1 -= ci * k * si
            r2 -= ci * k * k * co
        lo = r0 - abs(r1) * w - S2 * w * w / 2
        hi = r0 + abs(r1) * w + S2 * w * w / 2
        kap = r0 * r0 + 2 * r1 * r1 - r0 * r2 - K1 * w
        rmin = lo.a if rmin is None else min(rmin, lo.a)
        rmax = hi.b if rmax is None else max(rmax, hi.b)
        kmin = kap.a if kmin is None else min(kmin, kap.a)
    rho0 = sum(c, iv.mpf(0))
    rhop = sum((ci * iv.cos(k * half) for k, ci in zip(ks, c)), iv.mpf(0))
    g = rho0 - rhop
    rmin_iv = iv.mpf(rmin)
    aprime = S1 / (rmin_iv * iv.sqrt(rmin_iv * rmin_iv - 1))
    f.write("[mpmath iv, 200 bits] subintervals of [0,pi/2]: %d (half-width pi/(4*%d))\n" % (nsub, nsub))
    f.write("  (G1) min rho >= %s -> %s\n" % (mp.nstr(rmin, 12), rmin >= mp.mpf(r_in)))
    f.write("  (G2) max rho <= %s -> %s\n" % (mp.nstr(rmax, 12), rmax <= mp.mpf(r_out)))
    f.write("  (G3) min kappa~ >= %s -> %s\n" % (mp.nstr(kmin, 8), kmin > 0))
    f.write("  (G4) sup|a'| <= %s -> %s\n" % (mp.nstr(aprime.b, 8), aprime.b < 1))
    f.write("  (G5) rho(0)-rho(pi/2) in [%s, %s] -> %s\n" % (mp.nstr(g.a, 20), mp.nstr(g.b, 20), g.a >= mp.mpf(gap)))


def main():
    path, r_in, r_out, gap, out = sys.argv[1:6]
    cstr = load_coeffs(path)
    assert all(k % 2 == 0 for k in cstr)
    with open(out, "w") as f:
        f.write("# global_checks.py file=%s  (%d cosine coefficients, k = %d..%d, all even)\n" % (path, len(cstr), min(cstr), max(cstr)))
        t0 = time.time()
        arb_part(cstr, r_in, r_out, gap, 10, f)
        t1 = time.time()
        iv_part(cstr, r_in, r_out, gap, 1000, f)
        f.write("# times: arb %.1fs, iv %.1fs\n" % (t1 - t0, time.time() - t1))


if __name__ == "__main__":
    main()
