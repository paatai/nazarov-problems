# Curated by Paata Ivanisvili
# Paper audit 2 of paper/cantor-sums-algebraic: machine test of the combinatorial part of Lemma 6.4 (automatic blocks, predictors, failures, schedule
# from the right, prefix-free word, decoder from the left) for ALL integers |z| <= beta^n and small n.  The block length r and the threshold m are free
# parameters here (their size matters only for the count of the automatic blocks, not for the logic).  Lemma 6.3 is not tested.
import math, sys
import numpy as np
def run(beta, gamma, lam, d, n, r, m):
    th = math.log(beta)/math.log(gamma); k = lambda h: int(math.floor(h*th+1e-12))
    B = int(math.floor(beta**n+1e-9)); z = np.arange(-B, B+1, dtype=np.float64); ld = lam*beta**d*gamma**(-k(d))
    x = np.array([beta**(i-n)*z for i in range(n+1)]); y = np.array([ld*gamma**(-k(n-i))*z for i in range(n+1)])
    dist = lambda t: np.abs(t-np.rint(t)); de = np.maximum(dist(x), dist(y))**2
    cum = np.vstack([np.zeros(len(z)), np.cumsum(de[1:], axis=0)])          # energy of [i,s], i>=1, is cum[s]-cum[i-1]
    E = lambda i, s: cum[s]-cum[i-1]
    s = [min(a*r, n) for a in range(math.ceil(n/r)+1)]; N = len(s)-1
    def stage_in(i, e, U):                                                  # is there a pair with energies <= U and 1/6 <= |difference| <= 2 beta
        v = x[i][e <= U]
        if len(v) < 2: return False
        lo = np.searchsorted(v, v+1/6-1e-12); ok = lo < len(v)
        return bool(np.any(v[lo[ok]]-v[ok] <= 2*beta+1e-12))
    Dstar = [i for i in range(1, n-r+1) if stage_in(i, E(i, i+r), m)]
    auto = {a for a in range(1, N+1) if a >= N-1 or any(s[a-1] < i <= s[a] for i in Dstar)}
    Dc, Pc = {}, {}
    def lst(b, U):                                                          # blocks a' <= b that contain a stage of D(s_{b+},U)
        if (b, U) not in Dc:
            S = s[min(N, b+1)]; D = [i for i in range(1, S+1) if stage_in(i, E(i, S), U)]
            Dc[b, U] = ([a for a in range(1, b+1) if any(s[a-1] < i <= s[a] for i in D)], len(D))
        return Dc[b, U]
    rnd = lambda t: math.floor(t+.5)
    def pred(a, b, q):
        if (a, b, q) not in Pc:
            I = np.nonzero(np.abs(x[s[a-1]]-q) <= 2/3+1e-12)[0]
            if len(I) == 0: Pc[a, b, q] = 0
            else:
                e = E(s[a-1]+1, s[min(N, b+1)])[I]; j = I[np.nonzero(e <= e.min()+1e-13)[0][0]]; Pc[a, b, q] = rnd(x[s[a]][j])
        return Pc[a, b, q]
    words = {}; steps_total = 0; maxpay = 0
    for j in range(len(z)):
        def fails(a, b):
            t, u = x[s[a-1]][j], x[s[a]][j]
            return any(abs(pred(a, b, q)-u) > 2/3+1e-12 for q in range(math.ceil(t-2/3), math.floor(t+2/3)+1))
        q0 = rnd(x[0][j]); bits = ['{:02b}'.format(q0+1)]; b = N; Pay = set(auto); used = 0; tot = cum[n][j]
        while True:
            F = [a for a in range(1, b+1) if a not in auto and fails(a, b)]
            if not F: bits.append('1'); break
            a = max(F); M = E(s[a-1]+1, s[min(N, b+1)])[j]; assert M > m, 'claim M>m'
            U = 2.0**math.ceil(math.log2(M)); L, D = lst(b, U); assert a in L, 'claim: stage of D(s,U)'
            w1 = 5; w2 = math.ceil(math.log2(1+D))   # exponent + 16 in 5 bits, because m < 1 is allowed in this test
            bits += ['0', format(int(math.log2(U))+16, '0%db' % w1), format(L.index(a), '0%db' % w2) if w2 else '']
            Pay.add(a); used += M; steps_total += 1; b = a-1
            if b == 0: bits.append('1'); break
        assert used <= 2*tot+1e-9; assert len(Pay) <= len(auto)+2*tot/m+1e-9
        w = ''.join(bits); paid = {a: rnd(x[s[a]][j]) for a in Pay}
        # decoder: uses only the word w and the paid integers, in the order of the blocks
        pos = 2; q = int(w[:2], 2)-1; b = N; P2 = set(auto); bb = {}
        while True:
            if w[pos] == '1':
                for a in range(1, b+1): bb[a] = b
                pos += 1; break
            pos += 1; w1 = 5; U = 2.0**(int(w[pos:pos+w1], 2)-16); pos += w1
            L, D = lst(b, U); w2 = math.ceil(math.log2(1+D)); a = L[int(w[pos:pos+w2], 2) if w2 else 0]; pos += w2
            for c in range(a, b+1): bb[c] = b
            P2.add(a); b = a-1
        assert pos == len(w) and P2 == Pay
        for a in range(1, N+1):
            q = paid[a] if a in P2 else pred(a, bb[a], q); assert abs(q-x[s[a]][j]) <= 2/3+1e-9
        assert q == z[j]; words[w] = 1; maxpay = max(maxpay, len(Pay))
    W = sorted(words); assert all(not W[i+1].startswith(W[i]) for i in range(len(W)-1)), 'prefix-free'
    return dict(blocks=N, integers=len(z), automatic=len(auto), words=len(W), steps=steps_total, max_paid=maxpay)
print('Curated by Paata Ivanisvili')
for par in [(2.5, 5, 1, 0, 12, 2, .02), (2.5, 5, math.sqrt(2), 3, 12, 2, .01), (2.5, 5, 1, 7, 12, 3, .03), (1+2**.5, 5, .7, 2, 12, 2, .01), (7/3, 9, 1, 5, 12, 2, .01),
            (3, 2+3**.5, math.pi, 1, 10, 2, .02), (3, 4, 1, 0, 10, 1, .02), (3, 4, 1, 0, 10, 2, .02), (3+2**.5, 5, 1, 4, 7, 1, .02), (2.5, 5, 1, 0, 12, 1, .001)]:
    print('beta=%.4f gamma=%.4f lambda=%.4f d=%d n=%d r=%d m=%.3f:' % par, run(*par)); sys.stdout.flush()
print('all assertions passed: claim M>m, stage in D(s,U), sum of M <= 2E, number of paid blocks, decoder = encoder, q_a within 2/3, last integer = z, prefix-free')
