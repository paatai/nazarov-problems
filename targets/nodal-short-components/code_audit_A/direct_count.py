# Hostile audit A, test 3. Direct count of short nodal components of the random plane wave, with and without a small plane wave.
# No critical points, no indices, no modes: g(y)=M^{-1/2} sum_m (xi_m cos(k_m y)+eta_m sin(k_m y)), |k_m|=1, M equally spaced directions
# (covariance J_0 up to a negligible error in the box). Count the components of {g + T cos(y_1+phi) = 0} with weight chi_eta(length),
# the length computed from the exact field: Newton's method on 48 rays from the centre of the component.
# Output: nu_eta(T) per unit area and 8(nu(T)/nu(0)-1)/T^4, which tends to 3 b_eta/nu_eta(0) as T -> 0.
# Usage: python3 direct_count.py boxes seed
import sys, numpy as np
from scipy.ndimage import label, find_objects, center_of_mass
from scipy.special import jn_zeros
j = jn_zeros(0, 1)[0]; H = .3; NX = 700; M = 420; Lbox = H*NX
Ts = (0., .3, .5, .7, 1.); etas = (.3, .6, 1., 1.5)
def chi(s, eta): return np.clip((2*np.pi*j+eta-s)/(eta/2), 0, 1)
def lengths(cent, th_dirs, k, amp, T, phi):
    # cent: (N,2); field and gradient by direct summation, rays from the centres
    N = len(cent); nr = 48; al = 2*np.pi*np.arange(nr)/nr; u = np.stack([np.cos(al), np.sin(al)], -1)
    def F(p):
        ph = p@k.T; e = np.exp(1j*ph); v = np.real(e@amp); gx = np.real(e@(1j*amp[:, None]*k))
        c = p[..., 0]+phi; v = v+T*np.cos(c); gx[..., 0] -= T*np.sin(c); return v, gx
    v0, _ = F(cent); r = np.full((N, nr), j); ok = np.ones(N, bool)
    # first zero on each ray: march outwards on a grid of step .15, then Newton
    s = np.arange(.15, 5.4, .15); P = cent[:, None, None]+s[None, None, :, None]*u[None, :, None]
    vals = F(P)[0]*np.sign(v0)[:, None, None]; neg = vals < 0; ok &= neg.any(-1).all(-1); r = s[np.argmax(neg, -1)]-.075
    for _ in range(12):
        p = cent[:, None]+r[..., None]*u; v, g = F(p); d = (g*u).sum(-1); st = v/np.where(np.abs(d) < 1e-6, 1e-6, d); r = r-np.clip(st, -.15, .15)
    ok &= (np.abs(st) < 1e-7).all(-1)
    x = r*np.exp(1j*al); m = np.fft.fftfreq(nr, 1/nr); pad = 8*nr; hx = np.fft.fft(x, axis=1); z = np.zeros((N, pad), complex)
    ix = np.fft.fftfreq(nr, 1/nr).astype(int) % pad; z[:, ix] = 1j*m*hx; dx = np.fft.ifft(z, axis=1)*8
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
                L = lengths(c, th, k, amp, T, phi); bad += np.isinf(L).sum()
                for ie, e in enumerate(etas): tot[b, it, ie] += chi(L, e).sum()
    area = (Lbox-12)**2; nu = tot/area
    print(f'boxes={boxes}, area={area*boxes:.3g}, seed={seed}, candidates without a star-shaped loop: {bad}')
    for ie, e in enumerate(etas):
        n0 = nu[:, 0, ie].mean(); print(f' eta={e}: nu(0)={n0:.4e}+-{nu[:,0,ie].std()/np.sqrt(boxes):.1e}  (weighted count {tot[:,0,ie].sum():.0f})')
        for it, T in enumerate(Ts[1:], 1):
            d = nu[:, it, ie]-nu[:, 0, ie]; q = d.mean()/n0; se = d.std(ddof=1)/np.sqrt(boxes)/n0
            print(f'    T={T}: nu(T)/nu(0)-1 = {q:+.4f}+-{se:.4f};  8(..)/T^4 = {8*q/T**4:+.2f}+-{8*se/T**4:.2f}')
if __name__ == '__main__': run(int(sys.argv[1]), int(sys.argv[2]))
