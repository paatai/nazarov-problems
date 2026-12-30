# Curated by Paata Ivanisvili
"""Own tests (floating point, no proof): canonical measure, (0.1), chi = -1/(e sqrt(G^2-1)), (B.0), Proposition B with adversarial sets E."""
import numpy as np
rng = np.random.default_rng(3)
def nodes(E, n=160):
    """points and weights of w_E: int f dw_E = (1/pi) int_0^pi sum_i f(t_i)/(e G'(t_i)) dtheta, t_i in the i-th interval with (G-1)/(G+1) = prod (t-b)/(t-a) = -tan^2(theta/2)"""
    E = np.asarray(E, float); a, b = E[:, 0], E[:, 1]; e = (b-a).sum()/2; th = (np.arange(n)+.5)*np.pi/n; y = 2*np.log(np.tan(th/2)); lo = np.repeat(a[:, None], n, 1); hi = np.repeat(b[:, None], n, 1)
    f = lambda t: (np.log(np.abs(t[..., None]-b))-np.log(np.abs(t[..., None]-a))).sum(-1)
    for _ in range(60): c = (lo+hi)/2; up = f(c) > y; lo = np.where(up, c, lo); hi = np.where(up, hi, c)
    t = (lo+hi)/2; R = -np.exp(np.repeat(y[None], len(E), 0)); dlog = (1/(t[..., None]-b)-1/(t[..., None]-a)).sum(-1); dG = 2*R*dlog/(1-R)**2; return t.ravel(), (1/(e*dG)/n).ravel(), e          # G=(1+R)/(1-R), G' = 2R'/(1-R)^2
def randE(k, d): g = rng.dirichlet(np.ones(k+1))*(1-d); l = rng.dirichlet(np.ones(k)*rng.choice([.5, 3]))*d; x = np.cumsum(np.r_[g[0], np.c_[l, g[1:]].ravel()])[:-1]; return np.c_[x[::2], x[1::2]]
G = lambda z, E: (lambda R: (1+R)/(1-R))(np.prod([(z-q)/(z-p) for p, q in E], axis=0))
if __name__ == "__main__":
    bad = [9, 0, 0]
    for _ in range(300):
        k = rng.integers(1, 7); d = rng.uniform(.02, .98); E = randE(k, d); t, w, e = nodes(E); z = rng.uniform(-.2, 1.2, 40)+1j*rng.choice([0, 1], 40)*10**rng.uniform(-3, .5, 40); U = np.array([(w*np.log(np.abs(t-x))).sum() for x in z]); bad[0] = min(bad[0], (U-np.log(d/4))[np.abs(z.imag) > 1e-3].min()); bad[1] = max(bad[1], abs(w.sum()-1))
        zz = rng.uniform(-1, 2, 5)+1j*rng.uniform(.05, 1, 5); g = G(zz, E); s = np.sqrt(g*g-1); s = np.where((s/g).real > 0, s, -s); bad[2] = max(bad[2], np.abs((w/(t-zz[:, None])).sum(1)+1/(e*s)).max())
    print("(0.1): smallest U_E(z)-log(delta/4) = %.4f ; mass error %.1e ; error of the formula for chi %.1e"%tuple(bad))
    d = np.linspace(1e-3, 1, 400001); CR = lambda d: np.log(2)+(1+d)*np.arccosh(1/d)-np.sqrt(1-d*d); m = np.log(4/d)-CR(d); print("(B.0): min of log(4/delta)-C_R = %.5f at %.4f"%(m.min(), d[m.argmin()]))
    worst = {}
    for tr in range(500):
        m = rng.integers(1, 9); S = m*10**rng.uniform(1.5, 3.); kind = tr%4; b = rng.uniform(-.5, 1.5) if tr%3 else 0.
        if kind == 0: lam = np.r_[0, S, rng.uniform(0, S, m-1)]; c = rng.normal(size=m+1)+1j*rng.normal(size=m+1)
        elif kind == 1: h = S/m; lam = h*np.arange(m+1); c = np.poly(np.exp(1j*rng.uniform(0, 2*np.pi, m)*rng.choice([.05, 1])))[::-1]                            # zeros on the line, progression
        elif kind == 2: lam = np.r_[0, S, rng.normal(S/2, S/50, m-1)]; c = rng.normal(size=m+1)+0j
        else: h = S/m; lam = h*np.arange(m+1); c = np.poly(np.full(m, np.exp(1j*rng.uniform(0, 6.28))))[::-1]                                                        # (e^{iht}-z)^m
        P = lambda x: np.exp(1j*np.outer(x, lam)) @ c; dP = lambda x: np.exp(1j*np.outer(x, lam)) @ (1j*lam*c); L = lam[np.argmax([abs(dP([b])[0]/P([b])[0]-1j*q) for q in (lam.min(), lam.max())])] if False else [lam.min(), lam.max()][int(abs(dP([b])[0]/P([b])[0]-1j*lam.max()) >= abs(dP([b])[0]/P([b])[0]-1j*lam.min()))]
        r0 = np.log(abs(dP([b])[0]/P([b])[0]-1j*L)); dl = rng.choice([.05, .1, .3, .5, .7, .9]); x = np.linspace(0, 1, 60001)[1:-1]; v = np.log(np.abs(dP(x)/P(x)-1j*L)+1e-300)
        win = rng.choice([1, 0]); s = v if win else v+3*np.exp(-((x-rng.random())/.1)**2); on = s >= np.quantile(s, 1-dl); ch = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])); E = np.c_[x[ch[::2]]-8e-6, x[ch[1::2]-1]+8e-6]; E = E[np.argsort(E[:, 0]-E[:, 1])[:220]]; E = E[np.argsort(E[:, 0])]
        t, w, e = nodes(E, 60); de = 2*e; val = (w*np.log(np.abs(dP(t)/P(t)-1j*L)+1e-300)).sum()-r0; key = "S/m >= 300" if S/m >= 300 else "S/m >= 100" if S/m >= 100 else "S/m >= 30"; worst.setdefault(key, []).append((val-CR(min(de, 1)), val-np.log(4/de), de, kind))
    for k in sorted(worst): u = max(worst[k]); q = max(worst[k], key=lambda y: y[1]); print("Prop. B, %s, %d cases: largest (cost - C_R) = %.4f (delta %.2f, kind %d); largest cost - log(4/delta) = %.4f (delta %.2f, kind %d)"%(k, len(worst[k]), u[0], u[2], u[3], q[1], q[2], q[3]))
