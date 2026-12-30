# Curated by Paata Ivanisvili
# Hostile audit of n045_S1: RIGOROUS sign of tr I(nu) for the product examples of Section 2 (ball arithmetic, python-flint / Arb).
# nu = n-fold product of nu_1;  nu_1 = theta (2 pi)^{-j/2} sum_{i<=m} 1_I^{(x)j} dH^j on m orthogonal coordinate j-planes of R^{jm},  I = {a <= |x| <= b}.
# s = jn, d = jmn.  Exact parameters: b = q a, a^2 = 2 log q/(q^2-1) (so b e^{-b^2/2} = a e^{-a^2/2} exactly), theta = 1/(m g0^j), g0 = P(a<=|N|<=b).
# With tau = v^2:  tr I/c = -2 n int_0^oo A(v) E(v)^{n-1} dv,
#   E = theta [ Ah^j + (m-1)(wh G)^j ],  A = theta j [ Ah^{j-1} al + (m-1)(wh G)^{j-1} be ],
#   X ~ phi 1_I/g0,  Ah = E P_tau 1_I(X),  al = E X (P_tau 1_I)'(X),  wh = E e^{-X^2/2tau},  G = P(a <= v|N| <= b),  be = -G E (X^2/tau) e^{-X^2/2tau}.
# al, wh, be, G are closed forms in erf; Ah is an integral of an entire function (nested rigorous quadrature acb.integral).
# Pieces: [0,v0]: |A| E^{n-1} <= bound; [v0,V]: acb.integral; [V,oo): explicit power bound.
import sys, time
from fractions import Fraction
from flint import arb, acb, ctx
ctx.prec = 80
def Q(x): f = Fraction(x); return arb(f.numerator) / arb(f.denominator)
R2 = arb(2).sqrt(); R2PI = (2 * arb.pi()).sqrt()
def phi(z): return (-z * z / 2).exp() / R2PI
def Phid(u, w): return ((w / R2).erf() - (u / R2).erf()) / 2          # Phi(w)-Phi(u)

class Ex:
    def __init__(s, j, m, n, q):
        s.j, s.m, s.n = j, m, n; q = Q(q); s.q = q; s.a = (2 * q.log() / (q * q - 1)).sqrt(); s.b = q * s.a
        s.g0 = 2 * Phid(s.a, s.b); s.th = 1 / (m * s.g0 ** j)
    def al(s, v):                                                       # (2/g0) int_a^b x phi(x) D(x) dx, D = sum +- phi_v(x-c)
        t = 1 + v * v; rt = t.sqrt(); sg = v / rt; tot = 0
        for c, e in ((s.a, 1), (s.b, -1), (-s.b, 1), (-s.a, -1)):
            mu = c / t; lo = (s.a - mu) / sg; hi = (s.b - mu) / sg
            tot = tot + e * phi(c / rt) / rt * (mu * Phid(lo, hi) - sg * (phi(hi) - phi(lo)))
        return 2 * tot / s.g0
    def rest(s, v):
        sg = v / (1 + v * v).sqrt(); lo = s.a / sg; hi = s.b / sg; P = Phid(lo, hi); G = 2 * Phid(s.a / v, s.b / v)
        wh = 2 * sg * P / s.g0; m2 = sg * (sg * sg * P - sg * (s.b * phi(hi) - s.a * phi(lo)))
        return wh, G, -G * 2 * m2 / (s.g0 * v * v)
    def Ah(s, v, tol):
        den = v * R2; a, b = s.a, s.b
        def f(x, an): return phi(x) * (((b - x) / den).erf() - ((a - x) / den).erf() + ((b + x) / den).erf() - ((a + x) / den).erf()) / 2
        return acb.integral(f, acb(a), acb(b), abs_tol=tol, rel_tol=tol) * 2 / s.g0
    def integrand(s, v, an=False, tol=arb(2) ** -34):
        A = s.Ah(v, tol); wh, G, be = s.rest(v); j, m = s.j, s.m; B = wh * G
        E = s.th * (A ** j + (m - 1) * B ** j); D = s.th * j * (A ** (j - 1) * s.al(v) + (m - 1) * B ** (j - 1) * be)
        return D * E ** (s.n - 1)
    def trace(s, v0=Fraction(1, 10 ** 6), V=12, tol=arb(2) ** -26):
        n, j, m = s.n, s.j, s.m
        # [0,v0]: 0 <= E <= 1 (Theta_1 <= 1); |Ah|,|wh|,|G| <= 1; |be| <= max y^2 e^{-y^2/2} = 2/e; |al| <= (2/g0) b phi(a) * int|D| , int |D| <= 4
        cA = s.th * j * (8 * s.b * phi(s.a) / s.g0 + (m - 1) * 2 / arb(1).exp()); small = 2 * n * Q(v0) * cA
        # [V,oo): P_tau 1_I, G <= L/v, L = 2(b-a)/sqrt(2pi); wh <= 1; |al| <= b*4*phi_v(0) = 4b/(sqrt(2pi) v); |be| <= G (2/e)
        L = 2 * (s.b - s.a) / R2PI; k = j * n                                # E <= th m (L/v)^j, |A| <= th j (L/v)^{j-1} (4b/sqrt(2pi)+(m-1)(2/e)L)/v
        big = 2 * n * s.th * j * L ** (j - 1) * (4 * s.b / R2PI + (m - 1) * 2 * L / arb(1).exp()) * (s.th * m * L ** j) ** (n - 1) * arb(V) ** (1 - k) / (k - 1)
        val = acb.integral(s.integrand, acb(Q(v0)), acb(V), abs_tol=tol, rel_tol=tol, eval_limit=10 ** 6)
        mid = -2 * n * val.real; err = arb(0, float((small + big).upper()) * 1.0000001 + 1e-300)
        return mid + err, mid, small, big

if __name__ == "__main__":
    ex = {"30/60": (2, 2, 15, "6337/1000"), "28/56": (2, 2, 14, "6337/1000"), "26/78": (2, 3, 13, "4"), "24/72": (3, 3, 8, "2991/500"), "20/160": (5, 8, 4, "10481/2000"), "18/18432": (18, 1024, 1, "11353/2000")}
    for key in sys.argv[1:]:
        j, m, n, q = ex[key]; t0 = time.time(); e = Ex(j, m, n, q); T, mid, sm, bg = e.trace(v0=Fraction(1, 10 ** (10 if m > 100 else 8)))
        print(f"s={j*n} d={j*m*n} (j={j} m={m} n={n} q={q}): a={float(e.a):.6f} b={float(e.b):.6f} g0={float(e.g0):.6f} theta={e.th.str(8)} theta<=1: {bool(e.th <= 1)}")
        print(f"   tr I/c in {T.str(12)}   NEGATIVE PROVED: {bool(T < 0)}   (middle part {mid.str(12)}, |[0,v0]| <= {float(sm.upper()):.2e}, |tail| <= {float(bg.upper()):.2e}; {time.time()-t0:.0f} s)", flush=True)
