# Curated by Paata Ivanisvili
# Tests of S1 (sign of real determinants on (-pi,pi), D=1) and S4 (determinant inequality, roots in omega).
import random
from mpmath import mp, mpf, mpc, matrix, det, exp, pi, cos, sin, tan, polyroots
mp.dps = 60
random.seed(12904)

def real_basis(lams):
    fs = []
    for l in lams:
        if abs(l) < mpf(10)**-40: fs.append(lambda x: mpf(1))
        elif l > 0:
            fs.append(lambda x, l=l: cos(l*x)); fs.append(lambda x, l=l: sin(l*x))
    return fs

def test_S1(trials):
    bad = 0
    for _ in range(trials):
        N = random.randint(1, 4); half = random.randint(0, 2); zero = random.randint(0, 1)
        if half + zero == 0: continue
        kap = sorted(random.uniform(0.01, 0.499) for _ in range(half))
        K = [mpf(x) for x in kap] + [-mpf(x) for x in kap] + ([mpf(0)] if zero else [])
        L = [k + mpf(2*j - N + 1)/2 for k in K for j in range(N)]
        fs = real_basis(L); n = len(L)
        assert len(fs) == n
        s = set()
        for t in range(25):
            w = random.choice([1, 0.999, 0.7, 0.2])
            xs = sorted(mpf(random.uniform(-1, 1))*pi*mpf(w) for _ in range(n))
            if t % 3 == 0:   # clusters near both ends: the worst case for conjugate points
                m = random.randint(0, n)
                xs = sorted([-pi*mpf('0.9999')*(1 - mpf(random.random())/50) for _ in range(m)] +
                            [pi*mpf('0.9999')*(1 - mpf(random.random())/50) for _ in range(n-m)])
            d = det(matrix([[f(x) for f in fs] for x in xs]))
            v = mpf(1)
            for i in range(n):
                for j in range(i): v *= (xs[i]-xs[j])
            s.add(1 if d/v > 0 else -1)
        if len(s) != 1: bad += 1; print('S1 sign change', K, N)
    print('S1: trials', trials, 'bad', bad)

def test_S4(trials):
    bad = 0; worst = mpf(10)**9; badroots = 0
    for _ in range(trials):
        n = random.randint(2, 7); eps = mpf(random.uniform(0.02, 0.98)); start = random.randint(0, 1)
        full = sorted([mpf(j) for j in range(8)] + [j+eps for j in range(8)])
        L = full[start:start+n]
        spread = random.choice([0.3, 1, 3, 8])
        s = [mpf(random.uniform(-spread, spread)) for _ in range(n)]
        tau = [random.randint(0, 1) for _ in range(n)]
        d1 = abs(det(matrix([[exp(l*(s[i] + 2j*pi*tau[i])) for l in L] for i in range(n)])))
        d0 = abs(det(matrix([[exp(l*s[i]) for l in L] for i in range(n)])))
        r = d1/d0; worst = min(worst, r)
        if r < 1 - mpf(10)**-20: bad += 1; print('S4 violated', L, s, tau, r)
        # roots in omega: rows with tau=1 get omega in the columns of Z+eps
        isB = [abs(l - round(float(l))) > 1e-9 for l in L]
        def F(w): return det(matrix([[exp(l*s[i])*(w if (isB[j] and tau[i]) else 1) for j, l in enumerate(L)] for i in range(n)]))
        deg = sum(isB); pts = [mpf(k+1) for k in range(deg+1)]
        V = matrix([[p**k for k in range(deg+1)] for p in pts]); c = mp.lu_solve(V, matrix([F(p) for p in pts]))
        m = max(abs(x) for x in c); c = [x/m for x in c]
        while c and abs(c[-1]) < mpf(10)**-35: c.pop()
        if len(c) > 1:
            for z in polyroots(c[::-1], maxsteps=500, extraprec=400):
                if abs(z.imag) > 1e-8*(1+abs(z)) or z.real < -1e-8: badroots += 1; print('root', z, L, s, tau)
    print('S4: trials', trials, 'bad', bad, 'min ratio', mp.nstr(worst, 12), 'bad roots', badroots)

test_S1(150)
test_S4(500)
