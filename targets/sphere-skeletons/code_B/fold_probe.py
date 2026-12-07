import numpy as np
from scan_chamber import analyse_c
rng = np.random.default_rng(1)
def M_of(s, th, ph):
    A, out = analyse_c(s, th, ph, rng, zero_graph=False)
    return sum(r['kind'] == 'max' for r in out)
for (s, ph, lo, hi) in [(0.3, 30, 0.5, 27.5), (0.3, 30, 80.5, 60), (0.3, 10, 0.5, 40), (0.3, 50, 0.5, 40), (0.5, 30, 0.5, 30)]:
    lo, hi = np.radians(lo), np.radians(hi)
    Mlo = M_of(s, lo, np.radians(ph)); Mhi = M_of(s, hi, np.radians(ph))
    if Mlo == Mhi:
        print('no change', s, ph); continue
    for it in range(40):
        mid = (lo + hi) / 2
        if M_of(s, mid, np.radians(ph)) == Mlo: lo = mid
        else: hi = mid
    th2 = lo if Mlo == 2 else hi
    for eps in (1e-3, 1e-5, 1e-7):
        th = th2 + (eps if Mlo == 1 else -eps) * 0  # placeholder
    # sample just inside the M=2 side at several distances
    for d in (1e-2, 1e-3, 1e-4, 1e-6):
        th = th2 - d if Mlo == 2 and th2 > lo - 1 else th2
        th = (lo - d) if Mlo == 2 else (hi + d)
        A, out = analyse_c(s, th, np.radians(ph), rng)
        print(f"s={s} phi={ph} theta={np.degrees(th):.6f} M={sum(r['kind']=='max' for r in out)}",
              [(r['kind'], r['sector'], r['inside'], round(r['rp'], 5), r.get('zeros')) for r in out])
