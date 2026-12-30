# Curated by Paata Ivanisvili
# N213, P2, blind reconstruction: S7-S9, S11.
# (1) S7: norms, Laplacian and frequencies.  (2) S8, S9: the decompositions as exact identities for random (non-positive) a, beta, gamma.
# (3) the two sides of S8/S9 (quartic forms against direct integrals).  (4) S11: smallest eigenvalues.
import itertools, numpy as np
rng = np.random.default_rng(17)
cx = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)


# ---------------- S7
def s7(n, p):
    subs = list(itertools.product([0, 1], repeat=n)); fh = {S: complex(cx(1)[0]) for S in subs}
    pts = list(itertools.product([1, -1], repeat=n))
    Ef = np.mean([abs(sum(fh[S] * np.prod([x[j] for j in range(n) if S[j]]) for S in subs)) ** p for x in pts])
    y = rng.random(n) * 2 * np.pi

    def F(y, w=lambda k: 1.0):
        out = 0
        for S in subs:
            T = np.eye(1)
            for j in range(n):
                T = np.kron(T, np.array([[0, np.exp(1j * y[j])], [np.exp(-1j * y[j]), 0]]) if S[j] else np.eye(2))
            out = out + w(sum(S)) * fh[S] * T
        return out
    sv = np.linalg.svd(F(y), compute_uv=False); h = 1e-3
    lap = sum((F(y + h * e) - 2 * F(y) + F(y - h * e)) / h ** 2 for e in np.eye(n))
    return abs(np.mean(sv ** p) - Ef), np.abs(-lap - F(y, lambda k: k)).max()


print("S7: |tr|F(y)|^p - E|f|^p| at a random y, |(-Lap F) - F_{Nf}| (finite differences):", ["%.1e, %.1e" % s7(n, p) for n, p in ((2, 3.0), (3, 5.0), (4, 2.5))])


# ---------------- symmetric random functions of (s1,s2,s3,s4)
class Sym:
    """random function with phi(4321)=phi(2143)=phi; cyc=True: also phi''=phi; anti=True: phi'=-phi"""
    def __init__(self): self.t = {}
    def __call__(self, *s):
        orb = [s, (s[3], s[2], s[1], s[0]), (s[1], s[0], s[3], s[2]), (s[2], s[3], s[0], s[1])]
        k = min(orb)
        if k not in self.t: self.t[k] = rng.normal()
        return self.t[k]


rot = lambda s: (s[1], s[2], s[3], s[0])
tr4 = lambda A, B, C, D: np.trace(A @ B.conj().T @ C @ D.conj().T)


def s8(n, m, d, box):
    """returns: direct Re int tr|F|^2F*(-Lap F) - c int tr|F|^4  (as quartic form), and the decomposition (1/2) sum_G sum_eta (...)"""
    fr = [x for x in itertools.product(range(-box, box + 1), repeat=n) if any(x)]
    fr = [fr[i] for i in rng.choice(len(fr), min(m, len(fr)), replace=False)]
    F = {x: cx(d, d) for x in fr}; Fs = {tuple(-np.array(x)): A.conj().T for x, A in F.items()}
    al, be, c = Sym(), Sym(), 0.7
    # a with a+a' = S/2-2c:  a = S/4-c+(al-al')/2, which has the symmetries of S8
    a = lambda *s: sum(s) / 4 - c + (al(*s) - al(*rot(s))) / 2
    nn = lambda v: float(np.dot(v, v)); left = 0; right = 0; quart = 0
    for G in (F, Fs):
        for x1, x2, x3 in itertools.product(G, repeat=3):
            x4 = tuple(np.array(x1) - np.array(x2) + np.array(x3))
            if x4 not in G: continue
            s = tuple(nn(v) for v in (x1, x2, x3, x4)); T = tr4(G[x1], G[x2], G[x3], G[x4])
            if G is F: left += (sum(s) / 2 - 2 * c) * T; quart += s[0] * T - c * T
            eta = np.array(x1) - np.array(x2); u = nn(eta); mp_ = (np.array(x1) + np.array(x2)) / 2; mq = (np.array(x4) + np.array(x3)) / 2
            dp, dq = (s[0] - s[1]) / 2, (s[3] - s[2]) / 2; b, b1 = be(*s), be(*rot(s)); S = sum(s)
            if u > 0:
                right += (a(*s) + (b1 + b / 2) * u - b * S / 2 + 2 * b * dp * dq / u + 2 * b * (mp_ @ mq - dp * dq / u)) * T
                assert dp ** 2 <= u * ((s[0] + s[1]) / 2 - u / 4) + 1e-9
            else:
                right += (a(*s) - b * S / 2 + 2 * b * (mp_ @ mq)) * T
    return left, right, 2 * quart.real


print("S8: Q_{S/2-2c}(F), decomposition over F and F*, 2(Re int tr|F|^2F*(-Lap F) - c int tr|F|^4):")
for (n, m, d, box) in ((1, 6, 2, 4), (2, 9, 2, 1), (2, 8, 3, 2), (3, 12, 1, 1)):
    l, r, q = s8(n, m, d, box); print("   n=%d: %.10f  %.10f  %.10f" % (n, l.real, r.real, q))


def s9(n, d, keep):
    subs = [S for S in itertools.product([0, 1], repeat=n) if sum(S) >= 1 and rng.random() < keep]
    F = {S: cx(d, d) for S in subs}; Fs = {S: A.conj().T for S, A in F.items()}
    al, be, ga0, c = Sym(), Sym(), Sym(), 0.6
    a = lambda *s: sum(s) / 2 - c + (al(*s) - al(*rot(s))) / 2; ga = lambda *s: ga0(*s) - ga0(*rot(s))
    right = 0; union = 0; one = 0; ener = 0
    for G in (F, Fs):
        for S1, S2, S3 in itertools.product(G, repeat=3):
            S4 = tuple((x + y + z) % 2 for x, y, z in zip(S1, S2, S3))
            if S4 not in G: continue
            s = tuple(sum(v) for v in (S1, S2, S3, S4)); T = tr4(G[S1], G[S2], G[S3], G[S4])
            if G is F: union += sum(1 for j in range(n) if S1[j] + S2[j] + S3[j] + S4[j]) * T; one += T; ener += s[0] * T
            t = sum((x + y) % 2 for x, y in zip(S1, S2)); n4 = sum(1 for j in range(n) if S1[j] + S2[j] + S3[j] + S4[j] == 4)
            ep = np.array(S1) - np.array(S2); eq = np.array(S4) - np.array(S3); dp, dq = (s[0] - s[1]) / 2, (s[3] - s[2]) / 2
            b, b1 = be(*s), be(*rot(s)); S = sum(s); assert abs(s[0] - s[1]) <= t <= s[0] + s[1] and (s[0] + s[1] - t) % 2 == 0
            v = a(*s) + (b1 + b / 2) * t - b * S / 2 + (2 * b + ga(*s) - 1) * n4
            if t > 0: v += 2 * b * dp * dq / t + b / 2 * (ep @ eq - 4 * dp * dq / t)
            right += v * T
    # direct computation of sum_j (E tr|f|^4 - E tr|E_j f|^4) and Re E tr |f|^2 f* N f
    pts = list(itertools.product([1, -1], repeat=n)); val = lambda x, W: sum((W(S) * F[S] * np.prod([x[j] for j in range(n) if S[j]]) for S in F), np.zeros((d, d), complex))
    t4 = lambda A: np.trace(A.conj().T @ A @ A.conj().T @ A).real; E4 = np.mean([t4(val(x, lambda S: 1)) for x in pts])
    D = sum(E4 - np.mean([t4(val(x, lambda S: 1 - S[j])) for x in pts]) for j in range(n))
    en = np.mean([np.trace((lambda A: A.conj().T @ A @ A.conj().T)(val(x, lambda S: 1)) @ val(x, lambda S: sum(S))).real for x in pts])
    return 2 * (D - c * E4), 2 * (union - c * one).real, right.real, en, ener.real


print("S9: 2(sum_j(E tr|f|^4-E tr|E_jf|^4) - c E tr|f|^4) directly, as quartic form, by the decomposition;  Re E tr|f|^2f*Nf directly, as form")
for (n, d, keep) in ((2, 2, 1.0), (3, 2, 1.0), (4, 1, 0.8), (4, 2, 0.6)):
    print("   n=%d d=%d: %.9f  %.9f  %.9f;   %.9f  %.9f" % ((n, d) + s9(n, d, keep)))

# ---------------- S11
mn = 9
for t in range(4000):
    k = int(rng.integers(2, 9)); s = rng.random((k, 2)) ** rng.choice([1, 4]) * 10 ** rng.uniform(-2, 2); u = 10 ** rng.uniform(-3, 3); th = rng.choice([0, rng.random(), 0.999]); ep = 10 ** rng.uniform(-1, 1)
    sg = s.sum(1); de = (s[:, 0] - s[:, 1]) / 2; ta = 2 * de / sg; TT = np.outer(ta, ta); E = ep * TT / (1 - th * TT); DD = np.outer(de, de)
    K = .5 * u * E + 2 * E * DD / u - .5 * E * (sg[:, None] + sg[None, :]) + 2 * ep / u * DD
    w = np.linalg.eigvalsh(K); mn = min(mn, w[0] / np.abs(w).max())
print("S11: smallest eigenvalue / largest modulus in 4000 random kernels: %.2e" % mn)
