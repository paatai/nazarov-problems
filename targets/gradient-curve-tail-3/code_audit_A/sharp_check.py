# Curated by Paata Ivanisvili
# Hostile audit of the sharp bound for N064: independent numerical tests (evidence only, no proof).
#  (1) fixed points: for random rational r of degree n, #{r(z) = conj z} <= 5n-5 and #{r(z) = conj z, |r'(z)| < 1} <= 2n-2
#  (2) formula (3.5): DX in the frame of the ridge, X = -grad U
#  (3) rows of zeros at distance b: size of grad U on the ridge between two rows, against 4 b exp(-b^2)
#  (4) Lemma 8, Step 3: solutions of L(z) + c h(z) = conj z near a slow ridge; the proof predicts at least one for every interval between
#      consecutive multiples of pi of the phase, where c|h| is much larger than |grad U| on the ridge (here: at least 5 times)
#  (5) second proof, Section 6: local maxima of U + eps Re cos(kz) along a slow ridge, one for each period
#  (6) Lemma 8, Step 2: the four phases: smallest value of (change of the angle seen from z*) * s / |zeta^+ - zeta^-|
import numpy as np
rng = np.random.default_rng(64)
P = np.polynomial.polynomial

# (1)
def solutions(p, q):
    n = max(len(p), len(q)) - 1
    ps, qs = np.conj(p), np.conj(q)                       # r#(w) = conj r(conj w)
    pw = [np.array([1.0 + 0j])]; qw = [np.array([1.0 + 0j])]
    for _ in range(n): pw.append(P.polymul(pw[-1], p)); qw.append(P.polymul(qw[-1], q))
    num = np.zeros(1, complex); den = np.zeros(1, complex)
    for k in range(len(ps)): num = P.polyadd(num, ps[k] * P.polymul(pw[k], qw[n - k]))
    for k in range(len(qs)): den = P.polyadd(den, qs[k] * P.polymul(pw[k], qw[n - k]))
    pol = P.polysub(num, P.polymul([0, 1], den)); z = P.polyroots(pol)
    dp = P.polyder(pol)
    for _ in range(40): z = z - P.polyval(z, pol) / P.polyval(z, dp)
    r = P.polyval(z, p) / P.polyval(z, q)
    ok = np.abs(np.conj(r) - z) < 1e-6 * (1 + np.abs(z)); z = z[ok]
    d = (P.polyval(z, P.polyder(p)) * P.polyval(z, q) - P.polyval(z, p) * P.polyval(z, P.polyder(q))) / P.polyval(z, q) ** 2
    return len(z), int((np.abs(d) < 1).sum())
for n in (2, 3, 4):
    mt = ma = 0
    for t in range(4000):
        c = lambda m: rng.normal(size=m) + 1j * rng.normal(size=m)
        kind = t % 3
        if kind == 0: p, q = c(n + 1), c(n + 1)
        elif kind == 1:                                   # equal point masses, the extremal type for lenses
            a = c(n) * 0.8; q = P.polyfromroots(a); p = np.zeros(n, complex)
            for j in range(n): p = P.polyadd(p, P.polyfromroots(np.delete(a, j)) / n)
        else: p, q = c(n + 1), c(2)                       # pole at infinity
        a, b = solutions(p, q); mt = max(mt, a); ma = max(ma, b)
    print("(1) n=%d: most solutions found %d (bound %d), most attracting %d (bound %d)" % (n, mt, 5 * n - 5, ma, 2 * n - 2))

# theta function with zeros in rows at distance b, spacing pi/b: U = log|theta_1(bz)| - y^2, L = f'/f = z + b theta_1'/theta_1(bz)
def theta(b, z, N=9):
    q = np.exp(-b * b); u = b * z; k = np.arange(-N, N + 1)
    e = (-1.0) ** k * q ** ((k + 0.5) ** 2)
    E = np.exp(1j * np.multiply.outer(u, 2 * k + 1)) * e
    s0 = E.sum(-1); s1 = (E * (1j * (2 * k + 1) * b)).sum(-1); s2 = (E * (1j * (2 * k + 1) * b) ** 2).sum(-1)
    return s0, s1, s2
def L(b, z): s0, s1, _ = theta(b, z); return z + s1 / s0
def dL(b, z): s0, s1, s2 = theta(b, z); return 1 + s2 / s0 - (s1 / s0) ** 2
def U(b, z): s0, _, _ = theta(b, z); return np.log(np.abs(s0)) - np.imag(z) ** 2

# (2)
er = 0
for _ in range(200):
    b = 1.8; z = complex(rng.uniform(-1, 1), rng.uniform(0.3, 1.5)); X = lambda w: w - np.conj(L(b, np.array(w))); h = 1e-6
    d = complex(dL(b, np.array(z))); al = -np.angle(d) / 2; A, B = rng.normal(size=2); u = np.exp(1j * al) * (A + 1j * B)
    er = max(er, abs((X(z + h * u) - X(z - h * u)) / (2 * h) - np.exp(1j * al) * ((1 - abs(d)) * A + 1j * (1 + abs(d)) * B)))
print("(2) largest error of (3.5): %.1e" % er)

# (3)
for b in (1.5, 2.0, 2.5, 3.0):
    x = np.linspace(0, np.pi / b, 4001); z = x + 0.5j * b
    print("(3) b=%.1f: max |grad U| on the ridge = %.3e, 4b exp(-b^2) = %.3e" % (b, np.abs(L(b, z) - np.conj(z)).max(), 4 * b * np.exp(-b * b)))

# (4)  regime of the proof: slowness of the ridge << c|h| << 1; here c = 0.05/max|h| and |grad U| <= 1.5e-3 on the ridge
b = 3.0; s = 2.0; z0 = 0.5j * b
for q in (16, 32, 64):
    for zs, name in ((3j * s, "3is"), (3 * s * np.exp(0.25j * np.pi), "3s e^{i pi/4}")):
        x = np.linspace(-s, s, 40001); c = 0.05 / np.abs(((x - zs) / (2 * s)) ** q).max(); Y = 0.1
        hh = lambda w: c * ((w - zs) / (2 * s)) ** q
        dh = lambda w: c * q * ((w - zs) / (2 * s)) ** (q - 1) / (2 * s)
        ph = np.unwrap(np.angle(hh(x + 0j)))              # alpha = 0 on the ridge
        k = np.floor(ph / np.pi).astype(int); a = np.abs(hh(x)); pred = 0
        for v in np.unique(k):
            I = np.where(k == v)[0]                       # one interval of the phase [v pi, (v+1) pi)
            if I[0] > 0 and I[-1] < len(x) - 1 and a[I].min() >= 5 * 1.5e-3: pred += 1
        w = x[::10] + 1j * rng.uniform(-Y, Y, size=len(x[::10])); start = w.copy()
        for _ in range(80):
            G = L(b, z0 + w) - np.conj(z0) + hh(w) - np.conj(w); D = dL(b, z0 + w) + dh(w)
            e = -(np.conj(D) * G + np.conj(G)) / (np.abs(D) ** 2 - 1)               # Newton: D e - conj(e) = -G
            e = e * np.minimum(1, 0.05 / np.maximum(np.abs(e), 1e-300)); w = w + e
            w = np.where((np.abs(w.imag) > 0.5) | (np.abs(w.real) > 1.5 * s), start, w)
        G = np.abs(L(b, z0 + w) - np.conj(z0) + hh(w) - np.conj(w)); g = w[(G < 1e-11) & (np.abs(w.imag) < Y) & (np.abs(w.real) < s)]
        S = []
        for v in g:
            if all(abs(v - t) > 1e-6 for t in S): S.append(v)
        print("(4) q=%d, z*=%s: predicted at least %d solutions near the ridge, found %d distinct ones" % (q, name, pred, len(S)))

# (5)
b = 3.0; k = 6.0; eps = 0.05
x = np.linspace(-6, 6, 4801); y = np.linspace(-0.4, 0.4, 161); Z = x[None, :] + 1j * y[:, None] + 0.5j * b
W = U(b, Z) + eps * np.real(np.cos(k * (Z - 0.5j * b)))
m = (W[1:-1, 1:-1] > W[:-2, 1:-1]) & (W[1:-1, 1:-1] > W[2:, 1:-1]) & (W[1:-1, 1:-1] > W[1:-1, :-2]) & (W[1:-1, 1:-1] > W[1:-1, 2:])
print("(5) local maxima on a ridge of length 12: %d; k*length/(2 pi) = %.1f" % (int(m.sum()), k * 12 / (2 * np.pi)))

# (6)
z = np.sqrt(rng.uniform(size=400000)) * np.exp(2j * np.pi * rng.uniform(size=400000)); w = z + 10 ** rng.uniform(-3, -0.7, size=400000) * np.exp(2j * np.pi * rng.uniform(size=400000))
ok = np.abs(w) < 1; z, w = z[ok], w[ok]
a = np.maximum(np.abs(np.angle((w - 3) / (z - 3))), np.abs(np.angle((w - 3j) / (z - 3j))))
print("(6) min over pairs of max(change of angle)/|difference| (s=1): %.4f, needed 1/11 = %.4f" % ((a / np.abs(w - z)).min(), 1 / 11))
