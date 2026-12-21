"""Numerical check of Proposition O (the island obstruction) in constructor_A.md.

u = c*J_0(r) + b*J_n(r)*cos(n*theta), c = ell / J_0(j_{1,2}).
Claims checked with mpmath (high precision; heights are ~J_n(7), far below double precision):
  (1) u(p_k) - ell = b*J_n(r0) > 0 at p_k = (r0, 2*pi*k/n), r0 = j_{1,2};
  (2) u < ell on the boundary of every annular sector
      S_k = {r0 - 1/2 < r < r0 + 1/2, |theta - 2*pi*k/n| < pi/n}
      (sampled densely on the two arcs and the two radial sides);
  (3) sup_{D(z,20)} |u| <= c + b, and s_A(u; z) = max_{2<=|x-z|<=3} |u - ell| >= c/2, z = (r0, 0);
  (4) the number of k with S_k inside D(z, 2) is >= n/17 - 2.
Sampling (2) is a sanity check only; the proof of Proposition O in the text is analytic.
Run: nice -n 10 python3 obstruction.py
"""
import mpmath as mp

mp.mp.dps = 60


def u_val(r, th, c, b, n):
    return c * mp.besselj(0, r) + b * mp.besselj(n, r) * mp.cos(n * th)


def check(n, ell=mp.mpf('0.5'), b=None, samples=400):
    # the heights are ~ J_n(7); cancellation in u - ell needs more digits than -log10(height)
    mp.mp.dps = 30
    h_est = mp.besselj(n, mp.besseljzero(1, 2))
    mp.mp.dps = 40 + int(mp.ceil(-mp.log10(h_est)))
    r0 = mp.besseljzero(1, 2)  # j_{1,2}, second positive zero of J_1 (local max of J_0)
    J0r0 = mp.besselj(0, r0)
    c = ell / J0r0
    if b is None:
        b = c / 10
    ok = True
    # (1) heights at the sector centres
    height = b * mp.besselj(n, r0)
    ok &= height > 0
    # (2) boundary of a sector (by rotation symmetry k = 0 suffices: u depends on theta via cos(n theta))
    worst = -mp.inf
    for j in range(samples + 1):
        t = -mp.pi / n + 2 * mp.pi / n * j / samples
        for rr in (r0 - mp.mpf(1) / 2, r0 + mp.mpf(1) / 2):
            worst = max(worst, u_val(rr, t, c, b, n) - ell)
        rr = r0 - mp.mpf(1) / 2 + mp.mpf(j) / samples
        for t2 in (-mp.pi / n, mp.pi / n):
            worst = max(worst, u_val(rr, t2, c, b, n) - ell)
    ok &= worst < 0
    # (3) sup bound is |J_k| <= 1; annulus value at x = z - (5/2, 0), i.e. r = r0 - 5/2, theta = 0
    sA = abs(u_val(r0 - mp.mpf(5) / 2, 0, c, b, n) - ell)
    ok &= sA >= c / 2
    # (4) a point (rho, phi) of S_k satisfies |rho e^{i phi} - r0| <= 1/2 + (r0 + 1/2) |phi|,
    # so S_k is inside D(z, 2) as soon as (2|k| + 1) pi / n <= 0.19  (7.52 * 0.19 + 0.5 < 2)
    cnt = sum(1 for k in range(-n, n + 1) if (2 * abs(k) + 1) * mp.pi / n <= mp.mpf('0.19'))
    ok &= (r0 + mp.mpf(1) / 2) * mp.mpf('0.19') + mp.mpf(1) / 2 < 2
    ok &= cnt >= n / mp.mpf(17) - 2
    return dict(n=n, height=mp.nstr(height, 5), worst_boundary=mp.nstr(worst, 5),
                sA=mp.nstr(sA, 5), c=mp.nstr(c, 5), sectors_in_D2=cnt, ok=bool(ok))


if __name__ == '__main__':
    allok = True
    for n in (12, 20, 40, 80, 160, 320):
        res = check(n)
        allok &= res['ok']
        print(res)
    print('ALL OK' if allok else 'FAILED')
