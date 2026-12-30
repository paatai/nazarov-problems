# Curated by Paata Ivanisvili
# Test 6: the internal identities of the proof of the arc lemma (Lemma 5 of the report; Lemma 3 in an earlier numbering), random zeta_k on the circle, high precision.
from mpmath import mp, mpf, mpc, exp, sin, pi, chebyt, conj, arg, fabs, rand, linspace
mp.dps = 40
w1 = w2 = w3 = w4 = mpf(0)
for trial in range(40):
    M = 1 + trial % 4; e = mpf(rand()) * mpf('6.2') + mpf('0.05'); g = sin(e / 4)
    zeta = [exp(2j * pi * rand()) for _ in range(M)]
    def Q(z):
        r = mpc(1)
        for a in zeta: r *= (z - a)
        return r
    psi = lambda w: w * (g * w - 1) / (w - g)
    b = lambda w: w * (w - g) / (1 - g * w)
    c = mpc(1)
    for a in zeta: c *= -conj(a)
    m = max(fabs(Q(-exp(1j * t))) for t in linspace(-e / 2, e / 2, 801))
    V = lambda z: 2 * c * z ** (-M) * Q(z) ** 2 / m ** 2 - 1
    for t in linspace(0, 2 * pi, 60):
        w = exp(1j * (t + mpf('0.01'))); z = psi(w)
        w1 = max(w1, fabs(fabs(z) - 1), fabs(arg(-z)) - e / 2)                 # psi(circle) in the arc
        w2 = max(w2, fabs(fabs(b(w)) - 1))
        w3 = max(w3, fabs(V(z) - (2 * fabs(Q(z)) ** 2 / m ** 2 - 1)))            # V real on the circle
    for n in (1, 2, 3):
        w = mpf(10) ** 12 * exp(1j * mpf('0.3'))
        G = chebyt(n, V(psi(w))) / b(w) ** (M * n)
        w4 = max(w4, fabs(fabs(G) / ((4 * g ** (2 * M) / m ** 2) ** n / 2) - 1))   # value at infinity
print("max(||psi|-1|, |arg(-psi)|-e/2):", mp.nstr(w1, 5))
print("max ||b|-1|:", mp.nstr(w2, 5))
print("max |V - (2|Q|^2/m^2-1)| on the circle:", mp.nstr(w3, 5))
print("relative error of |G_n(infinity)| = (1/2)(4 g^{2M}/m^2)^n at |w|=1e12:", mp.nstr(w4, 5))
