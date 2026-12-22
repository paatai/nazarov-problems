# Curated by Paata Ivanisvili
# Paper audit of "Shock profiles of the Boltzmann equation at every Mach number", Appendix A (every profile): tests of single estimates.
# Samples only; no proof uses them. Numbers in brackets: the claim in the paper.
import numpy as np
rng = np.random.default_rng(378)
mu, wm = np.polynomial.legendre.leggauss(400); ph = 2*np.pi*(np.arange(64)+.5)/64
Th = lambda N, z: N*z/(N+z); Ph = lambda N, z: z*z/(N+z); La = lambda N, z: N*z*z/(N+z)**2
h = lambda N, z: z**1.5/(N+z)
H = lambda N, z: 2*np.sqrt(z)-2*np.sqrt(N)*np.arctan(np.sqrt(z/N))                      # int_0^z h_N(t) dt/t
chi = lambda N, z: h(N, z)+2*H(N, z)
def unit(): x = rng.normal(size=3); return x/np.linalg.norm(x)
def pair(lo=-6, hi=6):
    v = unit()*np.exp(rng.uniform(lo, hi)); w = unit()*np.exp(rng.uniform(lo, hi))
    if rng.random() < .3: w = rng.choice([-1, 1])*v+unit()*np.linalg.norm(v)*np.exp(rng.uniform(-6, 0))
    return (v, w) if v@v >= w@w else (w, v)

worst7, worst9, worst10 = 9., 9., 9.
for _ in range(20000):                                                                  # Section A.2 and (A.10), exact law of |v'|^2
    v, w = pair(); N = np.exp(rng.uniform(0, 12)); z, zs = v@v, w@w; S = z+zs; a = np.linalg.norm(v-w)*np.linalg.norm(v+w)/2
    E = lambda f: (wm*f(np.maximum(S/2+a*mu, 0))).sum()
    P52 = lambda t: np.where(t <= N, t**.75, N**.25*np.sqrt(t))
    worst7 = min(worst7, (E(P52)-8/7*P52(z))/P52(z)); I = E(lambda t: Th(N, t))-Th(N, z)-Th(N, zs)
    worst10 = min(worst10, (I-La(N, z)/3+4*z*zs/(N+z))/(La(N, z)+z*zs/(N+z)))
    if zs <= min(z, N)/100: worst9 = min(worst9, I/La(N, z))
print('A.2: min of (E[psi(v\')+psi(v*\')]-(8/7)psi(v))/psi(v) = %.4f [>=0]' % worst7)
print('(A.10): min of normalized (left side - right side) = %.5f [>=0]; case z*<=min(z,N)/100: min I/Lambda_N = %.4f [>=1/6]' % (worst10, worst9))

e12, c13a, c13b, c13c = 0, 0, 0, 0
for _ in range(4000):                                                                   # (A.12), (A.13)
    N, z = np.exp(rng.uniform(0, 14)), np.exp(rng.uniform(-8, 20)); t = z*((mu+1)/2)**2; dt = z*(mu+1)/2*wm
    e12 = max(e12, abs(chi(N, z)-2/z**2*(t*chi(N, t)*dt).sum()-Ph(N, z)/np.sqrt(z))/chi(N, z)); d = 1e-4
    c13a = max(c13a, (chi(N, z)+abs(chi(N, z*(1+d))-chi(N, z*(1-d)))/(2*d))/(z**1.5/(N+z)))
    n = (chi(N*(1+d), z)-chi(N*(1-d), z))/(2*d); c13b = max(c13b, abs(n)/min(z**1.5/N, np.sqrt(N))); c13c = max(c13c, n/np.sqrt(N))
print('(A.12): largest relative defect %.1e [0]' % e12)
print('(A.13): sup of the two ratios %.3f, %.3f [bounded]; largest N d/dN chi_N / N^(1/2) = %.1e [<=0]' % (c13a, c13b, c13c))

c14, m0 = 0, 0
for _ in range(6000):                                                                   # g I[xi chi_{N,M}] = -xi(phi_N-phi_M) + error (Step 3)
    v, w = pair(-4, 7); N = np.exp(rng.uniform(0, 10)); M = N*np.exp(rng.uniform(0, 6)); z = v@v
    if rng.random() < .3: w = w*1e-6
    X = lambda t: chi(N, t)-chi(M, t); k = (v-w)/np.linalg.norm(v-w); e = unit(); p = e-(e@k)*k; p /= np.linalg.norm(p); q = np.cross(k, p); V = (v+w)/2; g = np.linalg.norm(v-w); s = np.sqrt(1-mu**2)
    def mean(sg):
        u = V[:, None, None]+sg*g/2*(k[:, None, None]*mu[None, :, None]+s[None, :, None]*(p[:, None, None]*np.cos(ph)+q[:, None, None]*np.sin(ph))); return (wm/2*(u[0]*X((u**2).sum(0))).mean(1)).sum()
    err = abs(g*(mean(1)+mean(-1)-v[0]*X(z)-w[0]*X(w@w))+v[0]*(Ph(N, z)-Ph(M, z)))
    if np.linalg.norm(w) > 1e-4*np.linalg.norm(v): c14 = max(c14, err/(np.linalg.norm(w)*z*z/(N+z)))
    else: m0 = max(m0, err/(z*z/(N+z)*np.sqrt(z)))
print('Step 3 of Lemma A.1: sup of error/(|v*| z^2/(N+z)) = %.2f [bounded]; error for v* close to 0, relative %.1e [0]' % (c14, m0))

r = 9.
for z in np.exp(np.linspace(0, 30, 200)):                                               # Section A.4, first paragraph (N_0=1)
    N = np.exp(np.linspace(0, 60, 60001)); r = min(r, np.trapezoid(N**(-7/8)*La(N, z)*N, np.log(N))/z**(9/8))
print('A.4: min over z of int_1^inf N^(-7/8) Lambda_N(z) dN / z^(9/8) = %.3f [>=1/9]' % r)
B = [0, 1., 1.]; C3 = 1.
for k in range(3, 400): B.append(C3*sum(B[i]*B[k-i] for i in range(1, k))+C3*B[k-1])
C4 = max(k*k*sum(1/(i*(k-i))**2 for i in range(1, k)) for k in range(2, 2000)); w0 = 1/(2*C3*C4); K0 = max(8*C3, B[1]/w0, np.sqrt(4*B[2]/w0))
print('A.4 (4): recursion with C_3=1, B_1=B_2=1: C_4 = %.3f, K_0 = %.2f, max B_k k^2/(omega_0 K_0^k) = %.3f [<=1]; true growth rate %.2f' % (C4, K0, max(np.exp(np.log(B[k])-np.log(w0)-k*np.log(K0)+2*np.log(k)) for k in range(1, 400)), B[399]/B[398]))

# ---- the stronger form of Theorem 5 (optional diff): (vi) in A.1 and the inequality for the flux W of |v|^4, for random symmetric gases in the units j=P=1
w6, w4, dmax = 9., -9., 0.
ang = 2*np.pi*(np.arange(48)+.5)/48
for _ in range(1500):
    n = rng.integers(3, 40); w = np.exp(rng.uniform(-6, 6, n)); s = np.exp(rng.uniform(-5, 3, n)); th = np.arccos(rng.uniform(-1, 1, n)); x, p = s*np.cos(th), s*np.sin(th)
    if rng.random() < .5: k = rng.random(n) < .5; x[k] *= .01; p[k] *= .01; w[k] *= np.exp(rng.uniform(0, 8))              # dense cold part
    j = (w*x).sum(); x = x*np.sign(j); j = abs(j); P = (w*x*x).sum(); la, m = j/P, P/j**2; x, p, w = x*la, p*la, w*m; z = x*x+p*p; rho = w.sum(); dmax = max(dmax, rho)
    pp = (p[:, None]*p[None, :])[:, :, None]*np.cos(ang); S = (z[:, None]+z[None, :])[:, :, None]; xx = (x[:, None]*x[None, :])[:, :, None]
    g = np.sqrt(np.maximum(S-2*xx-2*pp, 0)); V = np.sqrt(np.maximum(S+2*xx+2*pp, 0))/2; r = g/2; mm = abs((x[:, None]+x[None, :])/2)[:, :, None]
    Ex = 2*np.where(mm >= r, mm, (mm**2+r**2)/(2*np.maximum(r, 1e-300))); ww = w[:, None]*w[None, :]; m2, m3 = (w*z).sum(), (w*z**1.5).sum()
    prod = (ww*(g*(Ex-(abs(x)[:, None]+abs(x)[None, :])[:, :, None])).mean(2)).sum()/(2*rho); w6 = min(w6, (prod-(m2/4-1/(4*rho)-2))/(m2+1))
    E4 = 2*((S/2)**2+(2*r*V)**2/3); W = (ww*(g*(E4-(z[:, None]**2+z[None, :]**2)[:, :, None])).mean(2)).sum()/(2*rho); al = (g.mean(2)*w[None, :]).sum(1)/rho
    w4 = max(w4, (W+(al*z*z*w).sum()/3-4/(3*rho)*m2*m3)/((al*z*z*w).sum()+m2*m3/rho))
print('stronger form, (vi): min of (production of |xi| - (m_2/4-1/(4 rho)-2))/(m_2+1) = %.4f [>=0]; W\' minus its bound, normalized, max %.4f [<=0]; largest density in the samples %.1e' % (w6, w4, dmax))
