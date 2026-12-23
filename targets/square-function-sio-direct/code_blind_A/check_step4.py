# Curated by Paata Ivanisvili
# Blind reconstruction A.  Checks of two algebraic steps of Section 7 (and of Lemma 6.1).
# (1) Step 4: psi(x-y) f(x-z) = F1 + F2 on the line, for f = E'', E = g_0 * a, a and psi Gaussians (one term l = 0; psi' is used directly instead of its expansion).
# (2) Step 3: telescoping psi(r/t_m) = 2^-(m+1) psi(r/2t) + sum_{-1<=i<m} 2^-(m-1-i) M(r/t_i), M(r) = psi(2r) - psi(r)/2.
# (3) Lemma 6.1: E = sum g_l * a_l for a smooth bump E; sup |a_l| must decay fast in l.
# usage: python3 check_step4.py
import numpy as np
rng = np.random.default_rng(2)
a = lambda r: np.exp(-1.3*r*r); psi = lambda r: np.exp(-.7*r*r); dpsi = lambda r: -1.4*r*psi(r)
gt = lambda r: np.exp(-4*r*r); dgt = lambda r: -8*r*gt(r); C = np.sqrt(8/np.pi)
k = np.linspace(-6, 6, 601); r = np.linspace(-6, 6, 601); dk = k[1]-k[0]; j, wj = np.polynomial.legendre.leggauss(12); j = (j+1)/2; wj = wj/2
s = np.linspace(-12, 12, 4801); ds = s[1]-s[0]
E = lambda u: np.sum(np.exp(-2*(u-s)**2)*a(s))*ds
f = lambda u: np.sum((16*(u-s)**2-4)*np.exp(-2*(u-s)**2)*a(s))*ds                 # E''
m = 0
for _ in range(20):
    x, y, z = rng.normal(size=3); K, R = np.meshgrid(k, r, indexing='ij')
    F1 = -C*np.sum(a(R)*psi(K)*dgt(y+K-x)*dgt(y+K-R-z))*dk*dk
    P = sum(w*dpsi(x+q*k-y) for q, w in zip(j, wj))
    F2 = C*np.sum(a(R)*(k*dgt(k)*P)[:, None]*dgt(x+K-R-z))*dk*dk
    m = max(m, abs(F1+F2-psi(x-y)*f(x-z)))
print("(1) max |F1 + F2 - psi f| = %.1e" % m)
M = lambda q: psi(2*q)-psi(q)/2; q = np.linspace(-3, 3, 61); e = 0
for mm in range(-1, 9):
    e = max(e, np.max(np.abs(psi(q*2**mm)-2.0**-(mm+1)*psi(q/2)-sum(2.0**-(mm-1-i)*M(q*2.0**i) for i in range(-1, mm)))))
print("(2) telescoping error = %.1e" % e)
J = 4; V = np.array([[4.0**(-i*p) for i in range(J+1)] for p in range(J+1)]); c = np.linalg.solve(V, np.eye(J+1)[0])
N = 2**15; L = 40.0; u = (np.arange(N)-N/2)*L/N; xi = 2*np.pi*np.fft.fftfreq(N, L/N); bump = np.where(np.abs(u) < 4, np.exp(-1/np.maximum(1-(u/4)**2, 1e-12)), 0)
Eh = np.fft.fft(np.fft.ifftshift(bump)); sig = lambda l: 4.0**(-l-1); G = lambda v: np.exp(-v*xi**2/2)
tot = sum(c[i]*G(sig(i)) for i in range(J+1))*Eh; out = []
for l in range(0, 9):
    ml = sum(c[i]*(G(sig(l+1+i)-sig(l+J+1))-G(sig(l+i)-sig(l+J+1))) for i in range(J+1)); al = np.fft.fftshift(np.fft.ifft(ml*Eh).real); out.append(np.max(np.abs(al))); tot = tot+G(sig(l+J+1))*ml*Eh
print("(3) sup |m_l * E|, l = 0..8:", " ".join("%.1e" % v for v in out), "; reconstruction error %.1e" % np.max(np.abs(np.fft.fftshift(np.fft.ifft(tot).real)-bump)))
