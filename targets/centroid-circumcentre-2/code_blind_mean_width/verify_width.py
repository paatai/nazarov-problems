# Curated by Paata Ivanisvili
# Theorem 1, rigorous part (ball arithmetic, python-flint).  For d and a cell s in [s0,s1], t in [t0,t1] find numbers kappa, mu >= 0, k with
#   F(tau) = H(tau; s1) - s1 - k tau - mu V(tau) > 0   for all tau in [-t1, 1],
#   H = h/2 + (e/4)(D- + D+) + h Lam,  D-+ = (1+s^2 -+ 2 s tau)^(1/2),  e = 1-1/d,  h = 1+1/d,
#   Lam = (1/4){ tau log[(s-tau+D-)(s+tau+D+)] - log[(s tau-1+D-)(1+s tau+D+)] + 2 log s + (1-tau) log(1-tau^2) },
#   V = TG R + tau R + (1-kappa) tau^2 - 1,  R = (1-(1-kappa^2) tau^2)^(1/2),  TG = (d^2-2 d t0 G-d(d+2)G^2)^(1/2) - G,  G = s0 (d-1)/(d+1).
# The search for (kappa,mu,k) is in floating point; the proof that F > 0 is in ball arithmetic.  Usage: verify_width.py d1 d2 ... | 20+
import sys, time, numpy as np
from fractions import Fraction as Fr
from flint import arb, ctx
ctx.prec = 64; TC = Fr(95, 100); C4 = Fr(72, 100)      # for d = 4 only |g| <= 0.72 is used, which is weaker than Theorem 2(b)
q = lambda x: arb(x.numerator)/arb(x.denominator)
def box(a, b): return arb(q((a+b)/2), q((b-a)/2))                 # contains [a,b]
def Ffun(par):
    s, k, mu, ka, TG, e2h2 = par; e, h = e2h2
    def D(t): return (1+s*s-2*s*t).sqrt(), (1+s*s+2*s*t).sqrt()
    def val(t, last=None):
        m, p = D(t); u = 1-t
        lg = u*(u*(1+t)).log() if last is None else arb(-last/2, last/2)        # last: bound of |(1-t) log(1-t^2)| on [1-delta,1]
        L = (t*((s-t+m)*(s+t+p)).log()-((s*t-1+m)*(1+s*t+p)).log()+2*s.log()+lg)/4
        f = h/2+e/4*(m+p)+h*L-s-k*t
        if mu != 0: R = (1-(1-ka*ka)*t*t).sqrt(); f -= mu*(TG*R+t*R+(1-ka)*t*t-1)
        return f
    def der(t):
        m, p = D(t); f = e*s/4*(1/p-1/m)+h*(((s-t+m)*(s+t+p)/((1-t)*(1+t))).log()-s*(1/m+1/p))/4-k
        if mu != 0: R = (1-(1-ka*ka)*t*t).sqrt(); R1 = -(1-ka*ka)*t/R; f -= mu*(TG*R1+R+t*R1+2*(1-ka)*t)
        return f
    return val, der
def positive(par, t1, maxbox=4000):
    val, der = Ffun(par); st = [(-t1, Fr(0)), (Fr(0), Fr(1))]; n = 0
    while st:
        a, b = st.pop(); n += 1
        if n > maxbox: return False, n
        if b == 1 and 1-a < Fr(1, 20):
            de = max(float(1-a), 1e-300); f = val(box(a, b), last=arb(de*(-np.log(de))*1.0001+1e-15)) if de < .05 else None     # x log(1/x) increases on (0,1/e); |log(1-t^2)| <= log(1/(1-t))
            if f is not None and f > 0: continue
        elif b < 1:
            B = box(a, b); f = val(q((a+b)/2))+der(B)*arb(0, q((b-a)/2))
            if f > 0: continue
        c = (a+b)/2; st += [(a, c), (c, b)]
    return True, n
def Hf(t, s, e, h):
    m, p = np.sqrt(1+s*s-2*s*t), np.sqrt(1+s*s+2*s*t); u = 1-t
    return h/2+e/4*(m+p)+h/4*(t*np.log((s-t+m)*(s+t+p))-np.log((s*t-1+m)*(1+s*t+p))+2*np.log(s)+u*np.log(u*(1+t)))
def env(x, y, i0): v = (x[None, i0:]*y[:i0, None]-x[:i0, None]*y[None, i0:])/(x[None, i0:]-x[:i0, None]); j = v.argmin(); i, k = divmod(j, v.shape[1]); return v.flat[j], (y[i0+k]-y[i])/(x[i0+k]-x[i])
def search(d, s0, s1, t0, t1, ed=None):
    e, h = ed if ed else (1-1/d, 1+1/d); a = np.linspace(0, 1, 46); x = np.r_[-t1*(1-a[:-1]**1.6), 1-(1-a[:-1]*.9999)**1.0*(1-1e-9)] if t1 > 0 else np.r_[-1e-9, np.linspace(1e-9, 1-1e-9, 46)]; x = np.unique(np.r_[x, 1-np.geomspace(1e-7, .1, 12)]); x = x[np.abs(x) > 1e-12]; i0 = int((x < 0).sum()); y = Hf(x, s1, e, h)-s1; m, k = env(x, y, i0); best = (m, 0., 0., k)
    if ed or m > .012: return best
    G = s0*(d-1)/(d+1); TG = np.sqrt(max(d*d-2*d*t0*G-d*(d+2)*G*G, 0))-G
    for ka, hi0 in ((.1, 4.), (.2, 4.), (.35, 4.), (.5, 4.), (.7, 6.), (.85, 10.), (.93, 20.), (.97, 40.)):
        R = np.sqrt(1-(1-ka*ka)*x*x); V = TG*R+x*R+(1-ka)*x*x-1; lo, hi = 0., hi0; g = .381966; f = lambda mu: env(x, y-mu*V, i0); a1, a2 = lo+g*(hi-lo), hi-g*(hi-lo); f1, f2 = f(a1), f(a2)
        for _ in range(20):
            if f1[0] > f2[0]: hi, a2, f2 = a2, a1, f1; a1 = lo+g*(hi-lo); f1 = f(a1)
            else: lo, a1, f1 = a1, a2, f2; a2 = hi-g*(hi-lo); f2 = f(a2)
        r, mu = (f1, a1) if f1[0] > f2[0] else (f2, a2)
        if r[0] > best[0]: best = (r[0], ka, mu, r[1])
    return best
def run(d):
    smax = Fr(int((-2/(d+1)+np.sqrt(4/(d+1)**2+4*(d-1)*(d+1)))/(2*(d-1))*4096)+2, 4096); smax = min(smax, C4*Fr(5, 3)) if d == 4 else smax
    st = [(Fr(1), smax, Fr(0), TC)]; n = c = nb = 0; mm = 9; e, h = q(Fr(d-1, d)), q(Fr(d+1, d)); T = time.time(); mumax = 0
    while st:
        s0, s1, t0, t1 = st.pop(); n += 1
        # empty cell: (a) excludes s >= s0, t >= t0 iff (d-1)s0^2+2(1+d t0)s0/(d+1) > d+1
        if (d-1)*s0*s0+2*(1+d*t0)*s0/(d+1) > d+1: continue
        m, ka, mu, k = search(d, float(s0), float(s1), float(t0), float(t1)); ok = False
        if m > .0002:
            ka, mu, k = Fr(round(ka*1000), 1000), Fr(round(mu*2**17), 2**17), Fr(round(k*2**17), 2**17); G = s0*Fr(d-1, d+1); TG = q(d*d-2*d*t0*G-d*(d+2)*G*G).sqrt()-q(G) if mu else arb(0)
            ok, b = positive((q(s1), q(k), q(mu), q(ka), TG, (e, h)), t1); nb += b
        if ok: c += 1; mm = min(mm, m); mumax = max(mumax, float(mu)); continue
        if min(s1-s0, t1-t0) < Fr(1, 10**7): return 'FAILED at s=%.6f t=%.6f m=%.5f' % (float(s0), float(t0), m)
        if (s1-s0)*10 > (t1-t0): z = (s0+s1)/2; st += [(s0, z, t0, t1), (z, s1, t0, t1)]
        else: z = (t0+t1)/2; st += [(s0, s1, t0, z), (s0, s1, z, t1)]
    return 'd=%d VERIFIED: 0<=t<=%.3f, 1<=s<=s(t); cells %d (of %d tested), tau-boxes %d, smallest floating margin %.4f, largest mu %.2f, %.0f s' % (d, float(TC), c, n, nb, mm, mumax, time.time()-T)
def run20():
    st = [(Fr(0), TC)]; c = nb = 0; T = time.time()
    while st:
        t0, t1 = st.pop(); s = 1+(1-t0)/(20+t0); good = True
        for x in (Fr(0), Fr(1, 20)):
            m, _, _, k = search(20, 1., float(s), float(t0), float(t1), ed=(1-float(x), 1+float(x))); ok = False
            if m > 1e-4: ok, b = positive((q(s), q(Fr(round(k*4096), 4096)), arb(0), arb(0), arb(0), (q(1-x), q(1+x))), t1); nb += b
            good = good and ok
        if good: c += 1; continue
        if t1-t0 < Fr(1, 10**6): return 'FAILED d>=20 at t=%.6f' % float(t0)
        z = (t0+t1)/2; st += [(t0, z), (z, t1)]
    return 'd>=20 VERIFIED (all d at once): cells %d, tau-boxes %d, %.0f s' % (c, nb, time.time()-T)
if __name__ == '__main__':
    for a in sys.argv[1:]: print(run20() if a == '20+' else run(int(a)), flush=True)
