# Curated by Paata Ivanisvili
# Lemma 8: s|S| + int_{R minus S} min{s, (Delta/2)(X_S-1)} <= sqrt(s(s+Delta)) |S|.  Exact form for polynomial data: 40 digits, S given by end points, X_S = R/sqrt(prod), R from the vanishing integrals; the integral is split at the points where X_S = c_*.
import mpmath as mp, random
mp.mp.dps = 30; random.seed(3)
def theta1(S):                                      # coefficients of the monic R with integral 0 over every component; returns X_S on R minus S and tests int (X_S-1) = |S|
    N = len(S); mid = [(a+b)/2 for a, b in S]
    def w(x, j): return mp.fprod(1/mp.sqrt(abs((x-a)*(x-b))) for k, (a, b) in enumerate(S) if k != j)
    M = mp.matrix(N, N); r = mp.matrix(N, 1)
    for j, (a, b) in enumerate(S):
        f = lambda p, k: (lambda x: w(x, j)*(mp.fprod(x-mid[i] for i in range(N) if i != k) if k is not None else mp.fprod(x-m for m in mid)))(mid[j]-(b-a)/2*mp.cos(p))
        for k in range(N): M[j, k] = mp.quad(lambda p: f(p, k), [0, mp.pi/2, mp.pi])
        r[j] = -mp.quad(lambda p: f(p, None), [0, mp.pi/2, mp.pi])
    c = mp.lu_solve(M, r); return lambda x: abs(mp.fprod(x-m for m in mid)+sum(c[k]*mp.fprod(x-mid[i] for i in range(N) if i != k) for k in range(N)))/mp.sqrt(mp.fprod(abs((x-a)*(x-b)) for a, b in S))
def lhs(S, X, s, D):
    cs = 1+2*s/D; g = lambda x: min(s, D/2*(X(x)-1)); I = mp.mpf(0); L = S[-1][1]-S[0][0]
    def cut(e, sgn, far):                           # point at which X = c_* next to the end point e (X decreases from infinity)
        lo, hi = mp.mpf(10)**-28, far
        if X(e+sgn*hi) >= cs: return hi
        for _ in range(90): m = mp.sqrt(lo*hi); lo, hi = (m, hi) if X(e+sgn*m) >= cs else (lo, m)
        return hi
    for e, sgn in ((S[-1][1], 1), (S[0][0], -1)):
        d = cut(e, sgn, L*1000); I += s*d+mp.quad(lambda v: D/2*(X(e+sgn*mp.exp(v))-1)*mp.exp(v), mp.linspace(mp.log(d), mp.log(d)+75, 26))
    for (a, b), (c, d) in zip(S, S[1:]):
        x = [b+(c-b)*mp.mpf(i)/40 for i in range(1, 40)]; m = min(x, key=X)
        if X(m) >= cs: I += s*(c-b); continue
        u, v = cut(b, 1, m-b), cut(c, -1, c-m); I += s*(u+v)+mp.quad(lambda q: D/2*(X(q)-1), mp.linspace(b+u, c-v, 7))
    return s*sum(b-a for a, b in S)+I
if __name__ == '__main__':
    X = theta1([(mp.mpf(0), mp.mpf(1))]); print('interval, equality expected:', [mp.nstr(lhs([(mp.mpf(0), mp.mpf(1))], X, mp.mpf(s), mp.mpf(D))/mp.sqrt(mp.mpf(s)*(mp.mpf(s)+mp.mpf(D))), 12) for s, D in ((1, 1), (.1, 3), (9.6, .97))])
    w = 0
    for it in range(40):
        n = random.randint(2, 4); y = mp.mpf(0); S = []
        for i in range(n): y += mp.exp(random.uniform(-4, 1)) if i else 0; l = mp.exp(random.uniform(-3, 0)); S.append((y, y+l)); y += l
        X = theta1(S); s, D = mp.exp(random.uniform(-3, 3)), mp.exp(random.uniform(-3, 3)); q = lhs(S, X, s, D)/(mp.sqrt(s*(s+D))*sum(b-a for a, b in S)); w = max(w, q)
    print('40 random sets with 2 to 4 components: largest left/right =', mp.nstr(w, 12))
