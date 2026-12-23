# Elementary constants of the claim (N076), recomputed independently.
#  1. Z_p = int (psi(p)-psi(x))_+ dx  versus  |int_p^q x log x dx|  and the closed form.
#  2. psi(1-d) > psi(1+d) on (0,1], hence Z_{1+d} < Z_{1-d}.
#  3. Z_{1+-d} = (2/3) d^3 (1+O(d)).
from mpmath import mp, mpf, log, quad, findroot, e, lambertw
mp.dps = 30

def psi(x):
    x = mpf(x)
    return mpf(1) if x == 0 else x*log(x) - x + 1

def q_of(p):
    p = mpf(p)
    if p == 0: return e
    if p >= e: return mpf(0)
    c = p*(log(p) - 1)             # q(log q - 1) = c, q = exp(1+W(c/e))
    br = 0 if p < 1 else -1        # p<1 -> q in (1,e): principal branch; p>1 -> q in (0,1): branch -1
    w = lambertw(c/e, br)
    return mp.exp(1 + w.real)

def Z_int(p):
    p = mpf(p); q = q_of(p)
    a, b = min(p, q), max(p, q)
    pts = [a, (a+b)/2, b] if not (a < 1 < b) else [a, 1, b]
    return quad(lambda x: psi(p) - psi(x), pts)

def Z_xlogx(p):
    p = mpf(p); q = q_of(p)
    a, b = min(p, q), max(p, q)
    f = lambda x: x*log(x) if x > 0 else mpf(0)
    pts = [a, 1, b] if a < 1 < b else [a, b]
    return abs(quad(f, pts))

def Z_closed(p):
    p = mpf(p); q = q_of(p)
    g = lambda x: x**2*(2*log(x) - 1)/4 if x > 0 else mpf(0)
    return abs(g(q) - g(p))

if __name__ == "__main__":
    print("p, q(p), Z_int, Z_xlogx, Z_closed")
    for p in ['0', '0.05', '0.3', '0.7', '0.95', '1.05', '1.4', '2', '2.2', '2.7', '2.71828182845904523536', '3', '3.5', '10']:
        print(p, mp.nstr(q_of(p), 10), mp.nstr(Z_int(p), 14), mp.nstr(Z_xlogx(p), 14), mp.nstr(Z_closed(p), 14))
    print("Z_0 - e^2/4 =", mp.nstr(Z_closed(0) - e**2/4, 5))
    print("\nd, Z_{1-d}, Z_{1+d}, ratio to (2/3)d^3, psi(1-d)-psi(1+d)")
    for d in ['0.001', '0.01', '0.1', '0.3', '0.5', '0.8', '0.99', '1']:
        d = mpf(d)
        zm, zp = Z_closed(1-d), Z_closed(1+d)
        print(mp.nstr(d, 4), mp.nstr(zm, 10), mp.nstr(zp, 10), mp.nstr(zm/(2*d**3/3), 8), mp.nstr(zp/(2*d**3/3), 8), mp.nstr(psi(1-d)-psi(1+d), 6), "Z_{1+d}<Z_{1-d}:", zp < zm)
