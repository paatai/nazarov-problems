"""Theorem E: exact structure of the coincidences at the direction e_0, and the equation for z_q.

(1) For all words u in {1,2}^n with rotation number 0 the projected translation <b_u,e_0> is computed with 60 digits;
    sum_classes mult^q is compared with
      LOW:    only the blocks 12 and 21 at level 0 identified (this is what the bound of Theorem E uses):
              generating function 1/(1-g_q(x)), g_q(x) = 2^q x^2 + sum_{k>=2} 2 Cat(k-1) x^(2k);
      MIRROR: every first-return word identified with its mirror word (1<->2), as follows from the reflection symmetry:
              generating function 1/(1-h_q(x)), h_q(x) = 2^q sum_{k>=1} Cat(k-1) x^(2k); number of classes Cat(n/2).
(2) z_q from the equation of the statement and from the root of g_q(x) = 1 (z = 2x * 2^{...} normalisation below).
"""
from mpmath import mp, mpf, cos, sin, sqrt, log, findroot
from math import comb
from itertools import product
from collections import Counter
mp.dps = 60

def cat(k): return comb(2*k, k)//(k+1)

def run(lam, gam, t, nmax):
    lam, gam = mpf(lam), mpf(gam)
    tx, ty = mpf(t[0]), mpf(t[1])
    rot = lambda k, x, y: (cos(k*gam)*x-sin(k*gam)*y, sin(k*gam)*x+cos(k*gam)*y)
    a = rot(1, tx, ty)
    d = (lam*a[0]-tx, lam*a[1]-ty)                       # (lam R_gam - 1) t
    nd = sqrt(d[0]**2+d[1]**2)
    e0 = (-d[1]/nd, d[0]/nd)
    # table <R_{k gam} t, e0>
    T = {k: sum(p*q for p, q in zip(rot(k, tx, ty), e0)) for k in range(-nmax, nmax+1)}
    print("lam=%s gam=%s t=%s" % (mp.nstr(lam, 5), mp.nstr(gam, 8), t))
    for n in range(2, nmax+1, 2):
        # depth-first over words, keep (position, S, projected b)
        states = [(0, mpf(0))]
        for i in range(n):
            new = []
            li = lam**i
            for S, b in states:
                if abs(S+1) <= n-i-1: new.append((S+1, b))                 # letter 1: rotation +gam, translation 0
                if abs(S-1) <= n-i-1: new.append((S-1, b+li*T[S]))         # letter 2: rotation -gam, translation t
            states = new
        vals = sorted(b for S, b in states)
        assert len(vals) == comb(n, n//2)
        mult = []; cur = 1; mingap = None
        for x, y in zip(vals, vals[1:]):
            if y-x < mpf(10)**(-45): cur += 1
            else:
                mult.append(cur); cur = 1
                if mingap is None or y-x < mingap: mingap = y-x
        mult.append(cur)
        res = []
        for q in (2, 3, 4):
            # A_n = sum_{k} g_k A_{n-2k}
            A = [1]
            for m in range(1, n//2+1):
                A.append(2**q*A[m-1]+sum(2*cat(k-1)*A[m-k] for k in range(2, m+1)))
            H = [1]
            for m in range(1, n//2+1):
                H.append(sum(2**q*cat(k-1)*H[m-k] for k in range(1, m+1)))
            res.append((sum(c**q for c in mult), A[n//2], H[n//2]))
        print("  n=%2d words with S_n=0: %5d, classes %4d (Cat=%4d), (computed, LOW, MIRROR) for q=2,3,4: %s, computed>=LOW: %s, computed=MIRROR: %s"
              % (n, len(vals), len(mult), cat(n//2), res, all(a >= b for a, b, c in res), all(a == c for a, b, c in res)))

run('0.25', '1.0', ('1', '0'), 12)
run('0.3', '0.7', ('0.4', '-1.1'), 12)

print("z_q: root of 1-sqrt(1-z^2)+(2^q-2)z^2/4 = 1, and 2x with g_q(x)=1 for the weights 2^{-q} per letter")
for q in [mpf('1.01'), mpf('1.5'), mpf(2), mpf(3), mpf(5), mpf(20)]:
    G = lambda z: 1-sqrt(1-z*z)+(2**q-2)*z*z/4-1
    lo, hi = mpf(0), mpf(1)
    for _ in range(180):
        m = (lo+hi)/2
        if G(m) < 0: lo = m
        else: hi = m
    z = lo
    x = z/2                                                # sum over primitive words 2*Cat(k-1) x^(2k), merged block 2^q x^2
    chk = 2**q*x**2+(1-sqrt(1-4*x*x))-2*x*x
    print("  q=%-5s z_q=%s  check=%s   drop*log(1/lam) = %s,  s-bound for lam=1/4: %s" % (mp.nstr(q, 4), mp.nstr(z, 12), mp.nstr(chk, 12), mp.nstr(log(1/z)/(q-1), 8), mp.nstr(mpf(1)/2-log(1/z)/((q-1)*log(4)), 8)))
print("  closed form for q=2: z^2 = 2 sqrt2 - 2 ->", mp.nstr(sqrt(2*sqrt(2)-2), 12))
print("mirror version: z~_q = 2^(1-q) sqrt(2^q-1), bound log(2^q-1)/(2(q-1)log(1/lam)); for lam=1/4:")
for q in [mpf('1.01'), mpf('1.5'), mpf(2), mpf(3), mpf(5), mpf(20)]:
    zt = 2**(1-q)*sqrt(2**q-1)
    print("  q=%-5s z~_q=%s check 2^(q-1)(1-sqrt(1-z^2))=%s  bound %s" % (mp.nstr(q, 4), mp.nstr(zt, 12), mp.nstr(2**(q-1)*(1-sqrt(1-zt**2)), 12), mp.nstr(log(2**q-1)/(2*(q-1)*log(4)), 8)))
