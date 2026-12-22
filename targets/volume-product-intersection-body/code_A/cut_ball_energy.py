# Curated by Paata Ivanisvili
"""Balls cut by planes: the inequalities S_e (e(IK) <= e(K)), V_nabla (N_A <= N_h) and S (volume product)."""
import numpy as np
from symbody import Sym, group
from cut_ball import orbit, cut


def section_fields(S, f):
    """a = log(R f) and its derivatives from the harmonic expansion of f = rho^2"""
    lam = S.mult(-1.)
    c = S.B @ (S.w*f)*lam
    m = S.w @ f
    A = m + c @ S.B
    A1, A2 = c @ S.G1, c @ S.G2
    a11, a12, a22 = c @ S.H11, c @ S.H12, c @ S.H22
    g1, g2 = A1/A, A2/A
    return np.log(A), g1, g2, a11/A - g1*g1, a12/A - g1*g2, a22/A - g2*g2


def energy_from_log_radial(S, F):
    a, g1, g2, h11, h12, h22 = F
    q = g1*g1 + g2*g2
    J = ((1 + g1*g1 - h11)*(1 + g2*g2 - h22) - (g1*g2 - h12)**2)/(1 + q)**1.5
    e = S.w @ ((a - .5*np.log1p(q))*J) - S.w @ a
    volpol = S.w @ (np.exp(-3*(a - .5*np.log1p(q)))*J)      # |L°|/|B|
    return e, S.w @ q, J.min(), S.w @ J, volpol, S.w @ np.exp(3*a)


if __name__ == '__main__':
    for name, L, n, angs in (('I', 60, (0, 1, (1 + 5**.5)/2), (12, 16, 20, 24, 28, 31.7)), ('I', 60, (1, 1, 1), (12, 16, 20.9)),
                             ('O', 40, (0, 0, 1), (30, 40, 45)), ('O', 40, (1, 1, 1), (20, 30, 35.2)), ('O', 40, (1, 1, 0), (20, 25, 30))):
        S = Sym(name, L, N=44)
        N = orbit(group(name)[0], n)
        for d in angs:
            rho, h = cut(N, np.radians(d))
            u, w = S.u, S.w
            r, hh = rho(u), h(u)
            e = w @ (np.log(hh) - np.log(r))
            t = np.arccos(np.clip(np.max(u @ N.T, 1), -1, 1))
            th = np.radians(d)
            Np = w @ np.where(t < th, np.tan(t)**2, 0)
            Nh = w @ np.where(t < th, np.tan(th - t)**2, 0)
            F = section_fields(S, r**2)
            eI, NA, Jmin, JJ, volIo, volI = energy_from_log_radial(S, F)
            volK, volKo = w @ r**3, w @ hh**-3.
            print('%s %2d planes %4.1f deg: e(IK)/e(K) = %.3f, N_A/N_h = %.3f, N_h/N_rho = %.3f, N_A/N_rho = %.3f, deficit ratio of volume products %.3f  [min J %.2f, int J %.4f]'
                  % (name, len(N), d, eI/e, NA/Nh, Nh/Np, NA/Np, np.log(volI*volIo)/np.log(volK*volKo), Jmin, JJ))
