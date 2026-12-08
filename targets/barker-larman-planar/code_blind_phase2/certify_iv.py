"""Second, library-independent certificate of sup_theta |D(theta)| (mpmath iv intervals only; own interval power-series code).

Formula (no symmetry of rho used inside D):  D(theta) = l_K(theta) - l_{R_{pi/2}K}(theta), and for a body with radial function rho,
l(theta) = R(Phi_+(theta)) + R(Phi_-(theta)), R = sqrt(rho^2 - 1), Phi_s = (id + s a)^{-1}, a = arccos(1/rho), s = +1 (clockwise end)
and s = -1 (counterclockwise end).  R_{pi/2}K has radial function rho(phi - pi/2) = sum (-1)^{k/2} c_k cos(k phi).
Taylor series of R o Phi_s at psi: G(tau) = tau + s (a(phi0 + tau) - a(phi0)), T = G^{-1}, series R(phi0 + T(t)).
The derivative a' = rho'/(rho R) is used, so no arctan/arccos of intervals is needed.
Root bracket: for phi in (psi - pi/2, psi), g_+(phi) < psi iff rho(phi) cos(phi - psi) < 1; for phi in (psi, psi + pi/2),
g_-(phi) < psi iff rho(phi) cos(phi - psi) > 1 (g_s increasing by (G4)).
Cover of [0, pi/4] and Lagrange remainder exactly as in certify.py.
Usage: python3 certify_iv.py COEFF_FILE hexp N prec jlo jhi OUT S
"""
import sys, time
from mpmath import mp, iv
from blcert import load_coeffs


def lo(x):
    return mp.make_mpf(x._mpi_[0])


def hi(x):
    return mp.make_mpf(x._mpi_[1])


class IVBody:
    def __init__(self, cstr, rotated, nmax):
        self.ks = sorted(cstr)
        sgn = lambda k: (-1) ** (k // 2) if rotated else 1
        self.ci = [iv.mpf(cstr[k]) * sgn(k) for k in self.ks]
        self.cm = [mp.mpf(cstr[k]) * sgn(k) for k in self.ks]
        # c_k k^m / m! as intervals
        self.ck_fac = []
        for k, c in zip(self.ks, self.ci):
            row = []
            f = iv.mpf(1)
            for m in range(nmax + 1):
                if m > 0:
                    f = f * k / m
                row.append(c * f)
            self.ck_fac.append(row)

    def rho_taylor(self, phi, n):
        s = [iv.mpf(0) for _ in range(n)]
        for k, row in zip(self.ks, self.ck_fac):
            if k == 0:
                s[0] += row[0]
                continue
            co = iv.cos(k * phi)
            si = iv.sin(k * phi)
            tr = (co, -si, -co, si)
            for m in range(n):
                s[m] += row[m] * tr[m % 4]
        return s

    def f_iv(self, phi, psi):
        return self.rho_taylor(phi, 1)[0] * iv.cos(phi - psi)

    def root_mp(self, psi_m, side, x=None):
        if x is None:
            r0 = mp.fsum(c * mp.cos(k * psi_m) for k, c in zip(self.ks, self.cm))
            x = psi_m - side * mp.acos(1 / r0)
        for _ in range(100):
            r = mp.fsum(c * mp.cos(k * x) for k, c in zip(self.ks, self.cm))
            dr = -mp.fsum(c * k * mp.sin(k * x) for k, c in zip(self.ks, self.cm))
            R = mp.sqrt(r * r - 1)
            gx = x + side * mp.acos(1 / r) - psi_m
            dx = gx / (1 + side * dr / (r * R))
            x -= dx
            if abs(dx) < mp.mpf(2) ** (-iv.prec + 10):
                break
        return x

    def phi_bracket(self, psi, side, x):
        """Interval [x - d, x + d] containing Phi_side(psi') for every psi' in the interval psi."""
        d = 5 * (hi(psi) - lo(psi)) / 8 + mp.mpf(2) ** (-iv.prec + 30)
        a, b = x - d, x + d
        pl, ph = iv.mpf(lo(psi)), iv.mpf(hi(psi))
        half = iv.pi / 2
        fa = self.f_iv(iv.mpf(a), pl)
        fb = self.f_iv(iv.mpf(b), ph)
        if side > 0:
            assert lo(pl - iv.mpf(a)) > 0 and hi(pl - iv.mpf(a)) < lo(half)
            assert lo(ph - iv.mpf(b)) > 0 and hi(ph - iv.mpf(b)) < lo(half)
            ok = hi(fa) < 1 and lo(fb) > 1
        else:
            assert lo(iv.mpf(a) - pl) > 0 and hi(iv.mpf(a) - pl) < lo(half)
            assert lo(iv.mpf(b) - ph) > 0 and hi(iv.mpf(b) - ph) < lo(half)
            ok = lo(fa) > 1 and hi(fb) < 1
        if not ok:
            raise RuntimeError("bracket failed")
        return iv.mpf([a, b])

    def r_series(self, psi, side, n, x):
        phi0 = self.phi_bracket(psi, side, x)
        P = self.rho_taylor(phi0, n + 1)
        Q = s_sub1(s_mul(P, P, n + 1))
        R = s_sqrt(Q, n + 1)
        dP = [P[m + 1] * (m + 1) for m in range(n)]
        da = s_div(dP, s_mul(P, R, n), n)          # a'(phi0 + tau) as a series
        G = [iv.mpf(0)] + [(1 if m == 0 else 0) + side * da[m] / (m + 1) for m in range(n - 1)]
        Pow = reversion_powers(G, n)
        return compose(R[:n], Pow, n)


def s_mul(a, b, n):
    return [sum((a[i] * b[k - i] for i in range(k + 1)), iv.mpf(0)) for k in range(n)]


def s_sub1(a):
    return [a[0] - 1] + a[1:]


def s_sqrt(p, n):
    s = [iv.sqrt(p[0])]
    for k in range(1, n):
        acc = p[k] - sum((s[i] * s[k - i] for i in range(1, k)), iv.mpf(0))
        s.append(acc / (2 * s[0]))
    return s


def s_div(p, q, n):
    u = []
    for k in range(n):
        acc = p[k] - sum((u[i] * q[k - i] for i in range(k)), iv.mpf(0))
        u.append(acc / q[0])
    return u


def reversion_powers(G, n):
    """G = [0, G1, G2, ...]; returns Pow with Pow[m][k] = [t^k] T^m (m = 1..n-1), T = G^{-1}."""
    T = [iv.mpf(0)] * n
    T[1] = 1 / G[1]
    Pow = [None] + [[iv.mpf(0)] * n for _ in range(n - 1)]
    Pow[1][1] = T[1]
    for m in range(2, n):
        Pow[m][m] = Pow[m - 1][m - 1] * T[1]
    for k in range(2, n):
        for m in range(k - 1, 1, -1):
            Pow[m][k] = sum((T[i] * Pow[m - 1][k - i] for i in range(1, k - m + 2)), iv.mpf(0))
        acc = sum((G[m] * Pow[m][k] for m in range(2, k + 1)), iv.mpf(0))
        T[k] = -acc / G[1]
        Pow[1][k] = T[k]
    return Pow


def compose(R, Pow, n):
    out = [R[0]] + [iv.mpf(0)] * (n - 1)
    for k in range(1, n):
        out[k] = sum((R[m] * Pow[m][k] for m in range(1, k + 1)), iv.mpf(0))
    return out


def horner(cs, t):
    acc = iv.mpf(0)
    for c in reversed(cs):
        acc = acc * t + c
    return acc


def main():
    path, hexp, N, prec, jlo, jhi, out, S = sys.argv[1:9]
    hexp, N, prec, jlo, jhi, S = int(hexp), int(N), int(prec), int(jlo), int(jhi), int(S)
    iv.prec = prec
    mp.prec = prec + 20
    cstr = load_coeffs(path)
    bodies = [(IVBody(cstr, False, N + 2), +1), (IVBody(cstr, False, N + 2), -1),
              (IVBody(cstr, True, N + 2), +1), (IVBody(cstr, True, N + 2), -1)]
    outer = [1, 1, -1, -1]
    h = mp.mpf(2) ** (-hexp)
    J = int(mp.floor(mp.pi / 4 / (2 * h))) + 1
    assert lo(2 * J * iv.mpf(h)) > hi(iv.pi / 4)
    jhi = min(jhi, J)
    f = open(out, "w")
    f.write("# certify_iv.py (mpmath iv only) file=%s h=2^-%d N=%d prec=%d S=%d J=%d range=[%d,%d)\n" % (path, hexp, N, prec, S, J, jlo, jhi))
    f.write("# columns: j theta_j |D(theta_j)|_lower  poly_bound  remainder_bound  total_bound\n")
    worst, worst_j, best_low, best_low_j, worst_rem = mp.mpf(0), -1, mp.mpf(0), -1, mp.mpf(0)
    sub = [iv.mpf([-h + 2 * i * h / S, -h + 2 * (i + 1) * h / S]) for i in range(S)]
    t0 = time.time()
    xs = [None] * 4
    for j in range(jlo, jhi):
        thm = (2 * j + 1) * h            # exact dyadic
        th = iv.mpf(thm)
        X = iv.mpf([thm - h, thm + h])
        D = [iv.mpf(0)] * N
        UN = iv.mpf(0)
        for i, (B, side) in enumerate(bodies):
            xs[i] = B.root_mp(thm, side, xs[i] + 2 * h if xs[i] is not None else None)
            co = B.r_series(th, side, N, xs[i])
            for m in range(N):
                D[m] = D[m] + outer[i] * co[m]
            cb = B.r_series(X, side, N + 1, xs[i])
            UN = UN + iv.mpf(hi(abs(cb[N])))
        rem = hi(UN * iv.mpf(h) ** N)
        pb = max(hi(abs(horner(D, tb))) for tb in sub)
        tot = hi(iv.mpf(pb) + iv.mpf(rem))
        low = lo(abs(D[0]))
        if tot > worst:
            worst, worst_j = tot, j
        if low > best_low:
            best_low, best_low_j = low, j
        worst_rem = max(worst_rem, rem)
        if j % 25 == 0 or j == jhi - 1:
            f.write("%d %s %s %s %s %s\n" % (j, mp.nstr(thm, 12), mp.nstr(low, 8), mp.nstr(pb, 8), mp.nstr(rem, 4), mp.nstr(tot, 8)))
            f.flush()
    f.write("# SUMMARY range=[%d,%d): sup bound on union of X_j <= %s (at j=%d); max_j |D(theta_j)| >= %s (at j=%d); "
            "max remainder <= %s; time %.1fs\n" % (jlo, jhi, mp.nstr(worst, 10), worst_j, mp.nstr(best_low, 10), best_low_j,
                                                  mp.nstr(worst_rem, 4), time.time() - t0))
    f.close()


if __name__ == "__main__":
    main()
