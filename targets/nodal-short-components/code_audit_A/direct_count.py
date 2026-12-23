# Hostile audit A, test 3. Direct count of short nodal components of the random plane wave, with and without a small plane wave.
# No critical points, no indices, no modes: g(y)=M^{-1/2} sum_m (xi_m cos(k_m y)+eta_m sin(k_m y)), |k_m|=1, M equally spaced directions
# (covariance J_0 up to a negligible error in the box). Count the components of {g + T cos(y_1+phi) = 0} with weight chi_eta(length),
# the length computed from the exact field: Newton's method on 48 rays from the centre of mass of the component.
# Output: nu_eta(T) per unit area and 8(nu(T)/nu(0)-1)/T^4, which tends to 3 b_eta/nu_eta(0) as T -> 0.
# Usage: python3 direct_count.py boxes seed
import sys, numpy as np
from scipy.ndimage import label, find_objects, center_of_mass
from scipy.special import jn_zeros, jv, jvp
j = jn_zeros(0, 1)[0]; H = .3; NX = 700; M = 420; Lbox = H*NX
Ts = (0., .5, .7, 1.); etas = (.3, .6, 1., 1.5)
def chi(s, eta): return np.clip((2*np.pi*j+eta-s)/(eta/2), 0, 1)
KM = 20; TAB = np.linspace(0, 6.2, 6201); JT = np.array([jv(n, TAB) for n in range(KM+1)]); DT = np.array([jvp(n, TAB) for n in range(KM+1)])
def tab(A, r): x = np.clip(r, 0, 6.19)*1000; i = x.astype(int); f = x-i; return A[:, i]*(1-f)+A[:, i+1]*f
def lengths(cent, th_dirs, amp, T, phi):
    # exact field near the centres by its Fourier-Bessel expansion (modes |n| <= 20; J_21(5.4) < 1e-10): f = a_0 J_0 + sum 2 Re(a_n e^{i n al}) J_n(r)
    N = len(cent); nr = 48; al = 2*np.pi*np.arange(nr)/nr; n = np.arange(KM+1)
    k = np.stack([np.cos(th_dirs), np.sin(th_dirs)], -1); e = np.exp(1j*(cent@k.T))*amp
    P = e@(1j**n*np.exp(-1j*np.outer(th_dirs, n))); Q = np.conj(e)@(((-1j)**n)*np.exp(-1j*np.outer(th_dirs, n))); a = (P+Q)/2   # modes of Re(sum amp e^{ik.y})
    c = cent[:, 0]+phi; a = a+T/2*(np.exp(1j*c)[:, None]*1j**n+np.exp(-1j*c)[:, None]*(-1j)**n)
    co = 2*np.real(a[:, :, None]*np.exp(1j*np.outer(n, al))[None]); co[:, 0] /= 2   # (N, KM+1, nr)
    sg = np.sign(a[:, 0].real); s = np.arange(.1, 5.8, .1); vals = np.einsum('nkr,ks->nrs', co, np.array([jv(m, s) for m in n]))*sg[:, None, None]
    neg = vals < 0; ok = neg.any(-1).all(-1); r = s[np.argmax(neg, -1)]-.05
    for _ in range(10):
        v = np.einsum('nkr,knr->nr', co, tab(JT, r)); d = np.einsum('nkr,knr->nr', co, tab(DT, r)); st = v/np.where(np.abs(d) < 1e-6, 1e-6, d); r = r-np.clip(st, -.1, .1)
    ok &= (np.abs(st) < 1e-6).all(-1)
    x = r*np.exp(1j*al); m = np.fft.fftfreq(nr, 1/nr); pad = 8*nr; hx = np.fft.fft(x, axis=1); z = np.zeros((N, pad), complex)
    z[:, m.astype(int) % pad] = 1j*m*hx; dx = np.fft.ifft(z, axis=1)*8
    return np.where(ok, np.abs(dx).mean(1)*2*np.pi, np.inf)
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
                cand = [i for i in range(1, nl+1) if np.pi*j*j*.75 < cnt[i]*H*H < 30 and max(s.stop-s.start for s in sl[i-1])*H < 7.6]
                if not cand: continue
                c = np.array(center_of_mass(lab > 0, lab, cand))*H; ins = ((c > 6) & (c < Lbox-6)).all(1); c = c[ins]
                if len(c) == 0: continue
                L = lengths(c, th, amp, T, phi); bad += np.isinf(L).sum()
                for ie, e in enumerate(etas): tot[b, it, ie] += chi(L, e).sum()
    area = (Lbox-12)**2; nu = tot/area
    print(f'boxes={boxes}, area={area*boxes:.3g}, seed={seed}, candidates without a star-shaped loop: {bad}')
    for ie, e in enumerate(etas):
        n0 = nu[:, 0, ie].mean(); print(f' eta={e}: nu(0)={n0:.4e}+-{nu[:,0,ie].std()/np.sqrt(boxes):.1e}  (weighted count {tot[:,0,ie].sum():.0f})')
        for it, T in enumerate(Ts[1:], 1):
            d = nu[:, it, ie]-nu[:, 0, ie]; q = d.mean()/n0; se = d.std(ddof=1)/np.sqrt(boxes)/n0
            print(f'    T={T}: nu(T)/nu(0)-1 = {q:+.4f}+-{se:.4f};  8(..)/T^4 = {8*q/T**4:+.2f}+-{8*se/T**4:.2f}')
if __name__ == '__main__': run(int(sys.argv[1]), int(sys.argv[2]))
