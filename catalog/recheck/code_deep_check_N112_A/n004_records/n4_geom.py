# Curated by Paata Ivanisvili
"""Geometry of a parameter box for n = 4: outward rational bounds for l(k), H_0(k), C(k) (main.tex l. 390-411).
All functions take and return fmpq; every rounding is outward on the grid 10^-9."""
from flint import fmpq, fmpz, arb, ctx
ctx.prec = 160
DEN = 10**9
PI = arb.pi()
CK = 3 * PI / 16                       # kappa_4/(2 kappa_3) = 3 pi/16

def lo(a):                             # rational lower bound of an arb / fmpq on the grid 10^-9
    f = (arb(a) * DEN).lower().floor(); return fmpq(int(f.unique_fmpz()), DEN)
def hi(a):
    return -lo(-arb(a))

def Y0(k): return (1 - (1 - k)**4) / (4 * k)
def I2(k): return fmpq(1, 3) - 3 * k / 4 + 3 * k**2 / 5 - k**3 / 6
def J2(k):
    b = (4 * Y0(k) - 1) / 3
    return b**3 / 3 + (1 - b) * (b**2 / 4 + 2 * b * (1 - b) / 20 + 2 * (1 - b)**2 / 120)
def l_lo(k): return lo(arb(Y0(k) / (6 * I2(k))).sqrt())
def l_hi(k): return hi(arb(Y0(k) / (6 * I2(k))).sqrt())
def H0_hi(k): return hi(arb(Y0(k) / (6 * J2(k))).sqrt())
def C_lo(k): return lo(CK / arb(Y0(k)))
def C_hi(k): return hi(CK / arb(Y0(k)))

def box_geom(k0, k1, u, v, c0, c1, r0=None):
    """returns dict with L,H,Cm,Cp,cm,cp,zm,zp or None if the box is geometrically empty"""
    k0, k1, u, v, c0, c1 = map(fmpq, (k0, k1, u, v, c0, c1))
    L = lo(arb(u * l_lo(k0))); H = hi(arb(v * H0_hi(k1)))
    if r0 is not None and fmpq(r0) > L: L = fmpq(r0)
    Cm, Cp = C_lo(k0), C_hi(k1)
    cm = max(fmpq(1), Cm, c0)
    # extra (own) reduction: c^4 >= A = c/C gives c^3 >= 1/C >= 1/Cp
    t = lo((1 / arb(Cp))**(arb(1) / 3))
    cm = max(cm, t)
    cp = min(v * Cp, c1)
    if cm > cp or L >= 1 or H <= 1: return None
    return dict(L=L, H=H, Cm=Cm, Cp=Cp, cm=cm, cp=cp, zm=cm / H, zp=cp / L, u=u, v=v)

def inv_J_minorant(L, H, xs):
    """affine minorants of 1/J on the segments [x_i,x_(i+1)] (values at both ends), J(x) = L^2 x + sqrt((H^2-L^2)(1-L^2 x^2)).
    J is concave, so 1/J is convex and every tangent is a minorant; the value at the tangent point is lowered by 10^-9 |segment|, which
    absorbs the rounding (< 10^-9) of the slope.   J >= h: a normal eta at the boundary point rho(e)e has e.eta >= L x, and K lies in the
    ball of radius H cut by the half-space y.eta <= rho e.eta (main.tex l. 1833-1838)."""
    out = []; c = arb(H * H - L * L)
    for i in range(len(xs) - 1):
        a, b = xs[i], xs[i + 1]; m = (max(a, 1 / H) + min(b, 1 / L)) / 2
        w = (c * (1 - arb(L * L * m * m))).sqrt(); J = arb(L * L * m) + w; dJ = arb(L * L) - c * arb(L * L * m) / w
        s = lo(-dJ / J**2); v = lo(1 / J - arb(b - a) * arb(fmpq(1, 10**9)))
        out.append((v + s * (a - m), v + s * (b - m)))
    return out

if __name__ == "__main__":
    for k in ('22/100', '30/100', '34746/100000', '38/100', '45/100', '57/100'):
        k = fmpq(*map(int, k.split('/')))
        print(float(k), 'l', float(l_lo(k)), 'H0', float(H0_hi(k)), 'C', float(C_lo(k)), 'smax', float(1 / l_lo(k)))
