# Curated by Paata Ivanisvili
# theta -> v_{q + e^{i theta} r w^d}(0): deviation from its mean over theta; is it <= pi/2 ?  (term singled out: top, lowest, middle)
import sys, time
import numpy as np

def v0(d, c, D):
    co = np.zeros(D + 1, complex); co[d] = c
    r = np.roots(co[::-1]); b = np.abs(r)
    r = np.where(b < 1, 1 / np.conj(r), r)
    return np.angle(1 - 1 / r).sum()

def dev(d, c, j, M=48):
    D = d[-1]
    th = 2 * np.pi * (np.arange(M) + 0.37) / M
    vals = np.empty(M)
    for i, t in enumerate(th):
        cc = c.copy(); cc[j] = abs(c[j]) * np.exp(1j * t)
        vals[i] = v0(d, cc, D)
    m = vals.mean()
    return np.abs(vals - m).max() / np.pi, m / np.pi

if __name__ == '__main__':
    rng = np.random.default_rng(2)
    for n, D in ((2, 1), (3, 3), (3, 9), (4, 8), (5, 10)):
        res = {}
        t0 = time.time(); k = 0
        while time.time() - t0 < 24:
            d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
            c = np.exp(rng.normal(size=n) * rng.choice([0.2, 0.7]) + 2j * np.pi * rng.random(n))
            for name, j in (('top', n - 1), ('lowest', 0), ('middle', n // 2)):
                a, m = dev(d, c, j)
                if a > res.get(name, (0,))[0]:
                    res[name] = (round(float(a), 4), round(float(m), 3), d.tolist())
            k += 1
        print('n', n, 'D', D, 'tests', k, 'max deviation/pi (claim <= 0.5):', res); sys.stdout.flush()
