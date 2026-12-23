"""Curated by Paata Ivanisvili
Paper audit 2 of paper/trace-reconstruction-few-letters. Independent tests; evidence only, the audit is by hand.

A. Section 2.1: the law of (Y_{s_1},...,Y_{s_k}) from formulas (2.1), (2.2) against direct enumeration of all deletion patterns (small n).
B. Lemma 2.1 and Lemma 2.2: quotients (sum |D_J^r mu|)^(1/r) / (S sqrt(r/m_0)) for one-sided and two-sided groups stay bounded.
C. Lemma 2.3 (b): the division by (1-X)^r, |beta_l| <= binom(L,r), for random sigma with vanishing moments.
D. Section 6: p E(1_{length = m} g) = sum over vectors with a_{h+1} = n, by enumeration (exact rational arithmetic).
E. The words with b = 2 and two letters: the total variation distance for (x, y) divided by the one for two texts that differ in one word W_1.
   By Section 3.2 the cancellation over c gives a factor of the order K^(-r/2) for fixed r.
F. The proof of Lemma 3.2 on small words (b = 2, exhaustive sums over all vectors, random g):
   the telescoping identity with sigma_c E_c, and the claims (3.9) for random vectors that satisfy the hypotheses."""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(1); random.seed(1)

def nu(m, N, q):
    """law of the sum of m geometric steps on {0..N}"""
    p = 1-q; v = np.zeros(N+1)
    d = np.arange(m, N+1); lg = np.array([0.0]+[math.lgamma(x) for x in range(1, N+2)])
    if m <= N: v[m:] = np.exp(lg[d]-math.lgamma(m)-lg[d-m+1]+m*math.log(p)+(d-m)*math.log(q))
    return v
# ---------- A
q = Fr(1, 3); p = 1-q; n = 9; x = [random.randint(0, 1) for _ in range(n)]; places = (2, 3, 6)
direct = {}
for pat in itertools.product((0, 1), repeat=n):
    w = Fr(1)
    for b in pat: w *= p if b else q
    tr = [x[i] for i in range(n) if pat[i]]+['b']*n
    key = tuple(tr[s-1] for s in places); direct[key] = direct.get(key, 0)+w
def nuq(m, d): return Fr(math.comb(d-1, m-1))*p**m*q**(d-m) if d >= m else Fr(0)
form = {}
gaps = [places[0]]+[places[i]-places[i-1] for i in range(1, 3)]
for a in itertools.combinations(range(n), 3):
    w = nuq(gaps[0], a[0]+1)*nuq(gaps[1], a[1]-a[0])*nuq(gaps[2], a[2]-a[1]); key = tuple(x[i] for i in a); form[key] = form.get(key, 0)+w
full = {k: v for k, v in direct.items() if 'b' not in k}
print('A: laws agree exactly on words without blanks:', all(full[k] == form.get(k, 0) for k in full) and set(form) >= set(full))
# ---------- B
def L1diff(v, S, i):
    for _ in range(i):
        w = np.zeros(len(v)+S); w[:len(v)] -= v; w[S:] += v; v = w      # up to translation and sign
    return np.abs(v).sum()
worst1 = worst2 = 0
for q in (0.2, 0.5, 0.8):
    for m in (40, 160, 640):
        N = int(m/(1-q)+30*math.sqrt(m)/(1-q))+50; v = nu(m, N, q)
        for S in (1, 3, 8):
            for i in (1, 2, 4, 7):
                worst1 = max(worst1, L1diff(v, S, i)**(1/i)/(S*math.sqrt(i/m)))
                m2 = 2*m; N2 = int(m2/(1-q)+30*math.sqrt(m2)/(1-q))+50; v2 = nu(m2, N2, q)
                tot = sum(math.comb(i, j)*L1diff(v2, S, j)*L1diff(v, S, i-j) for j in range(i+1)); worst2 = max(worst2, tot**(1/i)/(S*math.sqrt(i/m)))
print(f'B: largest constants, Lemma 2.1: {worst1:.2f}, Lemma 2.2: {worst2:.2f} (q in 0.2, 0.5, 0.8)')
# ---------- C
def vanishing(L, r):
    seen = {}
    while True:
        v = tuple(random.randint(0, 1) for _ in range(L)); key = tuple(sum(c**i for c in range(L) if v[c]) for i in range(r))
        if key in seen and seen[key] != v: return [a-b for a, b in zip(v, seen[key])]
        seen[key] = v
ok = True
for r, L in ((1, 6), (2, 10), (3, 16), (3, 20)):
    sg = vanishing(L, r); B = list(sg)
    for _ in range(r):                                            # divide by (1-X): partial sums
        B = list(itertools.accumulate(B)); ok &= (B[-1] == 0); B = B[:-1]
    H = [random.randint(-9, 9) for _ in range(L)]
    lhs = sum(s*h for s, h in zip(sg, H)); rhs = sum((-1)**r*B[l]*sum((-1)**(r-i)*math.comb(r, i)*H[l+i] for i in range(r+1)) for l in range(L-r))
    ok &= (lhs == rhs) and max(map(abs, B)) <= math.comb(L, r)
print('C: Lemma 2.3 (b) holds in all cases:', ok)
# ---------- D
q = Fr(2, 5); p = 1-q; n = 8; x = [random.randint(0, 1) for _ in range(n)]; ok = True
for m, S in ((5, (1, 4)), (6, (2, 3, 6)), (3, (3,)), (8, (1, 8))):
    g = {}
    G = lambda w: g.setdefault(w, Fr(random.randint(-8, 8), 8))
    lhs = Fr(0)
    for pat in itertools.product((0, 1), repeat=n):
        if sum(pat) != m: continue
        w = p**m*q**(n-m); tr = [x[i] for i in range(n) if pat[i]]; lhs += w*G(tuple(tr[s-1] for s in S))
    s = (0,)+S+(m+1,); rhs = Fr(0)
    for a in itertools.combinations(range(n), len(S)):
        aa = (-1,)+a+(n,); w = Fr(1)
        for i in range(1, len(aa)): w *= nuq(s[i]-s[i-1], aa[i]-aa[i-1])
        rhs += w*G(tuple(x[i] for i in a))
    ok &= (p*lhs == rhs)
print('D: formula (6.1) exact:', ok)
# ---------- E
def words(b, K, sg):
    Wp, Wm = np.array([0]), np.array([1])
    for _ in range(b):
        S = len(Wp); run = np.tile(Wp, K*S); L = len(sg)
        mid = lambda t: np.concatenate([Wp if c == 0 else (Wp if c*t > 0 else Wm) for c in sg])
        Wp, Wm = np.concatenate([run, mid(1), run]), np.concatenate([run, mid(-1), run])
    return Wp, Wm
def conv(u, v):
    n = len(u); f = 1 << (2*n).bit_length(); r = np.fft.irfft(np.fft.rfft(u, f)*np.fft.rfft(v, f), f)[:n]; return r
def tv(X, Y, s, q, cache):
    """total variation distance of the laws of (Y_s)_{s in s}: sum over patterns of |difference|/2, with 0/1/blank letters (blank only at the end)"""
    n = len(X); k = len(s); tot = 0.0
    def law(Z, w):
        cur = None; prev = 0
        for i, si in enumerate(s):
            m = si-prev; key = (m, n)
            if key not in cache: cache[key] = nu(m, n, q)
            base = cache[key][1:n+1] if i == 0 else conv(cur, cache[key][:n])
            cur = base*(Z == w[i]); prev = si
        return cur.sum()
    for w in itertools.product((0, 1), repeat=k): tot += abs(law(X, w)-law(Y, w))
    return tot/2
def best_two(X, Y, center, q, cache, S1):
    n = len(X); sd = math.sqrt(center*(1-q)*q)/(1-q); b = 0.0
    for off in (-1.5, -0.7, 0.0, 0.7, 1.5):
        s1 = int((1-q)*center+off*sd*(1-q))
        for gap in (1, 2, 3, 4, 6, 9): b = max(b, tv(X, Y, (s1, s1+gap), q, cache))
    return b
q = 0.5
for r, sg in ((1, [1, -1]), (2, [1, -1, -1, 1])):
    out = []
    for K in (8, 16, 32):
        X, Y = words(2, K, sg); S1 = 2*K+len(sg); n = len(X); cache = {}
        run = np.tile(words(1, K, sg)[0], n//S1); one = run.copy(); c = K*S1; one[c*S1:(c+1)*S1] = words(1, K, sg)[1]
        a = best_two(X, Y, n//2, q, cache, S1); ref = best_two(run, one, n//2, q, cache, S1); out.append(a/ref)
    print(f'E: two letters, b = 2, r = {r}: (words x, y)/(one word changed), K = 8, 16, 32:', ' '.join(f'{v:.2e}' for v in out),
          ' quotients', ' '.join(f'{out[i]/out[i+1]:.2f}' for i in (0, 1)), f'(theory: 2^(r/2) = {2**(r/2):.2f})')
# ---------- F
def layout(j, K, sg):
    """lengths S_0..S_j"""
    S = [1]
    for _ in range(j): S.append((2*K*S[-1]+len(sg))*S[-1])
    return S
def text(base, K, sg, signs, S):
    """word of scale 2 with prescribed signs of the L words in the middle"""
    P, M = words(1, K, sg); run = np.tile(P, K*S[1]); return np.concatenate([run]+[P if t > 0 else M for t in signs]+[run])
sg, K = [1, 0, -1], 1; L = len(sg); S = layout(2, K, sg); n = S[2]+4; k = 3; ok = True; q = 0.4
U0, B = 2, [range(2+(K*S[1]+c)*S[1], 2+(K*S[1]+c+1)*S[1]) for c in range(L)]
vec = np.array(list(itertools.combinations(range(n), k))); s = (3, 5, 9); N = nu(1, n+1, q)
w = np.ones(len(vec)); prev = np.full(len(vec), -1); sp = 0
for i in range(k):
    v = nu(s[i]-sp, n+2, q); w *= v[vec[:, i]-prev]; prev = vec[:, i]; sp = s[i]
keep = w > 0; vec, w = vec[keep], w[keep]
inU = (vec >= U0) & (vec < U0+S[2]); IU = (inU*(1 << np.arange(k))).sum(1); cB = np.array([((vec >= b.start) & (vec < b.stop)).sum(1) for b in B])
for rep in range(5):
    G = rng.uniform(-1, 1, size=(1 << k, 1 << k)); ends = rng.integers(0, 2, 4)
    def T(signs): return np.concatenate([ends[:2], text(None, K, sg, signs, S), ends[2:]])
    def val(signs): z = T(signs)[vec]; return G[IU, (z*(1 << np.arange(k))).sum(1)]
    for limit in (2, 4):                                            # j = 1: |I_U| < 2^(j+1) = 4;  limit 2 only for the identity
        A = inU.sum(1) < limit; D = lambda m, a, b: float((w[m]*(val(a)[m]-val(b)[m])).sum())
        plus = [1 if c == 0 else c for c in sg]; minus = [1 if c == 0 else -c for c in sg]
        total = D(A, plus, minus); main = err = 0.0; th = list(plus); half = limit//2; steps = 0
        for c in range(L):
            if sg[c] == 0: continue
            th2 = list(th); th2[c] = -th2[c]; Ac = A & (cB[c] >= half); err += D(A & ~Ac, th, th2); steps += 1
            a, b = list(th), list(th2)
            for c2 in range(L):
                if c2 == c: continue
                assert (cB[c2][Ac] < half).all()                     # at most one word contains many places
                for t, sign in ((a, 1), (b, -1)):
                    t2 = list(t); t2[c2] = 1; err += sign*D(Ac, t, t2)
                    if t is a: a = t2
                    else: b = t2
            st = [1]*L; zc = [1]*L; zc[c] = -1; main += sg[c]*D(Ac, st, zc)
            th = th2                                                 # the next step starts from the new text
        ok &= abs(total-main-err) < 1e-13
print('F: decomposition in the proof of Lemma 3.2, all', len(vec), 'vectors, 5 random g: identity holds:', ok)
sg, K = [1, -1], 4; L = 2; S = layout(2, K, sg); S1 = S[1]; U0 = 7; tests = 0; ok = True
P, M = words(1, K, sg); star = np.concatenate([rng.integers(0, 2, U0), text(None, K, sg, [1]*L, S), rng.integers(0, 2, 400)])
zc = []
for c in range(L): z = star.copy(); z[U0+(K*S1+c)*S1:U0+(K*S1+c+1)*S1] = M; zc.append(z)
B = [(U0+(K*S1+c)*S1, U0+(K*S1+c+1)*S1) for c in range(L)]
for rep in range(60000):
    k = random.randint(1, 5); c = random.randrange(L); c2 = random.randrange(L); a0 = random.randrange(*B[c])
    lo, hi = sorted((random.randint(0, k-1), random.randint(0, k-1)))               # the group J
    i0 = random.randint(lo, hi); a = [None]*k; a[i0] = a0; good = True
    for i in range(i0+1, k):
        a[i] = a[i-1]+(random.choice((1, 2, 3, random.randint(1, K*S1*S1//4))) if i <= hi else random.randint(L*S1, 3*L*S1) if i == hi+1 else random.randint(1, 50))
    for i in range(i0-1, -1, -1):
        a[i] = a[i+1]-(random.choice((1, 2, 3, random.randint(1, K*S1*S1//4))) if i >= lo else random.randint(L*S1, 3*L*S1) if i == lo-1 else random.randint(1, 50))
    if a[0] < 0 or a[-1] >= len(star) or a[hi]-a[lo] > K*S1*S1/2: continue
    I = [i for i in range(k) if B[c][0] <= a[i] < B[c][1]]
    if min(I) != i0: continue
    b = [a[i]+(c2-c)*S1*(lo <= i <= hi) for i in range(k)]; tests += 1
    iu = lambda v: [U0 <= t < U0+S[2] for t in v]
    ok &= iu(a) == iu(b) and I == [i for i in range(k) if B[c2][0] <= b[i] < B[c2][1]] and [star[t] for t in a] == [star[t] for t in b] and [zc[c][t] for t in a] == [zc[c2][t] for t in b]
print('F: motion (3.9), random vectors:', tests, 'configurations, all claims hold:', bool(ok))
