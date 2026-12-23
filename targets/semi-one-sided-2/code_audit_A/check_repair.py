# Curated by Paata Ivanisvili
# Hostile audit A, target semi-one-sided-2 (N134): checks for the auditor's repair (Theorem R: |F|>=1/2 included).
# (1) the averaging identity
#       avg_{t in (1/D_j)Z/Z} |e(-k_j t)-1|^2 |F n (F-t)| = 2u_j - 2 sum_{nu = k_j mod D_j}|c_nu|^2 >= 2u_j-2(u_{j-1}-u_j),
#     u_j = sum_{D_j | nu}|c_nu|^2, D_j = gcd(k_{j+1},...,k_n), D_0=gcd(all);
# (2) the number of bad indices (u_{j-1}-u_j > phi^2/2) is < 2(1-phi)/phi;
# (3) for good j there is t in (1/D_j)Z with |e(-k_j t)-1|^2 >= phi and |F n (F-t)| >= phi^2/4;
# (4) the extremal |c_0| for |F|=1/2 and lacunary heads, F a comb that makes one index bad, against 4 n^{1/4} rho^{1/64}
#     and against the trend rho^{1/2} log(1/rho);
# (5) size of (G)-sets: n <= 1+Omega(k_n) <= 1+log2(k_n); share of random heads with (G).
# Discrete circle Z/M with M a multiple of all D_j: everything in (1)-(3) is exact there.
import numpy as np
from math import gcd
from functools import reduce
import itertools, sys
sys.path.insert(0, '.')
rng = np.random.default_rng(11)

def Dlist(ks):
    n = len(ks)
    return [reduce(gcd, ks[j:]) for j in range(0, n)]          # D_0,...,D_{n-1}=k_n

def test(ks, F):
    M = len(F); phi = F.mean(); c = np.fft.fft(F.astype(float))/M; p = np.abs(c)**2
    D = Dlist(ks); n = len(ks)
    nu = np.arange(M)
    u = [p[nu % d == 0].sum() for d in D]                      # M is a multiple of every d, so residues mod d make sense
    A = np.real(np.fft.ifft(p))*M                               # A[s]=|F n (F-s/M)|
    bad = 0; maxerr = 0
    for j in range(1, n):                                       # index j=1..n-1, k_j=ks[j-1]
        d, k = D[j], ks[j-1]
        s = (M//d)*np.arange(d); w = np.abs(np.exp(-2j*np.pi*k*s/M)-1)**2
        avg = (w*A[s]).mean()
        rhs = 2*u[j]-2*p[(nu-k) % d == 0].sum()
        maxerr = max(maxerr, abs(avg-rhs))
        assert avg >= 2*u[j]-2*(u[j-1]-u[j])-1e-9
        if u[j-1]-u[j] > phi**2/2: bad += 1
        else:
            assert avg >= phi**2-1e-9
            i = np.argmax(w*A[s]); assert w[i] >= phi-1e-9 and A[s][i] >= phi**2/4-1e-9
    assert bad == 0 or bad < 2*(1-phi)/phi
    return bad, maxerr

heads = [[2**j for j in range(0, 9)], [2**j for j in range(1, 10)], [3, 10, 28, 72, 16*11], [1, 3, 9, 27], [6, 10, 15], [2, 6, 12, 24, 72], [1, 2, 6, 24, 120]]
mx = 0; cnt = {}
for ks in heads:
    L = reduce(lambda a, b: a*b//gcd(a, b), Dlist(ks)); M = L*max(1, 2048//L)
    for trial in range(300):
        phi = rng.choice([.5, .55, .6, .75, .9, .3, .2])
        kind = rng.integers(4)
        if kind == 0: F = rng.random(M) < phi
        elif kind == 1:
            q = 2**rng.integers(0, 9); F = np.cos(2*np.pi*(q*np.arange(M)/M+rng.random())) > np.cos(np.pi*phi)
        elif kind == 2:
            q = int(rng.integers(1, 60)); F = np.repeat(rng.random(q) < phi, int(np.ceil(M/q)))[:M]
        else:
            q = 2**rng.integers(1, 9); F = (np.cos(2*np.pi*q*np.arange(M)/M+.1) > 0) ^ (rng.random(M) < .1)
        if F.sum() == 0: continue
        b, e = test(ks, F); mx = max(mx, e)
        if F.mean() >= .5: cnt[b] = cnt.get(b, 0)+1
print('(1)-(3) checked; largest error in the averaging identity %.1e' % mx, '; number of bad indices for |F|>=1/2:', cnt)

import check_thms123_lib as lib
print('(4) |F|=1/2, F={cos 2 pi 2^i x>0}, head 2^1..2^n; sup|c_0| over the span (tail 60)')
for n in (3, 6, 8):
    ks = [2**j for j in range(1, n+1)]
    for i in (0, 1, 2, 4, n):
        M = 4096; F = np.cos(2*np.pi*(2**i)*(np.arange(M)+.5)/M) > 0
        row = []
        for rho in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
            v = lib.sup_c0(ks, F, rho, 60)[0]; assert v <= 4*n**.25*rho**(1/64)
            row.append('%.2e (/rho^.5 = %.2f)' % (v, v/rho**.5))
        print('  n=%d i=%d:' % (n, i), ', '.join(row))

def G(ks): return all(ks[j] % reduce(gcd, ks[j+1:]) != 0 for j in range(len(ks)-1))
def Omega(n):
    c = 0; p = 2
    while n > 1:
        while n % p == 0: n //= p; c += 1
        p += 1
    return c
best = {}
for X in (8, 12, 16, 20):
    m = 0
    for r in range(1, 7):
        for ks in itertools.combinations(range(1, X+1), r):
            if G(list(ks)): m = max(m, r); assert r <= 1+Omega(ks[-1])
    best[X] = m
print('(5) largest (G)-set in [1,X]:', best)
for n in range(2, 8):
    N = 200000 if n < 6 else 1000000
    s = np.sort(rng.integers(1, 10**6, size=(N, n)), axis=1)
    g = s[:, -1].copy(); ok = np.ones(N, bool)
    for j in range(n-2, -1, -1):
        ok &= (s[:, j] % g != 0); g = np.gcd(g, s[:, j])
    print('    share of random %d-element heads in [1,10^6] with (G): %.2e' % (n, ok.mean()))
