import numpy as np, sys
from scipy.integrate import solve_ivp
from explore import g, g1, g2, U, Y, wfun, zeros_near
crit_u = np.load('/tmp/crit_upper.npy')
crit = list(crit_u) + [np.conj(z) for z in crit_u if abs(z.imag) > 1e-9]
maxima = [z for z in crit if abs(wfun(z)) < 1]
saddles = [z for z in crit if abs(wfun(z)) > 1]
Z = zeros_near(complex(5.0, 0), 5.0, n=50)
def trace(z0, sign, maxlen=40.0):
    # arc-length parametrized: dz/ds = sign*Y/|Y|
    def f(s, v):
        z = complex(v[0], v[1]); y = sign*Y(z); y = y/abs(y); return [y.real, y.imag]
    pts = [z0]; z = z0; s = 0.0; h = 2e-3
    while s < maxlen:
        sol = solve_ivp(f, (0, h*50), [z.real, z.imag], rtol=1e-10, atol=1e-12, max_step=h*5)
        seg = sol.y[0] + 1j*sol.y[1]
        pts.extend(seg[1:]); z = seg[-1]; s += h*50
        if sign > 0:
            for m in maxima:
                if abs(z - m) < 5e-3: return np.array(pts), ('max', m)
        else:
            for a in Z:
                if abs(z - a) < 5e-3: return np.array(pts), ('zero', a)
        if abs(z) > 25: return np.array(pts), ('inf', None)
    return np.array(pts), ('?', z)
res = {}
for s in saddles:
    if not (1.5 < s.real < 9.8 and abs(s.imag) < 4.5): continue
    w = wfun(s); phi = np.angle(w); hu = np.exp(-0.5j*phi); hs = 1j*hu
    out = []
    for sign, h in ((+1, hu), (+1, -hu), (-1, hs), (-1, -hs)):
        pts, end = trace(s + 1e-4*h, sign)
        out.append((sign, pts, end))
    res[s] = out
    desc = '  '.join(('asc->%s %.4f%+.4fi' if o[0] > 0 else 'desc->%s %.4f%+.4fi') % (o[2][0], (o[2][1] or 0).real, (o[2][1] or 0).imag) for o in out)
    print('saddle %.4f%+.4fi U=%.3f: %s' % (s.real, s.imag, U(s), desc))
    sys.stdout.flush()
import pickle
pickle.dump({'res': res, 'maxima': maxima, 'saddles': saddles, 'zeros': Z}, open('/tmp/trace.pkl', 'wb'))
