# Curated by Paata Ivanisvili
"""Failure of condition (1.2) of constructor_A2.md: one missing index, J={0..k-1}\\{k-m}, k>m; dist_t^2 = 1+|phi_t^(m)|^2/sum_{j<m}|phi_t^(j)|^2, phi_t=1/delta_t.
The smooth example of Section 3 of the audit: a=G on the arc F; h outer, |h|=1 on F_0, =eps outside F_1, F_0 c F_1 c F; chi=1 on F_1, supp chi in F;
phi_{sa} a psi = theta G e^{s(G-1)} chi h, density a(1+Re(zeta^m psi)) <= G(1+theta), s=1/(theta G eps).
(1) limit m->infinity: V(t)=1+t^2|int Y_t|^2/(int e^{2t(a-1)}+t^2|P_-Y_t|^2), Y_{s+u}=e^{uH}Y_s, eps^{-g}=e^{l(G-1)}, h(0)=eps^{1-g}.
(2) finite m: dist_s and dist_{s+l} from the power series of phi_t, no limit."""
import numpy as np
N = 1 << 15; th = 2*np.pi*(np.arange(N)+.5)/N-np.pi; ez = np.exp(1j*th); fr = np.fft.fftfreq(N, 1/N); sh = np.exp(-1j*fr*th[0])
cf = lambda x: np.fft.fft(x)/N*sh
def ana(x): c = cf(x); c[fr > 0] *= 2; c[fr < 0] = 0; return np.fft.ifft(c*N/sh)           # x^(0)+2 sum_{q>0} x^(q) z^q
def bump(r0, r1):                                      # 1 for |theta|<pi r0, 0 for |theta|>pi r1, smooth
    x = np.clip((np.pi*r1-np.abs(th))/(np.pi*(r1-r0)), 1e-12, 1-1e-12); return 1/(1+np.exp(1/x-1/(1-x)))
def setup(G, f, th0, eps):                             # a, H, h, chi
    B = bump(f, 1.25*f); m1 = B.mean(); a0 = (1-m1*G)/(1-m1); a = a0+(G-a0)*B; H = ana(a)-1; L = bump(.55*f, .8*f); h = np.exp(np.log(eps)*(1-0)+0j)*np.exp(-np.log(eps)*ana(L)); return a, H, h, bump(.85*f, .98*f), L.mean(), a0
def V(s, u, h, chi, a, H, G, th0):                     # divided by e^{2s(G-1)}; Y=theta G chi h e^{uH}, and h e^{uH} is analytic with the value h(0) at 0
    Z = th0*G*(1-chi)*h*np.exp(u*H); c = cf(Z); t = s+u; h0 = th0*G*np.exp(np.mean(np.log(np.abs(h)))); return 1+t*t*abs(h0-c[0])**2/(np.mean(np.exp(2*t*(a-1)-2*s*(G-1)))+t*t*np.sum(np.abs(c[fr < 0])**2))
for G, f, th0 in ((1.8, .45, .1), (3.2, .25, .2), (6., .13, .3)):
    g = bump(.55*f, .8*f).mean()
    for l in (1, 2, 4, 8):
        eps = np.exp(-l*(G-1)/g)
        if eps < 1e-300: continue
        a, H, h, chi, g, a0 = setup(G, f, th0, eps); s = 1/(th0*G*eps)
        print("(1) Gamma'=%.1f |F|=%.2f a0=%.2f l=%d: s=%.1e, log(dist_s/dist_{s+l})=%.2f; trivial bound (Gamma'-1)l=%.2f" % (G, f, a0, l, s, .5*np.log(V(s, 0, h, chi, a, H, G, th0)/V(s, l, h, chi, a, H, G, th0)), (G-1)*l), flush=True)
def series(c, m, sc):
    d = np.zeros(m+1, complex); d[0] = sc; q = np.arange(1, m+1); qc = q*c[1:m+1]
    for j in range(1, m+1): d[j] = np.dot(qc[:j], d[j-1::-1][:j])/j
    return d
G, f, th0 = 3.2, .25, .2
for l, s in ((.4, 60.), (.6, 150.), (.8, 150.)):
    eps = 1/(th0*G*s); a, H, h, chi, g, a0 = setup(G, f, th0, eps); psi = th0*chi*h*np.exp(-1j*s*np.imag(H)); lim = .5*np.log(V(s, 0, h, chi, a, H, G, th0)/V(s, l, h, chi, a, H, G, th0)); o = []
    for m in (2000, 4000, 8000):
        rho = a*(1+np.real(ez**m*psi)); rho /= rho.mean(); c = cf(rho); r = []
        for t in (s, s+l): D = series(2*t*c[:m+1], m, np.exp(-t*(G-1))); r.append(1+abs(D[m])**2/np.sum(np.abs(D[:m])**2))
        o.append(.5*np.log(r[0]/r[1]))
    print("(2) density between %.2f and %.2f, l=%.1f, s=%.0f: log(dist_s/dist_{s+l}): limit %.4f; m=2000,4000,8000: %s; dist_s=%.2f" % (rho.min(), rho.max(), l, s, lim, " ".join("%.4f" % x for x in o), np.sqrt(r[0])), flush=True)
