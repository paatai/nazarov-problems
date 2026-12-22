# Hostile audit A. Common functions: the quadratic form of Section 4, exact zero curves, and a sampler of the model law with density proportional to
#   (a_0^2-|a_2|^2)_+ exp(-a_0^2/2 - sum |a_k|^2) on { W = 2 max_theta(delta_e+E_o) <= t },   modes 2..n1 (own Gibbs / slice sampler, no tuning).
import numpy as np
from scipy.special import jv, jvp, jn_zeros
j = jn_zeros(0, 1)[0]; J1 = jv(1, j)
def JJ(k):   # J_k(j) by the power series (no underflow problems for the k used here)
    from math import lgamma, exp, log
    s, t = 0., 1.
    for i in range(60): s += t; t *= -(j/2)**2/((i+1)*(k+i+1))
    return exp(k*log(j/2)-lgamma(k+1))*s
kap = lambda k: JJ(k)/J1
Lam = lambda k: k/j-JJ(k+1)/JJ(k)
mu = lambda k: 2*np.pi/j*(k*k+1+2*j*Lam(k))*kap(k)**2
class Model:
    def __init__(s, ks, t, chains, rng, grid=None):
        s.ks = np.array(ks); s.t = t; s.rng = rng; s.C = chains; s.n = len(ks); s.ev = s.ks % 2 == 0
        M = grid or 8*max(max(s.ks), 2*max([k for k in s.ks if k % 2] or [1])); s.th = np.pi*np.arange(M)/M; s.M = M   # W is pi-periodic
        s.ex = np.exp(1j*np.outer(s.ks, s.th)); s.kp = np.array([kap(k) for k in s.ks]); s.lm = np.array([Lam(k) for k in s.ks])
        s.a0 = np.sqrt(rng.chisquare(3+s.n, chains)); s.a = np.zeros((chains, s.n), complex); s.refresh()
    def fields(s, a0, a):   # delta_e, delta_o, delta_o', delta_o^Lambda on the grid
        d = a/a0[:, None]*s.kp; o = ~s.ev
        f = 2*np.real(d[:, s.ev]@s.ex[s.ev]); y = 2*np.real(d[:, o]@s.ex[o]); yp = 2*np.real((1j*s.ks[o]*d[:, o])@s.ex[o]); yl = 2*np.real((s.lm[o]*d[:, o])@s.ex[o])
        return f, y, yp, yl
    def refresh(s): s.f, s.y, s.yp, s.yl = s.fields(s.a0, s.a)
    @staticmethod
    def E(y, yp, yl): return y*yl+(y*y+yp*yp)/(2*j)
    def W(s): return 2*(s.f+s.E(s.y, s.yp, s.yl)).max(1)
    def even(s, i):
        v = np.exp(2j*np.pi*s.rng.random(s.C)); z = 2*np.real(v[:, None]*s.ex[i])*(s.kp[i]/s.a0)[:, None]   # change of delta_e per unit of tau
        room = s.t/2-s.f-s.E(s.y, s.yp, s.yl)
        with np.errstate(divide='ignore', invalid='ignore'): q = room/z
        hi = np.where(z > 1e-300, q, np.inf).min(1); lo = np.where(z < -1e-300, q, -np.inf).max(1); m = -np.real(np.conj(v)*s.a[:, i])
        s.slice(i, v, m, np.minimum(lo, 0), np.maximum(hi, 0), None)
    def odd(s, i):
        v = np.exp(2j*np.pi*s.rng.random(s.C)); c = (s.kp[i]/s.a0)[:, None]; e = v[:, None]*s.ex[i]
        z = 2*np.real(e)*c; zp = 2*np.real(1j*s.ks[i]*e)*c; zl = s.lm[i]*z
        A = s.E(z, zp, zl); B = s.y*zl+z*s.yl+(s.y*z+s.yp*zp)/j; room = s.t/2-s.f-s.E(s.y, s.yp, s.yl)
        with np.errstate(divide='ignore', invalid='ignore'):
            D = np.sqrt(np.maximum(B*B+4*A*room, 0)); r1 = np.where(A > 1e-300, (-B-D)/(2*A), -np.inf); r2 = np.where(A > 1e-300, (-B+D)/(2*A), np.inf)
        m = -np.real(np.conj(v)*s.a[:, i])
        s.slice(i, v, m, np.minimum(r1.max(1), 0), np.maximum(r2.min(1), 0), (z, zp, zl, A, B, room))
    def slice(s, i, v, m, lo, hi, od):   # one-dimensional slice sampling along v, target exp(-(tau-m)^2) times the factor of the mode 2, on the admissible set
        w2 = np.abs(s.a[:, i])**2; k2 = s.ks[i] == 2
        lf = -m*m+(np.log(s.a0**2-w2) if k2 else 0); y = lf+np.log(s.rng.random(s.C)); tau = np.zeros(s.C); todo = np.arange(s.C)
        h = np.sqrt(np.maximum(-(y-(2*np.log(s.a0) if k2 else 0)), 0)); lo = np.maximum(lo, m-h); hi = np.minimum(hi, m+h); lo = np.minimum(lo, 0); hi = np.maximum(hi, 0)
        for _ in range(400):
            x = lo[todo]+(hi[todo]-lo[todo])*s.rng.random(len(todo)); new = -(x-m[todo])**2; ok = np.ones(len(todo), bool)
            if k2:
                g = s.a0[todo]**2-np.abs(s.a[todo, i]+x*v[todo])**2; ok &= g > 0; new = new+np.log(np.where(g > 0, g, 1))
            ok &= new >= y[todo]
            if od is not None: z, zp, zl, A, B, room = od; ok &= (x[:, None]**2*A[todo]+x[:, None]*B[todo] <= room[todo]).all(1)
            tau[todo[ok]] = x[ok]; bad = ~ok; lo[todo[bad]] = np.where(x[bad] < 0, x[bad], lo[todo[bad]]); hi[todo[bad]] = np.where(x[bad] >= 0, x[bad], hi[todo[bad]]); todo = todo[bad]
            if len(todo) == 0: break
        s.a[:, i] += tau*v; d = (tau*v/s.a0*s.kp[i])[:, None]*s.ex[i]
        if s.ev[i]: s.f = s.f+2*np.real(d)
        else: s.y = s.y+2*np.real(d); s.yp = s.yp+2*np.real(1j*s.ks[i]*d); s.yl = s.yl+2*np.real(s.lm[i]*d)
    def radial(s):   # exact: a_0^2/2+sum|a|^2 is Gamma((3+2n)/2), independent of the direction
        S = s.a0**2/2+(np.abs(s.a)**2).sum(1); c = np.sqrt(s.rng.gamma((3+2*s.n)/2, size=s.C)/S); s.a0 = s.a0*c; s.a = s.a*c[:, None]
    def axis(s):   # a_0 given a: Metropolis
        i2 = list(s.ks).index(2); a2 = np.abs(s.a[:, i2])**2
        for _ in range(2):
            b = s.a0+.8*s.rng.normal(size=s.C); g = b > np.sqrt(a2); b1 = np.where(g, b, s.a0)
            fl = s.fields(b1, s.a); W = 2*(fl[0]+s.E(*fl[1:])).max(1); lr = np.log(b1*b1-a2)-np.log(s.a0**2-a2)-(b1*b1-s.a0**2)/2
            ac = g & (W <= s.t) & (np.log(s.rng.random(s.C)) < lr); s.a0 = np.where(ac, b1, s.a0)
        s.refresh()
    def sweep(s):
        for i in range(s.n): (s.even if s.ev[i] else s.odd)(i)
        s.radial(); s.axis()
NR = 64; AL = 2*np.pi*np.arange(NR)/NR; TAB = np.linspace(0, 6.4, 12801)
class Curves:   # exact zero curve of J_0(r)+sum 2 Re(u_k e^{ik th})J_k(r) on 64 rays; diameter and length by trigonometric interpolation
    def __init__(s, ks, nd=360):
        s.ks = np.array(ks); s.JT = np.array([jv(k, TAB) for k in ks]); s.DT = np.array([jvp(k, TAB) for k in ks]); s.J0 = jv(0, TAB); s.J1 = jv(1, TAB); s.dirs = np.exp(-1j*np.pi*np.arange(nd)/nd)
        s.g = np.arange(.1, 6.2, .1); s.Jg = np.array([jv(k, s.g) for k in ks])
    def tab(s, A, r): x = np.clip(r, 0, 6.39)*2000; i = x.astype(int); f = x-i; return A[..., i]*(1-f)+A[..., i+1]*f
    def __call__(s, u, pad=1024):
        co = 2*np.real(u[:, :, None]*np.exp(1j*np.outer(s.ks, AL))[None]); v = jv(0, s.g)[None, None]+np.einsum('nkr,ks->nrs', co, s.Jg); neg = v < 0; ok = neg.any(-1).all(-1); r = s.g[np.argmax(neg, -1)]-.05
        for _ in range(9):
            F = s.tab(s.J0, r)+np.einsum('nkr,knr->nr', co, s.tab(s.JT, r)); D = -s.tab(s.J1, r)+np.einsum('nkr,knr->nr', co, s.tab(s.DT, r)); st = F/np.where(np.abs(D) < 1e-6, 1e-6, D); r = r-np.clip(st, -.1, .1)
        ok &= (np.abs(st) < 1e-7).all(-1); x = r*np.exp(1j*AL); m = np.fft.fftfreq(NR, 1/NR).astype(int); z = np.zeros((len(u), pad), complex); hx = np.fft.fft(x, axis=1); z[:, m % pad] = hx; xx = np.fft.ifft(z, axis=1)*pad/NR
        z[:, m % pad] = 1j*m*hx; L = np.abs(np.fft.ifft(z, axis=1)*pad/NR).mean(1)*2*np.pi
        w = np.zeros(len(u))
        for q in np.array_split(np.arange(len(s.dirs)), 12): pr = np.real(xx[:, None, :]*s.dirs[q][None, :, None]); w = np.maximum(w, (pr.max(-1)-pr.min(-1)).max(1))
        return np.where(ok, w, np.inf), np.where(ok, L, np.inf)
