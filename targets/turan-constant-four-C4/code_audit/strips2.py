# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Section 1, remarks (0): (a) the conjecture on 2-dense lists (lam_{j+2}-lam_j <= D => at most n-1
# zeros in closed strips of width 2 pi/D), tested on lists in (1/b)Z; (b) the example {0..N-1} u {M+1/2} with 3(N-1)/2 zeros.
import sys
import numpy as np
from strips import height

def climb(ex, b, rnd, steps):
    n = len(ex)
    lm = rnd.normal(size=n)*rnd.choice([0.3, 1.0, 2.0]); ph = rnd.uniform(0, 2*np.pi, size=n)
    f, _ = height(np.exp(lm+1j*ph), ex, b, n); sig = 0.5; fail = 0
    for _ in range(steps):
        lm2, ph2 = lm.copy(), ph.copy()
        if rnd.random() < 0.5:
            j = rnd.integers(n); lm2[j] += sig*rnd.normal(); ph2[j] += sig*rnd.normal()
        else:
            lm2 += .6*sig*rnd.normal(size=n); ph2 += .6*sig*rnd.normal(size=n)
        if np.ptp(lm2) > 14:      # larger quotients of coefficients give false roots in double precision
            continue
        g, _ = height(np.exp(lm2+1j*ph2), ex, b, n)
        if g < f:
            lm, ph, f = lm2, ph2, g; fail = 0; sig = min(1.0, sig*1.3)
        else:
            fail += 1
            if fail > 25: sig = max(1e-7, sig*.6); fail = 0
    return f

if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); rnd = np.random.default_rng(seed)
    if mode == 'dense':
        lists = int(sys.argv[3]); steps = int(sys.argv[4]); best = {}
        for t in range(lists):
            b = int(rnd.choice([5, 6, 7, 8, 10, 12])); n = int(rnd.integers(3, 9))
            g = [int(rnd.integers(1, b))]
            while len(g) < n-1:
                g.append(int(rnd.integers(1, b-g[-1]+1)))
            ex = [0]+list(np.cumsum(g)); ex = [int(v) for v in ex]
            f = min(climb(ex, b, rnd, steps) for _ in range(3))
            if f < best.get(n, (9e9,))[0]:
                best[n] = (f, b, ex)
        for n in sorted(best): print('2-dense lists: n=%d  min height/(2 pi) = %.5f  b=%d  list*b=%s' % (n, *best[n]))
    else:
        # (b): w-plane, P(w^2)+c w^{2M+1}, zeros of P(-y^2) at y_l; half planes <-> strips of width 2 pi
        for N in (3, 5, 7):
            top = 0; arg = None
            for t in range(4000):
                M = int(rnd.integers(0, N-1)); Y = np.exp(np.sort(rnd.normal(size=N-1))*rnd.choice([.2, .5, 1, 2]))
                P = np.real(np.poly(-Y))             # in w^2, degree N-1
                Q = np.zeros(2*(N-1)+1, dtype=complex); Q[::2] = P
                c = 10**rnd.uniform(-6, 0)*np.exp(1j*rnd.uniform(0, 2*np.pi)); Q[2*(N-1)-(2*M+1)] += c*np.max(np.abs(P))
                r = np.roots(Q); a = np.sort(np.mod(np.angle(r), 2*np.pi)); a2 = np.concatenate([a, a+2*np.pi])
                m = max(np.searchsorted(a2, a[i]+np.pi*(1-1e-9), side='right')-i for i in range(len(a)))
                if m > top: top = m; arg = (M, c)
            print('N=%d, n=%d frequencies {0..N-1} u {M+1/2}: max zeros found in a strip of width 2 pi: %d; n-1=%d, 3(N-1)/2=%g  (M=%d)' % (N, N+1, top, N, 1.5*(N-1), arg[0]))
