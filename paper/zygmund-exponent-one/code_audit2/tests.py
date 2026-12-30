# Curated by Paata Ivanisvili
# Tests for paper audit 2 of zygmund-exponent-one (version 1.1). Exact integers where possible.
import math, random
import numpy as np
from collections import Counter
# (1) Proposition 1.2, Step 2: R(Lambda)=1 for the first blocks (exact), growth of the blocks, interval claims
primes = [3, 5, 7, 11, 13, 17]
b = 1; Lam = []; ok = True
for p in primes:
    S = [2*p*k + (k*k % p) for k in range(p)]
    assert max(S) < 2*p*p
    D = 2*p*p*b; B = [2*D + b*s for s in S]
    ok &= all(2*D <= x < 3*D for x in B)
    Lam += B; b = 3*D + 1
cnt = Counter(x - y for x in Lam for y in Lam if x != y)
print('(1) blocks in [2D,3D):', ok, ' #Lambda =', len(Lam), ' max multiplicity of a nonzero difference =', max(cnt.values()))
# (2) Step 1: |J_p| bounds, (8.1) constant, monotonicity of |J_p|
J = lambda p: (p-1)/(2*math.pi*math.e**2*p*p)
P = [p for p in range(3, 2000) if all(p % q for q in range(2, int(p**.5)+1))]
print('(2)', all(1/(3*math.pi*math.e**2*p) <= J(p) <= 1/(2*math.pi*math.e**2*p) for p in P), all(J(P[i]) > J(P[i+1]) for i in range(len(P)-1)),
      'min of log(e^{2(p-1)}/(p|J_p|)) - 2p =', min(2*(p-1) - math.log(p*J(p)) - 2*p for p in P))
# vanishing moments: f_p small on J_p (floating point with exact null vector via high precision)
import mpmath as mp
mp.mp.dps = 120
for p in (5, 7, 11):
    S = [2*p*k + (k*k % p) for k in range(p)]
    # null vector of the Vandermonde system: c_l = 1/prod(l-l')
    c = [1/mp.fprod(mp.mpf(l-m) for m in S if m != l) for l in S]
    nr = mp.sqrt(sum(x*x for x in c)); c = [x/nr for x in c]
    r = max(abs(sum(cc*mp.expjpi(2*l*x) for cc, l in zip(c, S))) for x in [mp.mpf(J(p))/2*t/20 for t in range(21)])
    print('    p=%d: max|f_p| on J_p = %s, bound p^{1/2}e^{-(p-1)} = %s' % (p, mp.nstr(r, 5), mp.nstr(mp.sqrt(p)*mp.e**(-(p-1)), 5)))
# (3) Proposition 8.1(i): Chebyshev example, exact inequality |P(0)| >= e^{n rho/3}/2
bad = 0
for n in range(3, 400):
    for rho in (1e-4, 1e-3, .003, .01):
        d = (n-1)//2; tau = math.atanh(rho)
        if math.cosh(2*d*tau) < .5*math.exp(n*rho/3): bad += 1
print('(3) violations:', bad)
# (4) Proposition 8.1(ii): lacunary sum, measured density of {|p_N| >= s}, s = 2 sqrt(n log 5n)
rng = np.random.default_rng(1)
for n in (100, 200, 400):
    X = rng.random((200000, n)); 
    Z = np.abs(np.exp(2j*np.pi*X).sum(axis=1)); s = 2*math.sqrt(n*math.log(5*n))
    print('(4) n=%d: s=%.1f, P(|Z|>=s) (limit distribution, 2e5 samples) = %.1e, needed < %.1e, bound 4/(5n) = %.1e' % (n, s, (Z >= s).mean(), 1/n, 4/(5*n)))
# (5) Section 10: dimension factor 4*4^{2/q} <= 16 and terminal case for q > 2
qs = [2.0001, 2.5, 3, 4, 10, 100]
print('(5)', all(4*4**(2/q) <= 16 for q in qs), max(2**-15 + 2**(-15*(1-1/q)) for q in qs), '<= 1/2')
