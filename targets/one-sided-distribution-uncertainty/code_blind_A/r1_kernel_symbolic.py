"""Exact (symbolic) check of the half-disc harmonic measure used in Lemma A of blind_reconstruction_A.md.

D_R = {|z| < R, Im z > 0}, z0 = i y0.  Lambda(z) = ((R+z)/(R-z))^2 maps D_R onto the upper half-plane, the diameter
onto (0, oo) and the arc R e^{i psi} onto (-oo, 0) (Lambda(R e^{i psi}) = -cot^2(psi/2)).  The harmonic measure of D_R
at z0 is the pull-back of the half-plane Poisson kernel; we check that it equals the closed forms

  P_R(t)   = (y0/pi) [1/(t^2+y0^2) - R^2/(R^4+t^2 y0^2)]                     (density in t on the diameter)
  Q_R(psi) = ((R^2-y0^2)/(2 pi)) [1/|R e^{i psi} - i y0|^2 - 1/|R e^{i psi} + i y0|^2]   (density in psi on the arc)
"""
import sympy as sp

t, R, y0, psi = sp.symbols('t R y0 psi', positive=True)
w = sp.Symbol('w')
Lam = ((R + w) / (R - w)) ** 2
dLam = sp.diff(Lam, w)

w0 = sp.expand_complex(Lam.subs(w, sp.I * y0))
u0, v0 = sp.simplify(sp.re(w0)), sp.simplify(sp.im(w0))


def poisson_hp(x):
    return v0 / sp.pi / ((x - u0) ** 2 + v0 ** 2)


P = y0 / sp.pi * (1 / (t ** 2 + y0 ** 2) - R ** 2 / (R ** 4 + t ** 2 * y0 ** 2))
pull_diam = poisson_hp(Lam.subs(w, t)) * dLam.subs(w, t)
print("diameter: pull-back - P_R simplifies to", sp.simplify(sp.together(pull_diam - P)))

lam_arc = -sp.cot(psi / 2) ** 2
dlam_arc = sp.cot(psi / 2) / sp.sin(psi / 2) ** 2  # = d/dpsi lam_arc > 0 on (0, pi)
assert sp.simplify(sp.diff(lam_arc, psi) - dlam_arc) == 0
Q = (R ** 2 - y0 ** 2) / (2 * sp.pi) * (1 / (R ** 2 + y0 ** 2 - 2 * R * y0 * sp.sin(psi))
                                         - 1 / (R ** 2 + y0 ** 2 + 2 * R * y0 * sp.sin(psi)))
pull_arc = poisson_hp(lam_arc) * dlam_arc
print("arc: pull-back - Q_R simplifies to", sp.simplify(sp.trigsimp(sp.together(pull_arc - Q).rewrite(sp.exp))))
