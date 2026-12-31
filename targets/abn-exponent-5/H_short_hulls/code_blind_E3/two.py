# Curated by Paata Ivanisvili
# Levels (2 max u) of the blocks of a union of two intervals [A|g|B] (lengths A, B, gap g): u' = P(x)/sqrt(prod), P monic quadratic, elliptic integrals by Gauss-Legendre.
import numpy as np
xg, wg = np.polynomial.legendre.leggauss(80)
def _I(f, a, b): x = (a+b)/2+(b-a)/2*xg; return (b-a)/2*np.sum(wg*f(x))
def levels(A, g, B):
    """returns (level of the left block A, level of the right block B)"""
    # s = distance to the gap; left: x=-s, right: x=g+s
    def I1(j, S=None):
        f = lambda t: 2*(-g*np.sinh(t)**2)**j/np.sqrt((A-g*np.sinh(t)**2)*(g+B+g*np.sinh(t)**2))
        h = lambda r: 2*(-(A-r*r))**j/np.sqrt((A-r*r)*(g+A-r*r)*(g+B+A-r*r))
        if S is None: S = A
        if S <= A/2: return _I(f, 0, np.arcsinh(np.sqrt(S/g)))
        return _I(f, 0, np.arcsinh(np.sqrt(A/2/g)))+_I(h, np.sqrt(max(A-S, 0)), np.sqrt(A/2))
    def I2(j, S=None):
        f = lambda t: 2*(g+g*np.sinh(t)**2)**j/np.sqrt((B-g*np.sinh(t)**2)*(A+g+g*np.sinh(t)**2))
        h = lambda r: 2*(g+B-r*r)**j/np.sqrt((B-r*r)*(g+B-r*r)*(A+g+B-r*r))
        if S is None: S = B
        if S <= B/2: return _I(f, 0, np.arcsinh(np.sqrt(S/g)))
        return _I(f, 0, np.arcsinh(np.sqrt(B/2/g)))+_I(h, np.sqrt(max(B-S, 0)), np.sqrt(B/2))
    M = np.array([[I1(1), I1(0)], [I2(1), I2(0)]]); al, be = np.linalg.solve(M, [-I1(2), -I2(2)]); d = np.sqrt(al*al/4-be); x1, x2 = -al/2-d, -al/2+d
    return 2*abs(I1(2, -x1)+al*I1(1, -x1)+be*I1(0, -x1)), 2*abs(I2(2, x2-g)+al*I2(1, x2-g)+be*I2(0, x2-g))
V1 = lambda y, g, tot=1.: levels(tot-y, g, y)[0]
V2 = lambda m, c, tot=1.: levels(tot-m, c, m)[1]
def Gstar(m, e):
    if m <= e: return np.inf
    lo, hi = 1e-14, 50.
    if V1(m, hi, 1+e) > 1: return np.inf
    for _ in range(60):
        c = np.sqrt(lo*hi)
        if V1(m, c, 1+e) > 1: lo = c
        else: hi = c
    return hi
if __name__ == '__main__':
    print('check [.5|1|.5]:', levels(.5, 1., .5), ' Psi(e)=1-V1(.136;e):', [(e, round(1-V1(.136, e), 4)) for e in [1e-8, 1e-6, 1e-4, 1e-3, .005, .01, .02, .03, .04, .06, .08]])
    print('largest g with V1(m;g)>=1/1.08 for m:', [(m, next((round(g, 4) for g in np.linspace(.12, .0002, 600) if V1(m, g) >= 1/1.08), 0)) for m in [.06, .07, .08, .09, .1, .12, .14, .175]])
    for e in [.002, .005, .01, .02, .03, .04, .05, .06]:
        P = 1-V1(.136, e); print('e=%.3f Psi=%.4f ; allowed Phi(m) = min(Psi,..)-e-2G*(m,e):' % (e, P), [(m, round(P-e-2*Gstar(m, e), 4)) for m in [1.2*e, 1.5*e, 2*e, 3*e, .1, .136] if m <= .136])
