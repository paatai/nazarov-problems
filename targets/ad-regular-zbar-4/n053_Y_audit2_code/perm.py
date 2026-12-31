# Curated by Paata Ivanisvili
# [K2] (5.4),(5.5): permutation formula for K; [A] (4.1),(4.2),(4.4): dual numbers. Random tests.
import numpy as np
rng = np.random.default_rng(0); worst = 0; low = 9; thin = 9
K = lambda w: np.conj(w) / w**2
for _ in range(20000):
    x = rng.normal(size=3) + 1j * rng.normal(size=3) * rng.choice([1, .1, .01])
    p = sum(2 * (K(x[i] - x[j]) * np.conj(K(x[i] - x[k]))).real for i, j, k in ((0, 1, 2), (1, 0, 2), (2, 0, 1)))
    a = [abs(x[1] - x[2]), abs(x[0] - x[2]), abs(x[0] - x[1])]; S = abs(((x[1] - x[0]) * np.conj(x[2] - x[0])).imag) / 2
    c2 = (4 * S / (a[0] * a[1] * a[2]))**2
    cs = [(a[(i + 1) % 3]**2 + a[(i + 2) % 3]**2 - a[i]**2) / (2 * a[(i + 1) % 3] * a[(i + 2) % 3]) for i in range(3)]
    q = -c2 * (1 + 8 * np.prod(cs)); scale = 1 / min(a)**2
    worst = max(worst, abs(p - q) / scale); low = min(low, p / c2 + 2)
    if min(cs) <= -1 / np.sqrt(2): thin = min(thin, p / c2)
print('p formula: max error %.1e; min(p/c^2)+2 = %.4f (>=0); min p/c^2 with an angle >= 135 deg: %.4f (>=3)' % (worst, low, thin))
class D:  # a+jb, j^2=0
    def __init__(s, a, b=0): s.a, s.b = a, b
    def __mul__(s, o): o = o if isinstance(o, D) else D(o); return D(s.a * o.a, s.a * o.b + s.b * o.a)
    def __add__(s, o): return D(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return D(s.a - o.a, s.b - o.b)
k = lambda w: D(1 / w, np.conj(w) / w**2)
def dd(f, S):
    r = D(0)
    for i, p in enumerate(S):
        t = f(p)
        for j, q in enumerate(S):
            if j != i: t = t * k(p - q)
        r = r + t
    return r
f = lambda z: D(np.exp(z.real) + 1j * z.imag**2, np.sin(z)); S = list(rng.normal(size=5) + 1j * rng.normal(size=5))
l = dd(f, S); r = k(S[0] - S[1]) * (dd(f, [S[0]] + S[2:]) - dd(f, S[1:])); one = dd(lambda z: D(1), S)
print('divided differences (4.2): error %.1e; constant function: %.1e' % (abs(l.a - r.a) + abs(l.b - r.b), abs(one.a) + abs(one.b)))
