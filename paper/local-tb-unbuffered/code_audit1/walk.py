# Curated by Paata Ivanisvili
# Paper audit 1, test 1 (own code): the random walk of Section 3, exact recursion over all coin tosses.
# psi(j,n,g,A) = E(|g_end|^s + |A_end|^s) if the walk is at the node (j,n), written in coordinates with a = 0, sigma = 1 (W = delta).
# Printed: nu from (3.10); the maximum of the expectation over ALL reachable states (every position in a run) and A_0 in [-1,1] (convexity: only
# the extreme values of A at the next node matter); the probability of |W_end| <= 1; the same expectation if the pair is replaced by g = 1 (no martingale).
import sys
sys.setrecursionlimit(10000)
def nu_of(s):
    nu = 3
    while True:
        m = 2.0**-nu
        if 2**(s-1)*m+2**(2*s)*m**(2-s)+2*m*m+2**(2*s+1)*m**(3-s) <= .5: return nu
        nu += 1
def run(s, Nmax):
    nu = nu_of(s); mu = 2.0**-nu; r = 4/mu
    print('s = %.2f: nu = %d, mu = 2^-%d' % (s, nu, nu))
    for N in range(1, Nmax+1):
        dl = lambda j, n: 2.0**(N-n)*r**-j
        def psi(j, n, g, A):
            d = dl(j, n)
            if d <= 1: return abs(g)**s+abs(A)**s
            gm = A/d; gp = (g-(1-mu)*gm)/mu
            t = (1-mu)*psi(j+1, n+1, gm, A+gm*(dl(j+1, n+1)-d))
            if j >= 1: return t+mu*psi(j-1, n+1, gp, A+gp*(dl(j-1, n+1)-d))
            return t+mu*psi(0, n+1, gp, -A+gp*dl(0, n+1))                 # exit: new base, reflected coordinates
        best = (0, None)
        reach = {(0, 0)}; front = {(0, 0)}
        while front:
            new = set()
            for j, n in front:
                if dl(j, n) > 1: new |= {(j+1, n+1), (max(j-1, 0), n+1)}
            front = new-reach; reach |= new
        for j, n in reach:
            d = dl(j, n); xs = [d]                                         # positions x = sigma (W - a) at which the run can start
            if j == 0: xs += [0.0]
            if j == 0 and n >= 1 and (1, n-1) in reach: xs += [dl(1, n-1)]
            if j >= 1 and (j-1, n-1) in reach: xs += [dl(j-1, n-1)]
            if (j+1, n-1) in reach: xs += [dl(j+1, n-1)]
            for x in (min(xs), max(xs)):
                for A0 in (-1.0, 1.0):
                    v = psi(j, n, 1.0, A0+d-x)
                    if v > best[0]: best = (v, (j, n, round(x, 4), A0))
        def prob(j, n, W, a, sg):                                          # P(|W_end| <= 1) from X_0
            d = dl(j, n); W = a+sg*d
            if d <= 1: return float(abs(W) <= 1)
            t = (1-mu)*prob(j+1, n+1, W, a, sg)
            return t+mu*(prob(j-1, n+1, W, a, sg) if j >= 1 else prob(0, n+1, W, W, -sg))
        def naive(j, n, A):                                                # g = 1 on all paths
            d = dl(j, n)
            if d <= 1: return 1+abs(A)**s
            t = (1-mu)*naive(j+1, n+1, A+dl(j+1, n+1)-d)
            return t+mu*(naive(j-1, n+1, A+dl(j-1, n+1)-d) if j >= 1 else naive(0, n+1, -A+dl(0, n+1)))
        print('   N = %2d, L = %5d: max E(|g|^s+|A|^s) = %8.3f at (j,n,x,A_0) = %s ; from the first node with A = 0: %7.3f (with g = 1: %.1e) ; P(|W_end| <= 1) = %.5f >= %.5f'
              % (N, 2**N, best[0], best[1], psi(0, 0, 1.0, 0.0), naive(0, 0, 0.0), prob(0, 0, 0, 0, 1), 1-mu-2*mu*mu))
for s, Nm in ((1.1, 13), (1.2, 13), (4/3-.01, 13)): run(s, Nm)
