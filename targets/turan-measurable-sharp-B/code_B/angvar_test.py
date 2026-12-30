# Curated by Paata Ivanisvili
# Refined form of (H1'):  |v_p(0)| <= (1/2) sum_j |arg(c_{j+1}/c_j)|  (angular variation of the coefficient sequence, args in (-pi,pi]).
# It implies |v_p(0)| <= pi (n-1)/2.  Random tests + hill climbing on the quotient.
import sys, time
import numpy as np
from borel_test import vp0

def av(c):
    return 0.5 * np.abs(np.angle(c[1:] / c[:-1])).sum()

if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    for n, D in ((2, 1), (3, 3), (3, 12), (4, 9), (5, 12), (6, 15)):
        t0 = time.time(); k = 0; best = (0,); 
        while time.time() - t0 < 14:
            d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
            c = np.exp(rng.normal(size=n) * rng.choice([0.3, 1.2]) + 1j * np.cumsum(rng.uniform(-1, 1, n) * rng.choice([0.3, 1.5, np.pi])))
            f = lambda c: abs(vp0(d, c)) / max(av(c), 1e-9)
            cur = f(c); st = 0.4
            for it in range(40):
                c2 = c * np.exp(st * (rng.normal(size=n) + 1j * rng.normal(size=n)))
                if av(c2) < 0.02:
                    continue
                v = f(c2)
                if v > cur:
                    c, cur = c2, v
                else:
                    st *= 0.93
            k += 1
            if cur > best[0]:
                best = (cur, d.tolist(), np.round(np.abs(c) / abs(c[0]), 3).tolist(), np.round(np.angle(c / c[0]), 3).tolist())
        print('n', n, 'D', D, 'runs', k, 'max |v|/((1/2) ang.var.) =', best); sys.stdout.flush()
