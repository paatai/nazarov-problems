# Curated by Paata Ivanisvili
# Numbers used in constructor_A2.md (interval arithmetic, 50 digits).
from mpmath import iv, mp
iv.dps = 50; mp.dps = 50
def root(f, lo, hi):
    lo, hi = mp.mpf(lo), mp.mpf(hi)
    assert f(iv.mpf(lo)).b < 0 < f(iv.mpf(hi)).a
    for _ in range(150):
        m = (lo + hi) / 2; v = f(iv.mpf(m))
        if v.b < 0: lo = m
        elif v.a > 0: hi = m
        else: break
    return iv.mpf([lo, hi])
def show(n, x): print(f"{n}: [{mp.nstr(mp.mpf(x.a), 12)}, {mp.nstr(mp.mpf(x.b), 12)}]")
log = iv.log
print("== Theorem E (planar), q=2: z^4+4z^2-4=0 ==")
z2 = 2 * iv.sqrt(iv.mpf(2)) - 2; show("z^2", z2); g = -log(z2) / 2; show("log(1/z)", g)
for k in (4, 5, 10):
    L = log(iv.mpf(k)); s = log(iv.mpf(2)) / L
    show(f"lambda=1/{k}: s", s); show("   bound for D_2^+ of the projection", s - g / L)
print("== Theorem E, general q: 1-sqrt(1-z^2)+((2^q-2)/4)z^2 = 1 ==")
for q in ("1.1", "1.5", "2", "3", "5"):
    qq = iv.mpf(q)
    zq = root(lambda z: 1 - iv.sqrt(1 - z * z) + (iv.mpf(2) ** qq - 2) / 4 * z * z - 1, "0.0001", "0.99999")
    show(f"q={q}: z_q", zq); show("   lambda=1/4: bound for D_q^+", iv.mpf(1) / 2 - log(1 / zq) / ((qq - 1) * log(iv.mpf(4))))
print("== Theorem A in examples of constructor_A.md (natural weights) ==")
s3 = root(lambda t: 1 - 2 * iv.mpf(16) ** (-t) - 2 * iv.mpf(36) ** (-t), "0.1", "0.9")
S = s3 + log(iv.mpf(2)) / log(iv.mpf(24)); show("Theorem 3': s+s'", S)
show("   576^{s+s'} (failure for all q with 2+2^q larger)", iv.mpf(576) ** S)
print("ok")
