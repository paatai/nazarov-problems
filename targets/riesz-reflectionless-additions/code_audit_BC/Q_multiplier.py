# Curated by Paata Ivanisvili
# Test of the Mellin formula of Step 1 (Theorem A and Theorem A').
# rho = h_l(x) exp(-|x|^2), h_l a harmonic polynomial of degree l with ||h_l||_{L^2(S)} = 1.
# U = |x|^{1-s} * rho = C (a)_l/(b)_l h_l 1F1(a+l; b+l; -r^2), a=(s-1)/2, b=d/2, C = pi^{d/2} Gamma((d-s+1)/2)/Gamma(d/2).
# Direct:   Q_0 = -(2/(s-1)) int |x|^{-kap} (x.grad U) rho dx          (kap = s-1: Theorem A)
# Formula:  Q_0 = 1/(pi (s-1) c0) int Re[(g+i xi) A_l(-g+i xi)] |What(xi)|^2 dxi,  W(t) = e^{g t} U_l(e^t), g=(s-1-kap)/2.
from mpmath import mp, mpf, gamma, quad, hyp1f1, rf, pi, exp, inf, re, arg, mpc, loggamma, im, rgamma
mp.dps = 20

def A(l, z, d, sg):   # (-Delta)^sg |x|^z Y_l = A |x|^{z-2sg} Y_l
    return mpf(4)**sg*gamma((l-z)/2+sg)*gamma((l+d+z)/2)*rgamma((l-z)/2)*rgamma((l+d+z)/2-sg)

def test(d, s, l, kap=None):
    d = mpf(d); s = mpf(s); kap = s-1 if kap is None else mpf(kap)
    g = (s-1-kap)/2; sg = (d+1-s)/2; a = (s-1)/2; b = d/2
    c0 = mpf(4)**sg*pi**(d/2)*gamma(sg)/gamma(d/2-sg)      # (-Delta)^sg |x|^{1-s} = c0 delta
    C = pi**(d/2)*gamma(sg)/gamma(d/2)*rf(a, l)/rf(b, l)
    u = lambda r: C*r**l*hyp1f1(a+l, b+l, -r*r)
    du = lambda r: C*(l*r**(l-1)*hyp1f1(a+l, b+l, -r*r) - 2*r**(l+1)*(a+l)/(b+l)*hyp1f1(a+l+1, b+l+1, -r*r)) if l > 0 else C*(-2*r*(a)/(b)*hyp1f1(a+1, b+1, -r*r))
    direct = -2/(s-1)*quad(lambda r: r**(-kap)*r*du(r)*r**l*exp(-r*r)*r**(d-1), [0, 1, 2, 4, 8])
    # Mellin transform of U_l in closed form: int_0^oo r^{l} 1F1(a+l;b+l;-r^2) r^{g-i xi} dr/r ; (g - i xi) * it is -(transform of V-part)
    def Mell(xi):
        z = (l+g-mpc(0, 1)*xi)/2
        return C*mpf(1)/2*gamma(z)*gamma(a+l-z)*gamma(b+l)/(gamma(a+l)*gamma(b+l-z))
    def integrand(xi):
        zz = -g+mpc(0, 1)*xi
        return re((g+mpc(0, 1)*xi)*A(l, zz, d, sg))*abs(Mell(xi))**2
    eps = mpf(10)**(-9)
    form = 2/(pi*(s-1)*c0)*quad(integrand, [eps, 1, 2, 4, 8, 16, 32, 64])
    return direct, form

if __name__ == "__main__":
    for (d, s, l, k) in [(5, 2, 0, None), (7, 4, 0, None), (8, 3.5, 0, None), (10, 5.5, 0, None), (25, 13.5, 0, None),
                         (5, 2, 1, None), (7, 4, 1, None), (9, 5, 2, None), (12, 6.5, 3, None),
                         (12, 7, 0, 4), (12, 7, 1, 4), (15, 9, 0, 5), (15, 9, 2, 5), (30, 6, 0, 4), (4, 1.5, 0, 0.3), (20, 11, 0, None)]:
        x, y = test(d, s, l, k)
        print(f"d={d}, s={s}, l={l}, kappa={'s-1' if k is None else k}: direct {mp.nstr(x, 12)}, formula {mp.nstr(y, 12)}, rel.err {mp.nstr(abs(x-y)/abs(x), 3)}")
