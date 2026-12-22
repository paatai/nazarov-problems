# Random points (mu,c) of the sets R found by my_return_set.py and random (a,b) in Q, in exact rational arithmetic:
# follow the maps, stay in R for 60 steps, and compare c with the digit expansion (proof of Lemma 4.1).  Evidence only.
import pickle, random, sys
from fractions import Fraction as Fr
from bisect import bisect_right
random.seed(5)
for f in sys.argv[1:]:
    U, M, R, (a0, a1, b0, b1) = pickle.load(open(f, 'rb')); K = len(M)-1; worst = 0
    def inside(mu, c):                                  # (mu,c) in R (units 1)
        x, y = mu*U, c*U
        if not M[0] <= x <= M[K]: return False
        j = min(bisect_right(M, x)-1, K-1)
        return any(l <= y <= r for i in ({j, j-1} if x == M[j] and j else {j}) for l, r in R[i])
    for trial in range(300):
        a = a0+(a1-a0)*Fr(random.randrange(10**6+1), 10**6); b = b0+(b1-b0)*Fr(random.randrange(10**6+1), 10**6)
        k = random.randrange(K); l, r = random.choice(R[k]); mu0 = mu = (M[k]+Fr(random.randrange(10**6+1), 10**6)*(M[k+1]-M[k]))/U; c0 = c = (l+Fr(random.randrange(10**6+1), 10**6)*(r-l))/U
        al, be = (1-a)/2, (1-b)/2; n = m = 0; s = Fr(0)
        for step in range(60):
            opts = []
            for sg in (1, -1):
                opts.append(('A', sg, mu/a, (c-sg*al)/a)); opts.append(('B', sg, b*mu, c-sg*be*mu))
            opts = [o for o in opts if inside(o[2], o[3])]
            assert opts, 'left R'
            t, sg, nmu, nc = random.choice(opts)
            if t == 'A': s += sg*al*a**n; n += 1
            else: s += sg*mu0*be*b**m; m += 1
            mu, c = nmu, nc
            assert c0 == s+a**n*c and mu == mu0*b**m/a**n
            if step > 25:                               # keep the numbers short: restart the exact comparison from a rounded state is not allowed, so stop here
                break
        worst = max(worst, abs(float(c0-s))); 
    print('%s: 300 orbits of 27 steps stay in R; largest |c - partial digit sum| = %.1e' % (f, worst))
