# Curated by Paata Ivanisvili
# Hostile audit A, test 2 (own code): exact laws of traces for small n, the two bounds of Theorem 1, classes of words, data processing, Lemma 5(b), Lemma 6.
import numpy as np, itertools, sys
from math import comb, log, log2, exp, ceil, sqrt
from decks import deck_table                                          # N(u,x) for all words
rng = np.random.default_rng(1)
def tail(n, p, k): return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(k, n+1))
def laws(n, p):                                                      # rows x, columns all words of length 0..n
    D = deck_table(n, n); return np.hstack([D[j]*(p**j*(1-p)**(n-j)) for j in range(n+1)]), D
def kappa(D, S, n):
    for k in range(1, n+1):
        if len({tuple(r) for r in D[k][S]}) == len(S): return k
# (a) the laws are probabilities; P(|Y| = j) is binomial; the minimal distance over all pairs is at most pi and of order p^kappa
for n in range(2, 8):
    for p in (.02, .1, .3, .6, .9):
        L, D = laws(n, p); assert abs(L.sum(1)-1).max() < 1e-12
        k = kappa(D, np.arange(2**n), n); pi = tail(n, p, k)
        tv = min(.5*np.abs(L[i+1:]-L[i]).sum(1).min() for i in range(2**n-1))
        assert tv <= pi*(1+1e-12), (n, p)
        if p in (.02, .3): print('n = %d, p = %.2f: kappa = %d, min TV = %.3e, pi = P[Bin >= kappa] = %.3e, ratio %.3f' % (n, p, k, tv, pi, tv/pi))
# (b) exact optimal error for two words and T traces (likelihood ratio, small support) against the lower bound, for the pair 0110, 1001
L, D = laws(4, .5); i, j = 0b0110, 0b1001; pi = tail(4, .5, 3)
print('0110, 1001: TV = %.6f, pi = %.6f (p = 1/2)' % (.5*np.abs(L[i]-L[j]).sum(), pi))
P, Q = L[i].copy(), L[j].copy(); T = 1; PT, QT = P, Q
while True:
    err = .5*np.minimum(PT, QT).sum()                                 # least average error, prior 1/2; both errors <= delta forces err <= delta
    print('   T = %d: best average error %.5f; bound by the proof (1-T pi)/2 = %.5f; sharper bound (1-pi)^T/2 = %.5f' % (T, err, max(0, (1-T*pi)/2), (1-pi)**T/2))
    assert err >= max(0, (1-T*pi)/2)-1e-12 and err >= (1-pi)**T/2-1e-12
    if T == 5: break
    PT, QT = np.outer(PT, P).ravel(), np.outer(QT, Q).ravel(); s = PT+QT > 0; PT, QT = PT[s], QT[s]; T += 1
# (c) random classes C with 2..40 words of length n = 7: min TV over the class <= P[Bin(n,p) >= kappa(C)]
n = 7
for p in (.05, .4):
    L, D = laws(n, p); worst = 0; ks = []
    for _ in range(300):
        S = np.sort(rng.choice(2**n, size=int(rng.integers(2, 41)), replace=False)); k = kappa(D, S, n); ks.append(k)
        tv = min(.5*np.abs(L[S[a+1:]]-L[S[a]]).sum(1).min() for a in range(len(S)-1)); worst = max(worst, tv/tail(n, p, k))
    print('n = 7, p = %.2f, 300 random classes (thresholds %s): max of (min TV)/pi = %.4f <= 1' % (p, sorted(set(ks)), worst)); assert worst <= 1+1e-12
# (d) Lemma 5(b): E[N(v,Y)/C(j,k) | |Y| = j] = N(v,x)/C(n,k), all x, v, j
n = 6; D = deck_table(n, n)
for k in range(1, n+1):
    for j in range(k, n+1):
        V = deck_table(j, k)[k]; assert np.allclose(D[j] @ V/comb(n, j)/comb(j, k), D[k]/comb(n, k), atol=1e-13)
print('Lemma 5(b) verified for n = 6, all x, v, k <= j <= 6')
# (e) data processing: padding by zeros or by any fixed word does not increase the distance
mx = 0
for p in (.1, .5):
    L4, _ = laws(4, p); L7, _ = laws(7, p)
    for a in range(16):
        for b in range(a):
            for z in range(8): mx = max(mx, np.abs(L7[8*a+z]-L7[8*b+z]).sum()-np.abs(L4[a]-L4[b]).sum())
print('padding: max increase of the total variation distance %.1e' % mx); assert mx < 1e-12
# (f) Lemma 6 and the constants
for n in range(1, 60):
    for p in (.001, .01, .1, .3, .5, .8, 1.):
        for k in range(1, n+1):
            t = tail(n, p, k); assert t <= comb(n, k)*p**k*(1+1e-9) and comb(n, k) <= (exp(1)*n/k)**k*(1+1e-9)
            if p <= .5: assert t*(1+1e-9) >= comb(n, k)*p**k*exp(-2*n*p)
for k in range(1, 50):
    for C in (1, 2, 5, 100, 1e5):
        for d in (.4999, .3, .1, 1e-3, 1e-9):
            M = ceil(2*C*C*((k+2)*log(2)+log(1/d))); assert 2*M+8*log(2/d) <= 16*C*C*(k+1+log(1/d))
            assert 2**(k+1)*exp(-M/(2*C*C)) <= d/2*(1+1e-9)
print('Lemma 6, choice of M and size of T verified on grids')
