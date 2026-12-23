# Theorem 1.4(iii): solutions with L > L0 from family II (only parameters with M > E_{2m-2}(p), as required in Section 3).
import mpmath as mp
from families import setup, solve_family
from limit import Lim
setup(90)
for p, qs in (('1', ('1.25', '2', '20')), ('3', ('1.5', '3', '20')), ('5.3', ('2', '5', '50'))):
    r = int(mp.floor(mp.mpf(p)/2)); sig = (-1)**r; s = abs(mp.sin(mp.pi*mp.mpf(p)/2)); ms = (12, 15, 18, 21, 24, 28)
    L0 = Lim(p, ms=(8, 11, 14, 17, 20, 24)).L
    prev = {m: solve_family(p, m-1, 1)[1] for m in ms}
    for q in qs:
        L = L0*mp.mpf(q); adm = all(L*s/mp.mpf(2*m)**mp.mpf(p) > prev[m] for m in ms)
        o = Lim(p, 2, L, ms=ms); j0 = []
        for m, a, M, t in o.dat:
            e = [sig*(-1)**j*a[j] for j in range(m+1)]
            j0.append(max([j for j in range(r, m) if all(x >= 0 for x in e[:r+1]) and all(x <= 0 for x in e[r+1:j+1]) and all(x >= 0 for x in e[j+1:])], default=None))
        xs = [mp.mpf(k)/4 for k in range(1, 65)]
        v = [o.psi(x)[1] for x in xs]; k = max(range(len(v)), key=lambda i: v[i])
        ys = [o.y(i)[0]/mp.pi for i in range(1, 6)]; du = min(o.psi(x)[0]/x for x in xs)
        inside = all(j-1 < y < j for j, y in enumerate(ys, 1))
        print('p=%s L/L0=%s admissible=%s: j_0(m)=%s; max v=%s at x=%s; v(16)=%s; min u/x=%s; y_j/pi=%s in ((j-1),j): %s' % (p, q, adm, j0, mp.nstr(v[k], 5), mp.nstr(xs[k], 4), mp.nstr(v[-1], 3), mp.nstr(du, 4), [mp.nstr(y, 5) for y in ys], inside), flush=True)
