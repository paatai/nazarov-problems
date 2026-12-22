"""The proof printed on the sheet of N141 (Steps 1-3), run literally with general K > 2/c^2 and 1 < q < 2, 80 digits, against an adversary that returns any f allowed by (D) and (B).
Checked: decrease mu*w in every step, (S) for every stage, the cost of every stage, |F| <= C_3, and |z_j+x_j(F)| >= K^{-r} a_j/2 for the r = r(j) of the text; also both bounds of (c)."""
import mpmath as mp, random
mp.mp.dps = 80; random.seed(10); R = random.random; M = mp.mpf


def ph(cplx): return mp.expjpi(2*R()) if cplx else M(random.choice([-1, 1]))
def D(U, al, K): return mp.fsum(max(K*x-abs(u), 0)**2 for u, x in zip(U, al))


def oracle(U, al, B, w, c, cplx):
    m = len(U); f = [M(0)]*m; g = {j: al[j]*M(R())**random.choice([0, 1, 4]) for j in B}; s = c*mp.sqrt(w)/mp.fsum(al[j]*g[j] for j in B); g = {j: s*x for j, x in g.items()}
    if mp.fsum(x*x for x in g.values()) > 1: g = {j: c*al[j]/mp.sqrt(w) for j in B}
    for j in B: f[j] = g[j]*ph(cplx)
    rest = mp.sqrt(max(0, 1-mp.fsum(x*x for x in g.values()))); O = sorted((j for j in range(m) if j not in g), key=lambda j: abs(U[j])/(al[j]+M(10)**-70)); O = O[:max(1, int(len(O)*R()))]
    h = {j: (U[j] if R() < .8 else al[j]*ph(cplx)) for j in O}; n = mp.sqrt(mp.fsum(abs(x)**2 for x in h.values()))
    if n > 0:
        for j in O: f[j] = rest*h[j]/n*random.choice([1, -1])
    return f


def stage(U, al, v, c, K, cplx, stat):
    """Step 2; returns the new U and the sum of the norms"""
    mu = K*(K*c*c-2); cost = M(0); D0 = d = D(U, al, K)
    while True:
        B = [j for j in range(len(U)) if abs(U[j]) < al[j]]; w = mp.fsum(al[j]**2 for j in B)
        if w <= v: break
        if R() < .5:
            random.shuffle(B); C = []; w = M(0)
            for j in B:
                C.append(j); w += al[j]**2
                if w > v: break
            B = C
        t = K*c*mp.sqrt(w); f = oracle(U, al, B, w, c, cplx); assert mp.fsum(abs(x)**2 for x in f) <= 1+M(10)**-60 and mp.fsum(al[j]*abs(f[j]) for j in B) >= c*mp.sqrt(w)*(1-M(10)**-60)
        P, Q = [u+t*x for u, x in zip(U, f)], [u-t*x for u, x in zip(U, f)]; dp, dq = D(P, al, K), D(Q, al, K); U, e = (P, dp) if dp <= dq else (Q, dq)
        assert e <= d-mu*w+M(10)**-60*D0; stat[0] += 1; stat[1] = max(stat[1], mu*w/(d-e)); d = e; cost += t
    assert cost <= K*c/mu*D0/mp.sqrt(v)*(1+M(10)**-50); return U, cost


tot = [0, M(0)]; n = 0; close = M('inf')
for c, K, q in ((M(1), M('2.1'), M('1.9')), (M(1), M(4), M('1.5')), (M('.7'), M('4.3'), M('1.8')), (M('.4'), M(14), M('1.7')), (M('.2'), M(60), M('1.6'))):
    mu = K*(K*c*c-2); C2 = K*K*c/mu; C3 = C2*K/(K-1)
    for cplx in (0, 1):
        for kind in range(6):
            m = 40; a = [M(10)**(-[0, 2, 6, 12, 3, 1][kind]*R()) for _ in range(m)]
            if kind == 5: a = [M(1)]+[M(1)/200]*(m-1)
            nn = mp.sqrt(mp.e*mp.fsum(x*x for x in a)); a = [x/nn for x in a]
            z = [[M(0), x*K**(-random.randint(0, 6))*ph(cplx)*R(), M(10)**random.choice([-60, 0, 2])*ph(cplx)][kind % 3] for x in a]; U = list(z); F = M(0); r = 0
            need = []
            for x in a:
                k = 0
                while not (mp.exp(-q**k) < x*x and C3*mp.exp(-q**k*(1-q/2)) <= x/2): k += 1
                need.append(k)
            stop = min(max(need)+1, 11 if q > 1.7 else 13)
            while r < stop:
                bad = mp.fsum(x*x for x, u in zip(a, U) if abs(u) < K**-r*x*(1-M(10)**-60)); assert bad <= mp.exp(-q**r)*(1+M(10)**-60), ('(S)', r, mp.nstr(bad/mp.exp(-q**r)-1, 5))
                U, k = stage(U, [K**(-r-1)*x for x in a], K**(-2*r-2)*mp.exp(-q**(r+1)), c, K, cplx, tot); assert k <= C2*K**-r*mp.exp(-q**r*(1-q/2))*(1+M(10)**-50); F += k; r += 1
            assert F <= C3
            for j in range(m):
                if need[j] <= r: ratio = abs(U[j])/(K**-need[j]*a[j]/2); assert ratio >= 1; close = min(close, ratio)
            n += 1
            for s in (M('.5'), M('.05'), M('.001')):              # (c): Step 2 with K=4/c^2, F=0
                b = [x*mp.sqrt(mp.e) for x in a]; V, k = stage(list(z), b, s, c, 4/c**2, cplx, tot); assert k <= 8*c**-3/mp.sqrt(s)
print('%d runs (5 triples (c,K,q), real and complex), %d steps: all assertions hold; largest mu w/(actual decrease) = %.3f, smallest |z_j+x_j(F)|/(K^{-r}a_j/2) = %.2f' % (n, tot[0], tot[1], close))
