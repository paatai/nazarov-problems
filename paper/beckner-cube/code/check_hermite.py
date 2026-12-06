"""Checks of Section 3 (Hermite functions) and the constants table.

(a) H_nu(x) = e^{x^2/4} D_nu(x) agrees with the defining integral E Re(x+iY)^nu
    and with the Tricomi formula 2^{nu/2} U(-nu/2,1/2,x^2/2).
(b) H_nu' = nu H_{nu-1}, H_{nu+1} = x H_nu - nu H_{nu-1}, Hermite equation.
(c) Asymptotics H_nu = x^nu (1 - nu(nu-1)/(2x^2) + nu(nu-1)(nu-2)(nu-3)/(8x^4) + O(x^-6)).
(d) Constants R_k, H_k'(R_k), kappa_p; closed forms for k = 2,3,4,5.
(e) Sign facts of Lemmas 3.2-3.4 on grids in (R_k, R_k + 40].
(f) F_2(t) = Re(1+it)^{3/2}  (p = 3/2).
"""
import mpmath as mp
from bc_lib import H, H_kummer, H_pcfd, H_integral, H_tricomi, rightmost_zero, Mp

mp.mp.dps = 40
out = print

out("(a) independent evaluations of H_nu(x): max relative differences")
worst_int = worst_tri = mp.mpf(0)
n_tri = 0
for nu in ['-2.7', '-1.3', '-0.4', '0.3', '0.8', '1.02', '1.7', '2', '2.5', '3.9', '6.25', '12.5']:
    for x in ['0.05', '0.4', '1', '2.2', '4.5', '9']:
        nu_, x_ = mp.mpf(nu), mp.mpf(x)
        h = H(nu_, x_)
        hi = H_integral(nu_, x_)
        scale = max(abs(h), mp.mpf(1))
        worst_int = max(worst_int, abs(h - hi) / scale)
        try:
            ht = H_tricomi(nu_, x_)
            worst_tri = max(worst_tri, abs(h - ht) / scale)
            n_tri += 1
        except ValueError:
            pass
out("   H (Kummer for |x|<=6, else D_nu) vs integral E Re(x+iY)^nu : %s" % mp.nstr(worst_int, 3))
out("     (72 points, nu in [-2.7, 12.5], x in [0.05, 9]; error scaled by max(|H|,1))")
out("   H vs Tricomi formula 2^{nu/2} U(-nu/2,1/2,x^2/2)             : %s" % mp.nstr(worst_tri, 3))
out("     (at the %d of these points where the library evaluates U)" % n_tri)
worst_neg = mp.mpf(0)
for nu in ['-0.2', '-0.9', '-1.6', '-2.7']:
    for x in ['0.05', '0.4', '1', '3']:
        nu_, x_ = mp.mpf(nu), mp.mpf(x)
        # substitution r = u^{1/(-nu)} removes the endpoint singularity
        a = 1 / (-nu_)
        g = mp.quad(lambda u: mp.exp(-u ** a * x_ - u ** (2 * a) / 2), [0, 1, 4, mp.inf]) \
            * a / mp.gamma(-nu_)
        worst_neg = max(worst_neg, abs(g - H(nu_, x_)) / H(nu_, x_))
out("   nu<0: H vs Gamma(-nu)^{-1} int_0^oo r^{-nu-1} e^{-rx-r^2/2} dr (Lemma 3.1(c)): %s" % mp.nstr(worst_neg, 3))
worst_kp = mp.mpf(0)
for nu in ['0.3', '1.02', '1.7', '2.5', '3.9', '6.25', '12.5', '20']:
    for x in ['-2', '-0.5', '0.5', '3', '4.5', '6']:
        a, b = H_kummer(mp.mpf(nu), mp.mpf(x)), H_pcfd(mp.mpf(nu), mp.mpf(x))
        worst_kp = max(worst_kp, abs(a - b) / max(abs(a), 1))
out("   Kummer formula vs e^{x^2/4} D_nu(x) (nu in [0.3,20], x in [-2,6]): %s" % mp.nstr(worst_kp, 3))

out("\n(b) derivative, recurrence and ODE residuals")
r1 = r2 = r3 = mp.mpf(0)
for nu in ['-1.3', '0.6', '1.5', '2.4', '3.3', '7.1']:
    for x in ['0.3', '1.1', '2.9', '6']:
        nu_, x_ = mp.mpf(nu), mp.mpf(x)
        d1 = mp.diff(lambda u: H(nu_, u), x_)
        d2 = mp.diff(lambda u: H(nu_, u), x_, 2)
        s = max(abs(H(nu_, x_)), 1)
        r1 = max(r1, abs(d1 - nu_ * H(nu_ - 1, x_)) / s)
        r2 = max(r2, abs(H(nu_ + 1, x_) - x_ * H(nu_, x_) + nu_ * H(nu_ - 1, x_)) / s)
        r3 = max(r3, abs(d2 - x_ * d1 + nu_ * H(nu_, x_)) / s)
out("   |H' - nu H_{nu-1}|            : %s" % mp.nstr(r1, 3))
out("   |H_{nu+1} - xH + nu H_{nu-1}| : %s" % mp.nstr(r2, 3))
out("   |H'' - xH' + nu H|            : %s" % mp.nstr(r3, 3))

out("\n(c) x^6 * (H_nu/x^nu - 1 + nu(nu-1)/(2x^2) - nu(nu-1)(nu-2)(nu-3)/(8x^4))")
out("    (should approach -nu(nu-1)...(nu-5)/48)")
for nu in ['-0.6', '0.7', '2.5', '4.2']:
    nu_ = mp.mpf(nu)
    row = []
    for x in [10, 20, 40, 80]:
        x_ = mp.mpf(x)
        e = H(nu_, x_) / x_ ** nu_ - 1 + nu_ * (nu_ - 1) / (2 * x_ ** 2) \
            - nu_ * (nu_ - 1) * (nu_ - 2) * (nu_ - 3) / (8 * x_ ** 4)
        row.append(mp.nstr(e * x_ ** 6, 8))
    lim = -nu_ * (nu_ - 1) * (nu_ - 2) * (nu_ - 3) * (nu_ - 4) * (nu_ - 5) / 48
    out("   nu=%5s: %s   limit %s" % (nu, '  '.join(row), mp.nstr(lim, 8)))

out("\n(d) constants: k = 1/(p-1), R_k, H_k'(R_k), kappa_p = H_k'(R_k)^{1-p}, 1/kappa_p")
out("   %6s %9s %16s %16s %16s %16s" % ('p', 'k', 'R_k', "H_k'(R_k)", 'kappa_p', '1/kappa_p'))
for p in ['1.02', '1.05', '1.1', '1.2', '1.25', '4/3', '1.4', '1.5', '1.6', '1.75', '1.9', '1.98']:
    p_ = mp.mpf(4) / 3 if p == '4/3' else mp.mpf(p)
    m = Mp(p_)
    out("   %6s %9s %16s %16s %16s %16s" % (p, mp.nstr(m.k, 6), mp.nstr(m.R, 12), mp.nstr(m.Hk1R, 12),
                                       mp.nstr(m.kappa, 12), mp.nstr(1 / m.kappa, 12)))
out("   closed forms (integer k, H_k = He_k):")
checks = [
    (mp.mpf(3) / 2, mp.mpf(1), mp.mpf(2) ** (-mp.mpf(1) / 2), 'k=2: R=1, kappa=2^{-1/2}'),
    (mp.mpf(4) / 3, mp.sqrt(3), mp.mpf(6) ** (-mp.mpf(1) / 3), 'k=3: R=sqrt(3), kappa=6^{-1/3}'),
    (mp.mpf(5) / 4, mp.sqrt(3 + mp.sqrt(6)), None, 'k=4: R=sqrt(3+sqrt(6))'),
    (mp.mpf(6) / 5, mp.sqrt(5 + mp.sqrt(10)), None, 'k=5: R=sqrt(5+sqrt(10))'),
]
for p_, R, kap, txt in checks:
    m = Mp(p_)
    line = "   %-32s |R_k - closed form| = %s" % (txt, mp.nstr(abs(m.R - R), 3))
    if kap is not None:
        line += ", |kappa - closed form| = %s" % mp.nstr(abs(m.kappa - kap), 3)
    out(line)

out("\n(e) sign facts on the grid z = R_k + j/50, j = 1..2000 (and at z = R_k)")
out("   min over grid of: H_k, H_{k-1}, H_{k-2}, H_{k-3}, T_k, T_{k-1}, increments of psi, -increments of t")
for p in ['1.03', '1.1', '1.25', '1.4', '1.5', '1.6', '1.75', '1.9', '1.98']:
    m = Mp(mp.mpf(p))
    k, R = m.k, m.R
    mins = [mp.inf] * 8
    prev_psi = prev_t = None
    allpos = True
    for j in range(1, 2001):
        z = R + mp.mpf(j) / 50
        h = [H(k - i, z) for i in range(-1, 4)]    # H_{k+1}, H_k, ..., H_{k-3}
        hkp1, hk, hk1, hk2, hk3 = h
        Tk = hk * hk - hk1 * hkp1
        Tk1 = hk1 * hk1 - hk2 * hk
        psi = mp.power(hk, 1 - 1 / k) / hk1
        t = k * hk1 / hk
        # normalise by z-powers so that the minima are comparable
        vals = [hk / z ** k, hk1 / z ** (k - 1), hk2 / z ** (k - 2), hk3 / z ** (k - 3),
                Tk / z ** (2 * k - 2), Tk1 / z ** (2 * k - 4)]
        for i in range(6):
            mins[i] = min(mins[i], vals[i])
        if prev_psi is not None:
            mins[6] = min(mins[6], psi - prev_psi)
            mins[7] = min(mins[7], prev_t - t)
        prev_psi, prev_t = psi, t
    at_R = [H(k - 1, R), H(k - 2, R), H(k - 3, R)]
    Tk_R = H(k, R) ** 2 - H(k - 1, R) * H(k + 1, R)
    Tk1_R = H(k - 1, R) ** 2 - H(k - 2, R) * H(k, R)
    one_minus_psi = 1 - mp.power(H(k, R + 40), 1 - 1 / k) / H(k - 1, R + 40)
    out("   p=%5s: %s" % (p, ' '.join(mp.nstr(v, 3) for v in mins)))
    out("            at R_k: H_{k-1}=%s H_{k-2}=%s H_{k-3}=%s T_k=%s T_{k-1}=%s H_{k+1}=%s; 1-psi(R_k+40)=%s"
        % tuple(mp.nstr(v, 4) for v in at_R + [Tk_R, Tk1_R, H(k + 1, R), one_minus_psi]))

out("\n(f) p = 3/2: F_2(t) - Re(1+it)^{3/2}")
m = Mp(mp.mpf(3) / 2)
worst = mp.mpf(0)
for t in ['1e-4', '0.01', '0.3', '1', '2.5', '10', '1e3', '1e6']:
    t_ = mp.mpf(t)
    ex = mp.re(mp.power(1 + 1j * t_, mp.mpf(3) / 2))
    worst = max(worst, abs(m.F(t_) - ex) / max(1, abs(ex)))
out("   max relative difference over t in [1e-4, 1e6]: %s" % mp.nstr(worst, 3))
