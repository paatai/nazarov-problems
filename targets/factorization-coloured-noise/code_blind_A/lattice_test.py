# Evidence only: lattice analogue of (C). Walk on Z^3 with steps 0, +-e_i (probability 1/7 each), field xi(t,x) = g(t,x)+g(t+1,x),
# g i.i.d. signs (so xi has range 2 in time and is not Gaussian). Weight prod_{t=1..T} exp(b*xi(t,x_t)).
# The average over the noise is explicit: cosh(b)^2 * p * q^{*(T-1)}, q(0)=cosh(2b)/7, q(e)=cosh(b)^2/7, p=1/7.
# Compared: X = Z_{0,0}^{y,T}/mean and Y = Z^{tau,(th)}_{0,0} * Zhat^{tau,(th)}_{y,T}, tau = T/3, for th = th(v), v=y/T, and for th = 0.
import numpy as np, math, sys
def shift_sum(f, w0, w):                      # sum_e w_e f(.-e), w = 6 weights for +-e_i
    r = w0*f
    for a in range(3):
        r += w[2*a]*np.roll(f, 1, a) + w[2*a+1]*np.roll(f, -1, a)
    return r
def run(T, b, v1, ns, seed, rad=2):
    rng = np.random.default_rng(seed); L = 2*T+1; o = T; tau = T//3
    c1, c2 = math.cosh(b)**2/7, math.cosh(2*b)/7
    lo, hi = -5.0, 5.0                         # tilt: derivative of log q^(th) equals v1
    for _ in range(100):
        m = (lo+hi)/2; s = c1*2*math.sinh(m)/(c2+c1*(4+2*math.cosh(m)))
        lo, hi = (m, hi) if s < v1 else (lo, m)
    th = (lo+hi)/2; one = np.ones(6)
    f = np.zeros((L,)*3); f[o,o,o] = 1; f = shift_sum(f, 1/7, one/7)
    for _ in range(T-1): f = shift_sum(f, c2, one*c1)
    mean = math.cosh(b)**2*f
    y1 = o+round(v1*T); win = (slice(y1-rad, y1+rad+1), slice(o-rad, o+rad+1), slice(o-rad, o+rad+1))
    out = {'th(v)': [], '0': []}; ex = np.arange(L)-o
    for _ in range(ns):
        g = rng.integers(0, 2, size=(T+2, L, L, L), dtype=np.int8)*2-1
        E = lambda t: np.exp(b*(g[t]+g[t+1]).astype(np.float32))
        Z = np.zeros((L,)*3, np.float32); Z[o,o,o] = 1; keep = {}
        U = {}
        for name, a in (('th(v)', th), ('0', 0.0)): U[name] = np.ones((L,)*3, np.float32)
        for t in range(1, T+1):
            e = E(t); Z = shift_sum(Z, 1/7, one.astype(np.float32)/7)*e
            if t == tau: keep = {n: float((Z*np.exp(a*ex)[:, None, None]).sum()) for n, a in (('th(v)', th), ('0', 0.0))}
            if t > T-tau:
                for name, a in (('th(v)', th), ('0', 0.0)):
                    w = one.copy()/7; w[0] *= math.exp(a); w[1] *= math.exp(-a)
                    U[name] = shift_sum(U[name], 1/7, w.astype(np.float32))*e
        X = (Z/np.maximum(mean, 1e-300))[win]
        for name, a in (('th(v)', th), ('0', 0.0)):
            F = math.cosh(b)**2*((1+4+2*math.cosh(a))/7)*(c2+c1*(4+2*math.cosh(a)))**(tau-1)
            Y = keep[name]/F*U[name][win]/F
            out[name].append((np.abs(X-Y).mean(), ((X-Y)**2).mean(), X.mean(), (X**2).mean()))
    r = {n: (np.array(v).mean(0), np.array(v).std(0, ddof=1)/math.sqrt(ns)) for n, v in out.items()}
    return th, r
b = 0.3
for v1 in (0.0, 0.5):
    for T, ns in ((12, 600), (24, 300), (48, 90)):
        th, r = run(T, b, v1, ns, 1000*T+int(10*v1)+7)
        (m, e), (m0, e0) = r['th(v)'], r['0']
        print('v=(%.1f,0,0) T=%2d samples=%3d th(v)=%.3f: <X>=%.3f(%.3f) <X^2>=%.2f(%.2f) | <|X-Y|>: th(v) %.3f(%.3f), th=0 %.3f(%.3f)' % (v1, T, ns, abs(th), m[2], e[2], m[3], e[3], m[0], e[0], m0[0], e0[0]), flush=True)
