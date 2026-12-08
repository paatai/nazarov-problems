import numpy as np, sys, pickle, warnings
warnings.filterwarnings('ignore')
from explore import g, g1, g2, U, Y, wfun, zeros_near
crit_u = np.load('/tmp/crit_upper.npy')
crit = list(crit_u) + [np.conj(z) for z in crit_u if abs(z.imag) > 1e-9]
maxima = np.array([z for z in crit if abs(wfun(z)) < 1])
saddles = [z for z in crit if abs(wfun(z)) > 1 and 1.5 < z.real < 9.8 and abs(z.imag) < 4.5]
Z = np.array(zeros_near(complex(5.0, 0), 5.0, n=40))
starts, signs, owner = [], [], []
for i, s in enumerate(saddles):
    w = wfun(s); hu = np.exp(-0.5j*np.angle(w)); hs = 1j*hu
    for sg, h in ((+1, hu), (+1, -hu), (-1, hs), (-1, -hs)):
        starts.append(s + 1e-4*h); signs.append(sg); owner.append(i)
z = np.array(starts); sg = np.array(signs, dtype=float)
done = np.zeros(len(z), bool); end = [None]*len(z)
paths = [[zz] for zz in z]
def F(z):
    y = sg_act*Y(z); return y/np.abs(y)
h = 2e-3
for it in range(12000):
    act = ~done
    if not act.any(): break
    za = z[act]; sg_act = sg[act]
    k1 = F(za); k2 = F(za + 0.5*h*k1); k3 = F(za + 0.5*h*k2); k4 = F(za + h*k3)
    za = za + h/6*(k1 + 2*k2 + 2*k3 + k4)
    z[act] = za
    idx = np.where(act)[0]
    for j, zz in zip(idx, za):
        if it % 5 == 0: paths[j].append(zz)
        if sg[j] > 0:
            d = np.abs(maxima - zz)
            if d.min() < 3e-3: done[j] = True; end[j] = ('max', maxima[d.argmin()])
        else:
            d = np.abs(Z - zz)
            if d.min() < 3e-3: done[j] = True; end[j] = ('zero', Z[d.argmin()])
        if abs(zz) > 20: done[j] = True; end[j] = ('inf', zz)
for j in range(len(z)):
    if end[j] is None: end[j] = ('?', z[j])
for i, s in enumerate(saddles):
    js = [j for j in range(len(z)) if owner[j] == i]
    desc = '  '.join(('asc->%s %.4f%+.4fi' if sg[j] > 0 else 'desc->%s %.4f%+.4fi') % (end[j][0], end[j][1].real, end[j][1].imag) for j in js)
    print('saddle %.4f%+.4fi U=%.3f |w|=%.3f: %s' % (s.real, s.imag, U(s), abs(wfun(s)), desc))
pickle.dump({'paths': [np.array(p) for p in paths], 'end': end, 'owner': owner, 'sg': sg, 'saddles': saddles, 'maxima': maxima, 'zeros': Z}, open('/tmp/trace.pkl', 'wb'))
print('zeros:', ' '.join('%.4f%+.4fi' % (a.real, a.imag) for a in Z))
