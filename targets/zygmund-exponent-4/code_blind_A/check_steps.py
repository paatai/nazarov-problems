# Theorem 1, Sections 4.1-4.3: geometry of the heavy and light steps, tested with exact integer arithmetic.
# Unit of length: d_L = 2^60 units; all scales, positions and steps are integers.
import random
from fractions import Fraction as Fr
random.seed(2)
U = 2**60


class Dust:
    def __init__(self, Q, rho, M, inv, mode, seed):
        self.L = len(rho)
        self.d = [0]*(self.L+2)
        self.d[self.L] = U
        for j in range(self.L-1, 0, -1):
            self.d[j] = self.d[j+1]*Q[j-1]
        self.Q = [None]+list(Q)
        self.rho = [None]+[Fr(r) for r in rho]
        self.len = [0]+[int(self.rho[j]*self.d[j]) for j in range(1, self.L+1)]
        self.P = inv*self.d[1]
        self.I = M*self.d[1]
        self.mode, self.seed = mode, seed
        self.cache = {}

    def hole(self, j, k):
        """closed hole of scale j in cell k (k any integer; periodic), or None"""
        per = self.P//self.d[j]
        k0 = k % per
        if k0*self.d[j] >= self.I:
            return None
        key = (j, k0)
        if key not in self.cache:
            r = self.len[j]
            free = self.d[j]-r
            rnd = random.Random(hash((self.seed, j, k0)))
            if self.mode == 'random':
                p = rnd.randrange(free+1)
            elif self.mode == 'left':
                p = 0
            elif self.mode == 'pairs':          # neighbouring holes touch in pairs
                p = free if k0 % 2 == 0 else 0
            else:                               # 'mixed'
                p = rnd.choice([0, free, rnd.randrange(free+1)])
            self.cache[key] = p
            if len(self.cache) > 10**6:
                self.cache.clear()
                self.cache[key] = p
        p = self.cache[key]
        a = k*self.d[j]+p
        return a, a+self.len[j]

    def dist0(self, x):
        """distance to the closure of the complement of I"""
        if self.I == self.P:
            return None
        y = x % self.P
        return 0 if y >= self.I or y == 0 else min(y, self.I-y)

    def near(self, x, i, e):
        """x lies in H^e for some hole of scale <= i (scale 0 = complement of I)"""
        z = self.dist0(x)
        if z is not None and z <= e:
            return True
        for j in range(1, i+1):
            k = x//self.d[j]
            y = x-k*self.d[j]
            for kk in (k-1, k, k+1):
                if kk < k and y > e or kk > k and self.d[j]-y > e:
                    continue
                h = self.hole(j, kk)
                if h and h[0]-e <= x <= h[1]+e:
                    return True
        return False

    def measure(self, i, e):
        """measure of E_i(e) in one period (only for moderately many holes)"""
        iv = [] if self.I == self.P else [(self.I-e, self.P+e)]
        for j in range(1, i+1):
            for k in range(self.I//self.d[j]):
                h = self.hole(j, k)
                iv.append((h[0]-e, h[1]+e))
        cut = []
        for a, b in iv:
            if b-a >= self.P:
                return 0
            a0 = a % self.P
            b0 = a0+(b-a)
            cut += [(a0, b0)] if b0 <= self.P else [(a0, self.P), (0, b0-self.P)]
        cut.sort()
        tot, end = 0, 0
        for a, b in cut:
            if b > end:
                tot += b-max(a, end)
                end = b
        return self.P-tot


def heavy(D, R, samples):
    """heavy steps L -> L-1 -> ... -> 0 (all constants of Section 4.2; the test rho'_i > theta is not needed for the geometry)"""
    mu = D.measure(D.L, 0)
    A = Fr(D.I, mu)
    ok_hyp = 4*D.d[1] <= mu and all(D.Q[j] >= 8*A for j in range(1, D.L))
    e = 0
    out = []
    for i in range(D.L, 0, -1):
        mi = D.measure(i, e)
        n = int(Fr(8*R*D.P, mi))
        t = int(Fr(D.d[i])/(64*A*n))
        s = n*t
        ell = int(D.rho[i]*D.d[i])+2*e
        enew = e+2*ell+2*s
        assert enew*6 <= D.d[i], "(4.1)"
        assert Fr(mi, mu) >= Fr(15, 16), "(b)"
        N, w = 2*ell//t+2, 2*ell//t+2+n
        big = far = cnt = tries = 0
        while cnt < samples and tries < 60*samples:
            tries += 1
            k = random.randrange(D.I//D.d[i])
            h = D.hole(i, k)
            x = random.randrange(h[0]-e, h[1]+e+1)
            if D.near(x, i-1, enew):
                continue
            cnt += 1
            G, stack = {0}, [0]
            while stack:
                l = stack.pop()
                for m in range(l-n, l+n+1):
                    if m not in G and D.near(x+m*t, i, e):
                        G.add(m)
                        stack.append(m)
                assert len(G) <= N, "cluster too large"
            big = max(big, len(G))
            far = max(far, max(abs(l) for l in G))
        assert far <= w
        out.append((i, n, cnt, big, N, far, w))
        e = enew
    return ok_hyp, float(A), out


print("HEAVY STEPS: (scale i, n_i, points tested, largest cluster, N, largest |l|, w)")
for Q, rho, M, inv, R in [([16, 16], [Fr(1, 64)]*3, 8, 8, 1), ([16, 16], [Fr(1, 64)]*3, 6, 9, 2),
                          ([9, 9, 9], [Fr(1, 64), Fr(1, 200), Fr(1, 100), Fr(1, 64)], 5, 5, 1),
                          ([12, 40], [Fr(1, 1000), Fr(1, 64), Fr(1, 64)], 7, 20, 1)]:
    for mode in ('random', 'left', 'pairs', 'mixed'):
        D = Dust(Q, rho, M, inv, mode, 5)
        hyp, A, out = heavy(D, R, 14)
        print(" Q=%s M=%d/%d R=%d %-6s hypotheses %s A=%.3f " % (Q, M, inv, R, mode, hyp, A)+" ".join(str(o) for o in out))


def light(D, R, e, i, h, points, steps):
    """light step i -> h with random t: largest observed probability that a point of the block is not isolated"""
    mass = sum(D.rho[1:], Fr(0))
    A = 1/(1-mass)                       # upper bound for |I|/mu
    n = int(Fr(8*R*D.P)*A/D.I)+1
    T = D.d[h+1]//(16*n)
    rp = [D.rho[j]+Fr(2*e, D.d[j]) for j in range(h+1, i+1)]
    eta = sum(rp)
    eh = e+n*T
    worst = Fr(0)
    done = 0
    while done < points:
        j = random.randrange(h+1, i+1)
        k = random.randrange(D.I//D.d[j])
        H = D.hole(j, k)
        x = random.randrange(H[0]-e, H[1]+e+1)
        if D.near(x, h, eh):
            continue
        done += 1
        bad = 0
        for _ in range(steps):
            t = random.randrange(T//2, T+1)
            if any(D.near(x+l*t, i, e) for l in range(1, n+1)) or any(D.near(x-l*t, i, e) for l in range(1, n+1)):
                bad += 1
        worst = max(worst, Fr(bad, steps))
    return n, float(eta), float(worst), float(588*n*eta), float(worst)/float(n*eta)


print("LIGHT STEPS: n, eta, largest observed P(not isolated), bound 588 n eta, observed/(n eta)")
for Q, rho, M, inv in [([1000, 1000, 1000], [Fr(1, 4000)]*4, 8, 8), ([10**6]*3, [Fr(1, 10**5)]*4, 8, 16),
                       ([200, 3000, 50], [Fr(1, 9000), Fr(1, 5000), Fr(1, 20000), Fr(1, 3000)], 30, 40)]:
    for mode in ('random', 'mixed'):
        D = Dust(Q, rho, M, inv, mode, 9)
        for (i, h, e) in [(4, 0, 0), (4, 2, 0), (3, 1, D.d[4]//6)]:
            print(" Q=%s %-6s i=%d h=%d: n=%d eta=%.2e P=%.3f bound=%.2f ratio=%.2f" % ((Q, mode, i, h)+light(D, 1, e, i, h, 16, 60)))

# one interval K at distance D from x, |K| < T/2: sum over l of P(x+lt in K), t uniform in [T/2,T], in units of |K|/T
worst = 0
for K in (0.001, 0.01, 0.1, 0.3, 0.49):
    for step in range(0, 4001):
        dd = step*0.005
        S = sum(max(0.0, min(1.0, (dd+K)/l)-max(0.5, dd/l))*2 for l in range(1, 45))
        worst = max(worst, S/K)
print("ONE INTERVAL: max over D of sum_l P(x+lt in K)*T/|K| = %.3f (bound 6)" % worst)
