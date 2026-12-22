# Curated by Paata Ivanisvili
# Check of 8.4 in constructor_A2.md for the Riesz kernel (n=1): the Taylor terms of order k of
#   sum_i kappa_i(x-z+...)..., i.e. d^k/de^k [ (u+e h).h g(|u+e h|) ] at e=0,  kappa_i(v)=v_i g(|v|), h = z-x,
# have Phi_0 = 0 for every k (for even k by parity, for odd k because Phi_0 kills the antisymmetrized form).
# With u.h = -p q c, the (p,c) part is psi(e) = (-p c + e) g(sqrt(p^2 - 2 e p c + e^2)); weight p^{s-1}(1-c^2)^{(s-3)/2}.
import mpmath as mp
mp.mp.dps = 25
def bump(r):
    if r <= 0.5 or r >= 2: return mp.mpf(0)
    t = (r - 1.25) / 0.75
    return mp.exp(1 - 1 / (1 - t * t)) * (1 + r / 3)
def check(s, k):
    g = lambda r: r ** (-s - 1) * bump(r)
    def inner(p):
        def f(c):
            psi = lambda e: (-p * c + e) * g(mp.sqrt(p * p - 2 * e * p * c + e * e))
            return mp.diff(psi, 0, k, h=mp.mpf('1e-4')) * (1 - c * c) ** ((s - 3) / 2)
        # substitution c = cos t handles the integrable singularity at c = +-1 for s < 3
        return mp.quad(lambda t: f(mp.cos(t)) * mp.sin(t), [0, mp.pi / 2, mp.pi]) * p ** (s - 1)
    val = mp.quad(inner, [0.5, 1, 1.5, 2])
    absval = mp.quad(lambda p: mp.quad(lambda t: abs(mp.diff(lambda e: (-p*mp.cos(t)+e)*g(mp.sqrt(p*p-2*e*p*mp.cos(t)+e*e)), 0, k, h=mp.mpf('1e-4'))) * mp.sin(t)**(s-2), [0, mp.pi/2, mp.pi]) * p**(s-1), [0.5, 1, 1.5, 2])
    return val, absval
for s in (mp.mpf('1.5'), mp.mpf('2.5')):
    for k in (1, 3):
        v, a = check(s, k)
        print(f"s={mp.nstr(s,3)}, k={k}: Phi_0 = {mp.nstr(v, 5)}   (size of the integrand: {mp.nstr(a, 5)})")
