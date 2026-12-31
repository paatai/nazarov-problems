# Curated by Paata Ivanisvili
# Two critical points +-zc with the SAME critical value (C even), test of (5.1), (A), (6.2) and of the role of the half-plane.
import mpmath as mp, numpy as np
mp.mp.dps = 140
def test(s, m, phi, n, a0, r_list):
    C = lambda z: mp.fsum(q / (z * z - p) for p, q in zip(s, m))
    # critical points: z=0 and zeros of h'(v), v=z^2
    hp = lambda v: mp.fsum(-q / (v - p)**2 for p, q in zip(s, m)); hpp = lambda v: mp.fsum(2 * q / (v - p)**3 for p, q in zip(s, m))
    poles = [mp.sqrt(p) for p in s] + [-mp.sqrt(p) for p in s]
    om = [1 if (p * mp.conj(n)).real > a0 else 0 for p in poles]
    vs = []
    for x in np.linspace(-3, 3, 9):
        for y in np.linspace(-3, 3, 9):
            try: v = mp.findroot(hp, mp.mpc(x + .01, y + .02), tol=1e-40, maxsteps=60)
            except Exception: continue
            if abs(v) < 20 and all(abs(v - w) > 1e-8 for w in vs): vs.append(v)
    crit = [(mp.mpc(0), 2 * hp(0))]
    for v in vs:
        for sg in (1, -1): crit.append((sg * mp.sqrt(v), 4 * v * hpp(v)))
    C1 = lambda z: 2 * z * hp(z * z)
    def end(z, d):
        z = complex(z + d * mp.mpf('1e-4')); w = complex(C(z)); f = lambda z: sum(complex(q) / (z * z - complex(p)) for p, q in zip(s, m)); f1 = lambda z: sum(-2 * z * complex(q) / (z * z - complex(p))**2 for p, q in zip(s, m))
        e = complex(mp.exp(-1j * phi)); pol = [complex(p) for p in poles]
        while True:
            dd = min(abs(z - p) for p in pol)
            if abs(w) > 2e3: return int(np.argmin([abs(z - p) for p in pol]))
            dx = 0.01 * abs(f1(z)) * min(dd, .3) ; w += e * dx; z += e * dx / f1(z)
            for _ in range(3): z -= (f(z) - w) / f1(z)
    Z = []
    for zc, c2 in crit:
        d = mp.sqrt(2 * mp.exp(-1j * phi) / c2); e1, e2 = end(zc, d), end(zc, -d)
        Z.append((float((mp.exp(1j * phi) * C(zc)).real), zc, d, e1, e2, om[e2] - om[e1]))
    Z.sort(key=lambda q: -q[0]); act = [q for q in Z if q[5] != 0]; M0 = act[0][0]; top = [q for q in act if abs(q[0] - M0) < 1e-12]
    coef = mp.fsum(q[5] * 2j * q[2] for q in top); w0 = C(top[0][1])
    lim = mp.fsum(q[5] * (poles[q[3]] - poles[q[4]]) for q in top); sg = (mp.conj(n) * lim).real
    print('   heights of the active passes and integers:', [(round(q[0],3),q[5]) for q in act][:8])
    if M0<=0.05: print('   M0 below the height 0 of the point at infinity: outside the scope (M0 > max of p on the boundary of P~ fails)'); return
    out = []
    for r in r_list:
        t = r * mp.exp(1j * phi); D = mp.mpc(0); K = 3000
        for k, p in enumerate(poles):
            if om[k]:
                rad = min(abs(p - q) for j, q in enumerate(poles) if j != k) * mp.mpf('.6')
                D += mp.fsum(mp.exp(t * C(p + rad * mp.expjpi(mp.mpf(2 * q) / K))) * rad * mp.expjpi(mp.mpf(2 * q) / K) for q in range(K)) * 2j * mp.pi / K
        allp = mp.fsum(mp.exp(t * C(q[1])) * q[5] * 2j * q[2] for q in act if q[0] > 0) * mp.gamma(1.5) / mp.sqrt(r)
        out.append(mp.nstr(D / (mp.exp(t * w0) * coef * mp.gamma(1.5) / mp.sqrt(r)), 6) + ' | all passes above 0: ' + mp.nstr(D / allp, 6))
    print('phi=%.2f  passes at the top level: %d, integers %s, M0=%.3f, <n,lim>=%.3f, D/pred: %s' % (float(phi), len(top), [q[5] for q in top], M0, float(sg), out))
s = [mp.mpc(1.0, 0.3), mp.mpc(-0.6, 1.1), mp.mpc(0.2, -1.4)]; m = [mp.mpf(1), mp.mpf('.7'), mp.mpf('.5')]
for phi in ('3.3', '4.4'):
    test(s, m, mp.mpf(phi), mp.exp(1j * mp.mpf('0.4')), mp.mpf('0.05'), [20, 40, 80])
