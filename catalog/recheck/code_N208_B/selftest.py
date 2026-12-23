import mpmath as mp, sys
mp.mp.dps = 40
from mpmath import mpf
bad = 0; n = 0; wid = {}
for line in open('selftest.out'):
    f = line.split()
    if f[0] == 'C':
        v = {'ln2': mp.log(2), 'sq2': mp.sqrt(2), 'pi': mp.pi, 'isp': 1/mp.sqrt(2*mp.pi)}[f[1]]
        lo, hi = float(f[2]), float(f[3]); key = f[1]
    else:
        x = mpf(float(f[1])); lo, hi = float(f[2]), float(f[3]); key = f[0]
        if key == 'L': v = mp.log(x)
        elif key == 'E': v = mp.exp(x)
        elif key == 'P': v = mp.erfc(-x/mp.sqrt(2))/2
        elif key == 'Q':
            # check by the defining equation: Phi(lo) <= q <= Phi(hi)
            ok = mp.erfc(-mpf(lo)/mp.sqrt(2))/2 <= x <= mp.erfc(-mpf(hi)/mp.sqrt(2))/2
            n += 1; bad += (not ok); wid[key] = max(wid.get(key, 0), hi-lo); continue
    ok = mpf(lo) <= v <= mpf(hi); n += 1; bad += (not ok)
    rel = (hi-lo)/max(abs(float(v)), 1e-300) if key != 'L' else hi-lo
    wid[key] = max(wid.get(key, 0), rel)
print("points", n, "violations", bad, "max widths (relative; absolute for L,Q)", wid)
