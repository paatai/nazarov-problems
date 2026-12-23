# Hostile audit A, test 2. The true law of the modes at a critical point inside a component of length <= 2 pi j + eta (weight chi_eta(length)),
# by importance sampling: proposal = law (6.1) with t = c*eta and independent uniform phases; weight = chi_eta(exact length of the loop).
# The loop {r(th)}: J_0(r)+sum_{k>=2} 2 Re(s_k e^{ik th})J_k(r)=0, s_k=a_k/a_0, Newton on 48 rays, length by trigonometric interpolation.
# Output: exact length minus 2 pi j against Q = sum mu_k|s_k|^2; the second-order coefficient (must be 0); 3 b_eta/nu_eta(0) from :X^4: (no use of
# independence of the phases); nu_eta(T)/nu_eta(0)-1 for T=.5,.7,1 (to be compared with direct_count.txt).
# Usage: python3 -u exact_loops.py sweeps
import sys, numpy as np
from scipy.special import jv, jvp
from law_of_modes import gibbs, mu, j
NR = 48; al = 2*np.pi*np.arange(NR)/NR; TAB = np.linspace(0, 6.2, 6201)
def loop(s, ks):
    JT = np.array([jv(k, TAB) for k in ks]); DT = np.array([jvp(k, TAB) for k in ks]); J0 = jv(0, TAB); J1 = jv(1, TAB)
    co = 2*np.real(s[:, :, None]*np.exp(1j*np.outer(ks, al))[None]); r = np.full((len(s), NR), j)
    def tab(A, r): x = np.clip(r, 0, 6.19)*1000; i = x.astype(int); f = x-i; return A[..., i]*(1-f)+A[..., i+1]*f
    # first zero on each ray
    g = np.arange(.1, 5.8, .1); v = jv(0, g)[None, None]+np.einsum('nkr,ks->nrs', co, np.array([jv(k, g) for k in ks])); neg = v < 0
    ok = neg.any(-1).all(-1); r = g[np.argmax(neg, -1)]-.05
    for _ in range(9):
        F = tab(J0, r)+np.einsum('nkr,knr->nr', co, tab(JT, r)); D = -tab(J1, r)+np.einsum('nkr,knr->nr', co, tab(DT, r))
        st = F/np.where(np.abs(D) < 1e-6, 1e-6, D); r = r-np.clip(st, -.1, .1)
    ok &= (np.abs(st) < 1e-6).all(-1)
    x = r*np.exp(1j*al); m = np.fft.fftfreq(NR, 1/NR); pad = 8*NR; z = np.zeros((len(s), pad), complex); z[:, m.astype(int) % pad] = 1j*m*np.fft.fft(x, axis=1)
    return np.where(ok, np.abs(np.fft.ifft(z, axis=1)*8).mean(1)*2*np.pi, np.inf)
def run(eta, c, n1, sweeps, rng):
    ks, m, a, R = gibbs(c*eta, n1, sweeps, rng); S, Ch = a.shape; a = a.ravel()*rng.choice([-1., 1.], S*Ch); R = R.reshape(S*Ch, -1)
    z = np.sqrt(R)*np.exp(2j*np.pi*rng.random(R.shape)); s = z/a[:, None]; Q = (R@m)/a**2
    ex = np.concatenate([loop(q, ks) for q in np.array_split(s, max(1, len(s)//4000))])-2*np.pi*j
    w = np.clip((eta-ex)/(eta/2), 0, 1); w[~np.isfinite(ex)] = 0; on = w > 0
    print(f'eta={eta:g} (proposal t={c}*eta, modes 2..{n1}, {len(w)} samples, mean weight {w.mean():.3f}); exact excess/Q on the event: min {(ex[on]/Q[on]).min():.4f}, median {np.median(ex[on]/Q[on]):.4f}, max {(ex[on]/Q[on]).max():.4f}; largest Q/t on the event {(Q[on]/(c*eta)).max():.3f}')
    # average over 12 phases phi and over 12 rotations of the loop about 0 (the length is invariant)
    on = np.where(on)[0]; aa = a[on]; zz = z[on]; x2 = x4 = 0; et = {T: 0 for T in (.5, .7, 1.)}; off = rng.random(len(on))*2*np.pi/12
    for q in range(12):
        zr = np.real(zz*np.exp(1j*np.outer(off+2*np.pi*q/12, ks)))
        for p in 2*np.pi*(np.arange(12)+.5)/12:
            wk = np.cos(p+ks*np.pi/2); X = aa*np.cos(p)+2*(zr@wk); Y = np.cos(p)**2/2+np.sin(p)**2+(wk**2).sum()
            x2 = x2+(X*X-2*Y)/144; x4 = x4+(X**4-12*X*X*Y+12*Y*Y)/144
            for T in et: et[T] = et[T]+np.exp(T*X-T*T*Y)/144
    def full(v): f = np.zeros(S*Ch); f[on] = v; return f
    X2 = full(x2); X4 = full(x4); ET = {T: full(v) for T, v in et.items()}
    W = w.reshape(S, Ch)
    def ratio(f):   # ratio estimator, error from the independent chains
        A = (w*f).reshape(S, Ch).mean(0); B = W.mean(0); q = A.sum()/B.sum(); return q, np.std(A-q*B, ddof=1)/np.sqrt(Ch)/B.mean()
    o = ratio(X2); b = ratio(X4/3); print(f'   second-order coefficient {o[0]:+.3f}+-{o[1]:.3f};  3b/nu = {b[0]:+.2f}+-{b[1]:.2f};  E|a_0|^2 = {ratio(a*a)[0]:.2f}')
    print('   nu(T)/nu(0)-1: '+', '.join(f'T={T}: {ratio(v)[0]-1:+.4f}+-{ratio(v)[1]:.4f}' for T, v in ET.items()))
if __name__ == '__main__':
    rng = np.random.default_rng(11); sw = int(sys.argv[1])
    for eta, c, n1 in ((1.5, 1.25, 12), (1., 1.25, 12), (.6, 1.25, 12), (.3, 1.2, 12), (.1, 1.15, 12), (.03, 1.12, 13), (.01, 1.1, 14), (.001, 1.05, 14)): run(eta, c, n1, sw, rng)
