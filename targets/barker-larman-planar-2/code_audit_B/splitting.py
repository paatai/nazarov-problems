# Curated by Paata Ivanisvili
# Audit B: Lemmas 9-11 ('nan' = Im x outside the strip of analyticity |Im x|<c/delta, delta not small enough). For the unperturbed f0 the leaving curve of (pi/2,0) is followed by the map (standard form, sign c) to the
# neighbourhood of (0,0); rho(x)=r(x)Y'(x) is the deviation from the arriving curve, as a function of the time coordinate x.
#  (i) size against exp(-pi^2/(2 delta)) (so it is O(delta^N) for every N);
#  (ii) x complex with |Im x| <= 2 (needed for the Gevrey norm of radius 1): growth at most about exp(2 pi |Im x|);
from flint import arb, acb, ctx
from local import Local
import math
def M(z): return acb(arb(z.real.mid()), arb(z.imag.mid()))
def run(d, bits):
    L = Local(d, N=70, bits=bits); pi = arb.pi(); kap = L.kap; out = []
    k = lambda q, c: 2*(q/(2 + c*q)).atan()
    def K(t, c): T = (t/2).tan(); return 2*T/(1 - c*T)
    for c in (1, -1):
        def start(s):
            z = (-kap*s).exp(); v = L.Y[c](z); return pi/2 - v, K(L.Y[c](z*L.lam) - v, c)       # Lemma 10 (a)
        def go(s, X):
            y, q = start(s); n = 0
            while True:
                if abs(complex(y)) < 0.13:
                    x = -(L.Yi[c](y)).log()/kap
                    if float(x.real.mid()) >= X - 0.5: return M(x), M(y), M(q), n
                q = M(q + L.d2*(4*y).sin()); y = M(y + k(q, c)); n += 1
                if n > 3000 or not abs(complex(y)) < 4: raise ValueError('escape')
        X0 = round(-math.log(0.04)/float(kap.mid()), 2); res = {}
        for im in (0, 1, 2):
            s = acb(X0, -im); best = 0
            for i in range(8):
                xt = acb(X0 + i/8, im)
                try:
                    for _ in range(30):
                        x, y, q, n = go(s, X0 + i/8); e = M(x - xt); s = M(s + e)
                        if abs(complex(e)) < 1e-40: break
                    x, y, q, n = go(s, X0 + i/8)
                except ValueError: best = float('nan'); break
                rho = (q - L.w[c](y))*(-kap*(-kap*x).exp()*L.dY[c]((-kap*x).exp())); best = max(best, abs(complex(rho)))
            res[im] = best
        th = math.exp(-math.pi**2/(2*float(d)))
        out.append((c, res[0], res[0]/th, res[1]/res[0]/math.exp(2*math.pi), res[2]/res[0]/math.exp(4*math.pi)))
    return out
for d, b in (('0.2', 260), ('0.15', 260), ('0.12', 300), ('0.1', 330), ('0.08', 360), ('0.06', 420)):
    for c, r, q, g1, g2 in run(d, b):
        print('delta=%-5s c=%+d  sup|rho|=%.3e  ratio to exp(-pi^2/(2 delta)): %.3e  growth at Im x=1,2 divided by e^{2pi Im x}: %.3f %.3f   log(sup)/log(delta)=%.1f' % (d, c, r, q, g1, g2, math.log(r)/math.log(float(d))), flush=True)
