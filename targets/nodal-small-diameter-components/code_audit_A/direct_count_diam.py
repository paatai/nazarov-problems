# Hostile audit A, test 1. Direct count of nodal components of small DIAMETER of the random plane wave, with and without a small plane wave.
# No critical points, no indices, no expansion of the diameter: g(y)=M^{-1/2} sum_m Re(amp_m e^{i k_m.y}), |k_m|=1, M equally spaced directions
# (covariance J_0 up to a negligible error in the box). Components of {g + T cos(y_1+phi) = 0} of diameter <= 2j+eta are counted; the boundary curve is
# found from the exact field by Newton's method on 48 rays from the centre of mass of the component (Fourier-Bessel expansion of the field at that point).
# Output: nu_rho(0) per unit area, nu_rho(T)/nu_rho(0)-1, and 8(nu(T)/nu(0)-1)/T^4, which tends to 3 b_rho/nu_rho(0) as T -> 0.
# Usage: python3 direct_count_diam.py boxes seed
import sys, numpy as np
from scipy.ndimage import label, find_objects, center_of_mass
from scipy.special import jn_zeros, jv, jvp
j = jn_zeros(0, 1)[0]; H = .3; NX = 700; M = 420; Lbox = H*NX
Ts = (0., .5, .7, 1.); etas = (.2, .4, .7, 1., 1.5)
KM = 20; TAB = np.linspace(0, 6.2, 6201); JT = np.array([jv(n, TAB) for n in range(KM+1)]); DT = np.array([jvp(n, TAB) for n in range(KM+1)])
ND = 180; DIRS = np.exp(-1j*np.pi*np.arange(ND)/ND)
def tab(A, r): x = np.clip(r, 0, 6.19)*1000; i = x.astype(int); f = x-i; return A[:, i]*(1-f)+A[:, i+1]*f
def diameters(cent, th_dirs, amp, T, phi):
    N = len(cent); nr = 48; al = 2*np.pi*np.arange(nr)/nr; n = np.arange(KM+1)
    k = np.stack([np.cos(th_dirs), np.sin(th_dirs)], -1); e = np.exp(1j*(cent@k.T))*amp
    P = e@(1j**n*np.exp(-1j*np.outer(th_dirs, n))); Q = np.conj(e)@(((-1j)**n)*np.exp(-1j*np.outer(th_dirs, n))); a = (P+Q)/2
    c = cent[:, 0]+phi; a = a+T/2*(np.exp(1j*c)[:, None]*1j**n+np.exp(-1j*c)[:, None]*(-1j)**n)
    co = 2*np.real(a[:, :, None]*np.exp(1j*np.outer(n, al))[None]); co[:, 0] /= 2
    sg = np.sign(a[:, 0].real); s = np.arange(.1, 6.1, .1); vals = np.einsum('nkr,ks->nrs', co, np.array([jv(m, s) for m in n]))*sg[:, None, None]
    neg = vals < 0; ok = neg.any(-1).all(-1); r = s[np.argmax(neg, -1)]-.05
    for _ in range(10):
        v = np.einsum('nkr,knr->nr', co, tab(JT, r)); d = np.einsum('nkr,knr->nr', co, tab(DT, r)); st = v/np.where(np.abs(d) < 1e-6, 1e-6, d); r = r-np.clip(st, -.1, .1)
    ok &= (np.abs(st) < 1e-6).all(-1)
    x = r*np.exp(1j*al); m = np.fft.fftfreq(nr, 1/nr); pad = 8*nr; z = np.zeros((N, pad), complex); z[:, m.astype(int) % pad] = np.fft.fft(x, axis=1); xx = np.fft.ifft(z, axis=1)*8
    pr = np.real(xx[:, None, :]*DIRS[None, :, None]); w = pr.max(-1)-pr.min(-1)
    return np.where(ok, w.max(1), np.inf)
def run(boxes, seed):
    rng = np.random.default_rng(seed); X = np.arange(NX)*H; tot = np.zeros((boxes, len(Ts), len(etas))); bad = 0
    for b in range(boxes):
        th = 2*np.pi*(np.arange(M)+rng.random())/M; k = np.stack([np.cos(th), np.sin(th)], -1)
        amp = (rng.normal(size=M)-1j*rng.normal(size=M))/np.sqrt(M); phi = rng.random()*2*np.pi
        g0 = np.real((np.exp(1j*np.outer(X, k[:, 0]))*amp)@np.exp(1j*np.outer(k[:, 1], X)))
        for it, T in enumerate(Ts):
            g = g0+T*np.cos(X+phi)[:, None]
            for sg in (1, -1):
                lab, nl = label(sg*g > 0); cnt = np.bincount(lab.ravel(), minlength=nl+1); sl = find_objects(lab)
                # diameter <= 6.31 implies area <= 31.3 and extent <= 6.31 in both directions
                cand = [i for i in range(1, nl+1) if np.pi*j*j*.75 < cnt[i]*H*H < 34 and max(s.stop-s.start for s in sl[i-1])*H < 7.0]
                if not cand: continue
                c = np.array(center_of_mass(lab > 0, lab, cand))*H; c = c[((c > 7) & (c < Lbox-7)).all(1)]
                if len(c) == 0: continue
                D = diameters(c, th, amp, T, phi); bad += np.isinf(D).sum()
                for ie, e in enumerate(etas): tot[b, it, ie] += (D <= 2*j+e).sum()
        if b % 50 == 49: print('..', b+1, flush=True)
    area = (Lbox-14)**2; nu = tot/area
    print(f'boxes={boxes}, area={area*boxes:.3g}, seed={seed}, candidates without a star-shaped curve: {bad}')
    for ie, e in enumerate(etas):
        n0 = nu[:, 0, ie].mean(); print(f' eta={e}: nu(0)={n0:.4e}+-{nu[:,0,ie].std()/np.sqrt(boxes):.1e}  (count {tot[:,0,ie].sum():.0f})')
        for it, T in enumerate(Ts[1:], 1):
            d = nu[:, it, ie]-nu[:, 0, ie]; q = d.mean()/n0; se = d.std(ddof=1)/np.sqrt(boxes)/n0
            print(f'    T={T}: nu(T)/nu(0)-1 = {q:+.4f}+-{se:.4f};  8(..)/T^4 = {8*q/T**4:+.2f}+-{8*se/T**4:.2f}')
if __name__ == '__main__': run(int(sys.argv[1]), int(sys.argv[2]))
