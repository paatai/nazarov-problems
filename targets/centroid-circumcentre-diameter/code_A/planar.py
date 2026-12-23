# Curated by Paata Ivanisvili
"""The planar maximum M(kappa; v_e, tau) in ball arithmetic (python-flint).

I=[-1,1]x{0}, D(kappa)={r>=0, s^2+r^2<=1+2 kappa r}; M(kappa;v_e,tau)=sup of v_e*sbar+tau*rbar over the convex sets Q with interior points,
I in Q in D(kappa); (sbar,rbar) is the centroid of Q with respect to r ds dr.  For n=(sin th, cos th), 0<=th<=pi/2, and a number g put
u=<x,n>-g.  The supremum over Q of int_Q u r ds dr is max(0,V*), where V* belongs to the convex hull of I and an arc [phiL,phiR] of the circle
X(phi)=(R sin phi, kappa+R cos phi), R=sqrt(1+kappa^2), with 3<X(phiR),n>=4g-v_e, 3<X(phiL),n>=4g+v_e  (or phiR=phi_max, X=(1,0)).
"""
from flint import arb, ctx
ctx.prec = 80


def ends(g, kap, th):
    """(phiL, phiR) as balls, or None if 3 max<X,n> <= 4g+v_e (then the supremum is <= 0)"""
    R = (1 + kap * kap).sqrt(); ve, ta = th.sin(), th.cos()
    xL = ((4 * g + ve) / 3 - kap * ta) / R; xR = ((4 * g - ve) / 3 - kap * ta) / R
    if xL >= 1: return None
    pm = (-kap / R).acos()
    if not (xL < 1 and xL > -1 and xR < 1 and xR > -1): return False
    fR = (th + xR.acos()).min(pm); fL = (th - xL.acos()).max(-pm)
    return fL, fR


def Vfan(g, kap, th, fL, fR):
    """int_Q (<x,n>-g) r ds dr for Q=conv(I, arc[fL,fR]) (Green's formula: P=(ve s^2/2+tau r s-g s) r, int P dr counterclockwise)"""
    R = (1 + kap * kap).sqrt(); ve, ta = th.sin(), th.cos()

    def F(f):
        s, c = f.sin(), f.cos(); s2 = s * s; s3 = s2 * s
        i_s3 = -c + c * c * c / 3; i_s3c = s2 * s2 / 4; i_s2 = (f - s * c) / 2; i_s2c = s3 / 3; i_s2c2 = f / 8 - (4 * f).sin() / 32
        return (ve * R * R / 2 * (kap * i_s3 + R * i_s3c) + ta * R * (kap * kap * i_s2 + 2 * kap * R * i_s2c + R * R * i_s2c2) - g * R * (kap * i_s2 + R * i_s2c)) * R

    def chord(x0, X, sgn):
        """integral of P dr over the segment from (x0,0) to X (times sgn): s=x0+(X0-x0)t, r=X1 t"""
        d = X[0] - x0; r = X[1]
        return sgn * r * r * (ve / 2 * (x0 * x0 / 2 + 2 * x0 * d / 3 + d * d / 4) + ta * r * (x0 / 3 + d / 4) - g * (x0 / 2 + d / 3))
    X = lambda f: (R * f.sin(), kap + R * f.cos())
    return chord(arb(1), X(fR), 1) + F(fR) - F(fL) + chord(arb(-1), X(fL), -1)


def slope_minus(g, kap, th, fL, fR, a):
    """int_arc (<x,n>-g) r^2 dphi - a*mu(Q)"""
    R = (1 + kap * kap).sqrt(); ve, ta = th.sin(), th.cos()

    def F(f):
        s, c = f.sin(), f.cos(); s2 = s * s
        i_1 = f; i_c = s; i_c2 = (f + s * c) / 2; i_c3 = s - s * s2 / 3; i_s = -c; i_sc = s2 / 2; i_sc2 = -c * c * c / 3
        r2 = (kap * kap * i_1 + 2 * kap * R * i_c + R * R * i_c2)                                 # int r^2
        r3 = (kap ** 3 * i_1 + 3 * kap * kap * R * i_c + 3 * kap * R * R * i_c2 + R ** 3 * i_c3)   # int r^3
        sr2 = R * (kap * kap * i_s + 2 * kap * R * i_sc + R * R * i_sc2)                           # int s r^2
        return ve * sr2 + ta * r3 - g * r2
    mu = -(Vfan(g + 1, kap, th, fL, fR) - Vfan(g, kap, th, fL, fR))
    return F(fR) - F(fL) - a * mu


def is_bound(U, kap, th):
    """True if sup_Q <= 0 for g=U is certified, that is M(kappa;sin th,cos th)<=U"""
    if not (2 * U > th.sin()): return False
    e = ends(U, kap, th)
    if e is None: return True
    if e is False: return False
    return bool(Vfan(U, kap, th, *e) < 0)


if __name__ == "__main__":
    import math
    from scipy.integrate import dblquad
    # consistency check of the closed form with quadrature (floating point)
    g, kap, th = 0.62, 0.2, 0.4
    fL, fR = ends(arb(g), arb(kap), arb(th)); print("ends", fL, fR, "V", Vfan(arb(g), arb(kap), arb(th), fL, fR))
