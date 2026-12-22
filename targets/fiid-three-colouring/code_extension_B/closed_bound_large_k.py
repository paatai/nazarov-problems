# Curated by Paata Ivanisvili
"""The finite check in the proof of Theorem B for k >= 2500 (audit_extension_B.md): with eta = 71/10000 and c = 1-eta,

     Phi(l) = (exp(c l) - 1 - l)/l^2 - ln l - 16/10000 > 0   on [3/2, 16],

and the constants eta >= 2/k + 2 ln k/(k-3), 16/10000 >= ln k/(2k-1) for k >= 2500 (both right sides decrease in k, so k = 2500 is
enough).  Exact rational arithmetic: exp from below by a Taylor partial sum, ln from above by the atanh series with a tail bound.
On a cell [a,b]: Phi >= exp(c a)/b^2 - (1+a)/a^2 - ln b - 16/10000."""
from fractions import Fraction as Fr
eta = Fr(71, 10000); c = 1 - eta; eps = Fr(16, 10000)

def exp_low(x, J=40):               # x >= 0
    s = t = Fr(1)
    for j in range(1, J + 1): t = t * x / j; s += t
    return s

def ln_up(x, J=30):                 # x >= 1; ln x = m ln 2 + ln(x/2^m), 1 <= x/2^m < 2
    m = 0
    while x >= 2: x /= 2; m += 1
    def atanh_series(u):
        s = Fr(0); p = u
        for j in range(J): s += p / (2 * j + 1); p *= u * u
        return 2 * (s + p / ((2 * J + 1) * (1 - u * u)))      # tail bounded by the geometric series
    return m * atanh_series(Fr(1, 3)) + atanh_series((x - 1) / (x + 1))

L = ln_up(Fr(2500))
assert Fr(2, 2500) + 2 * L / 2497 <= eta and L / 4999 <= eps
print("k = 2500: 2/k + 2 ln k/(k-3) <= %.6f <= eta = 0.0071, ln k/(2k-1) <= %.6f <= 0.0016" % (float(Fr(2,2500)+2*L/2497), float(L/4999)))
a = Fr(3, 2); h = Fr(1, 100); worst = None; cells = 0
while a < 16:
    b = min(a + h, Fr(16))
    v = exp_low(c * a) / b**2 - (1 + a) / a**2 - ln_up(b) - eps
    assert v > 0, float(a)
    if worst is None or v < worst[0]: worst = (v, a)
    a = b; cells += 1
print("Phi > 0 on [3/2,16]: %d cells, smallest lower bound %.4f near l = %.2f" % (cells, float(worst[0]), float(worst[1])))
# l >= 16: exp(c l) >= (c l)^5/120 >= 2 l^3 > l^2 (ln l + 0.0016) + 1 + l
assert c**5 * 16**2 >= 240
print("c^5*16^2 = %.2f >= 240, so exp(c l) >= (c l)^5/5! >= 2 l^3 for l >= 16" % float(c**5 * 256))
