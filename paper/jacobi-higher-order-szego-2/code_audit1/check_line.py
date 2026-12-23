# Curated by Paata Ivanisvili
# Audit 1, numerical checks for Sections 1.3, 1.7, 5-7 (evidence only).  Mean energies of periodic coefficient sequences; H_A for finitely supported ones.
import numpy as np
from math import comb
from numpy.polynomial import polynomial as Po
rng = np.random.default_rng(2)
semic = lambda k: 0 if k % 2 else 2*comb(k, k//2)/(k//2+1)              # (1/pi) int t^k sqrt(4-t^2) dt
def phi_c(A):                                                           # (5.1)
    A = np.array(A, float); d = np.zeros(len(A)+1); d[1:] = A
    for k in range(1, len(A)):
        for j in range(k): d[j] -= A[k]*semic(k-1-j)
    return Po.polyint(d), sum(A[k]*semic(k) for k in range(len(A)))
def poly(Phi, M):
    R = np.zeros_like(M)
    for a in Phi[::-1]: R = R@M+a*np.eye(len(M))
    return R
def HA(p, q, A):
    Phi, c = phi_c(A); pad = len(Phi)+2; n = len(q)+2*pad; Q = np.zeros(n); Q[pad:pad+len(q)] = q; P = np.ones(n+1); P[pad:pad+len(p)] = p
    J = np.diag(Q)+np.diag(P[1:n], 1)+np.diag(P[1:n], -1); J0 = np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1); return np.trace(poly(Phi, J)-poly(Phi, J0))-c*np.sum(np.log(P[1:n]))
def energy(x, A):                                                       # mean of t_k(J_x) for periodic x (even period); complex x allowed
    Phi, c = phi_c(A); L = len(x); N = L//2
    while N <= len(Phi)+1: N += L//2
    p = np.array([1+x[2*n % L]/2 for n in range(N)]); q = np.array([x[(2*n+1) % L] for n in range(N)]); J = np.diag(q).astype(complex); J0 = np.zeros((N, N), complex)
    for n in range(N): J[n-1, n] += p[n]; J[n, n-1] += p[n]; J0[n-1, n] += 1; J0[n, n-1] += 1
    e = (np.trace(poly(Phi, J)-poly(Phi, J0))-c*np.sum(np.log(p)))/N; return e if np.iscomplexobj(x) else e.real
def gamma(g, r):                                                        # (1.6): x_{2n}, x_{2n+1} for n in r
    x = []
    for n in r: x += [2*(np.sqrt((1-g(2*n-3))*(1-g(2*n-2)**2)*(1+g(2*n-1)))-1), (1-g(2*n-1))*g(2*n)-(1+g(2*n-1))*g(2*n-2)]
    return np.array(x)
Gper = lambda al: gamma(lambda i: al[i % len(al)], range(len(al)//2))
def B(om, am, j): s = sum(a/np.tan(o/2)*np.exp(1j*o*j) for o, a in zip(om, am)); t = sum(a*np.tan(o/2)*np.exp(1j*o*j) for o, a in zip(om, am)); return ((s**2+(-1.0)**j*t**2)/8).real
def zeros(o, mu):
    A = np.array([1.0])
    for a, m in zip(o, mu): A = Po.polymul(A, Po.polypow([-2*np.cos(a), 1], m))
    return A
# Lemma 5.3, circle side through the local terms of Section 2.2
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_circle.py')).read().split("Wv = lambda")[0]; ns = {}; exec(src, ns)
def WA(A):
    M = len(A)-1; tot = np.zeros(2*(M+2)+1, complex); pw = np.array([1.0])
    for a in A: t = np.convolve(pw, [-1.0, 0, 2.0, 0, -1.0]); m = (len(t)-1)//2; tot[M+2-m:M+2+m+1] += a*t; pw = np.convolve(pw, [1.0, 0, 1.0])
    return {j: tot[j+M+2] for j in range(-M-2, M+3)}
for A in (Po.polymul(Po.polypow([-0.7, 1], 4), Po.polypow([0.4, 1], 2)), [0, 0, 0, 0, 1.0], Po.polymul(Po.polypow([-1.2, 1], 2), [1.3, 0.2, 1])):
    al = 0.5*rng.uniform(-1, 1, 7); x = gamma(lambda i: al[i] if 0 <= i < 7 else 0.0, range(-2, 7)); W = WA(A); e = np.concatenate([al, np.zeros(max(W)+1)])
    print('Lemma 5.3: H_A(Gamma(alpha)) = %.12f, H_W(alpha)/2 = %.12f' % (HA(1+x[0::2]/2, x[1::2], A), sum(ns['h'](e[n:n+max(W)+1], W) for n in range(7))/2))
print('Theorem 2 / Corollary 1.1: mean energy of 2Re xi + lam*B(xi), xi = eps*zeta*e^{i theta j}, eps = 0.08, 0.04 and the exponent (6 only for lam = 1)')
for k, P in ((1, 10), (1, 6), (3, 14), (1, 8)):
    t = 2*np.pi*k/P; j = np.arange(P); z = 0.8*np.exp(0.7j); r = []
    for lam in (1.0, 0.8): e = [energy(2*np.real(s*z*np.exp(1j*t*j))+lam*B([t, -t], [s*z, s*np.conj(z)], j), zeros([t], [4])) for s in (0.08, 0.04)]; r.append('lam=%.1f: %.2e %.2e (%.2f)' % (lam, e[0], e[1], np.log2(e[0]/e[1])))
    print('   theta = 2pi*%d/%d  %s' % (k, P, '  '.join(r)))
print('Lemma 6.2: derivative of the mean energy at Gamma(alpha) in the directions r=1 and r=(-1)^j, t = 0.04, 0.02, 0.01 (order t^4 or smaller at resonances of type 2)')
for o, mu, P in (([np.pi/3], [4], 6), ([2*np.pi/5, np.pi/5], [4, 4], 10), ([np.pi/6, 2*np.pi/3], [4, 4], 12), ([np.pi/4, np.pi/2], [4, 4], 8)):
    j = np.arange(P); A = zeros(o, mu)
    for s in (np.ones(P), (-1.0)**j):
        v = [energy(Gper(2*np.real(sum(t*0.7*np.exp(1j*(0.4+i+a*j)) for i, a in enumerate(o))))+1e-30j*s, A).imag/1e-30 for t in (0.04, 0.02, 0.01)]; print('   theta/pi =', np.round(np.array(o)/np.pi, 3), 'r = %-6s' % ('1' if s[1] > 0 else '(-1)^j'), ' '.join('%.2e' % u for u in v), ' exponents', np.round(np.log2(np.abs(np.array(v[:-1])/np.array(v[1:]))), 2))
# Section 1.7(1): one zero 2cos(pi/5) of multiplicity 6.  alpha = 2Re(z e^{i th j}) - Re(z^3 e^{3 i th j})/(2 sin^2 th) (companion paper, Theorem 6) has energy O(|z|^8).
# The cubic terms of x = Gamma(alpha) outside +-theta are removed by a QUADRATIC expression B~ = B + (free symbol values at the pairs (theta, 2theta), (theta, 0)).
P = 10; t = 2*np.pi/P; j = np.arange(P); al = lambda z: 2*np.real(z*np.exp(1j*t*j))-np.real(z**3*np.exp(3j*t*j))/(2*np.sin(t)**2); A6 = zeros([t], [6])
e = [energy(Gper(al(s*np.exp(0.7j))), A6) for s in (0.08, 0.04)]; print('Section 1.7(1): energy of Gamma(alpha) for multiplicity 6: %.2e %.2e (exponent %.2f)' % (e[0], e[1], np.log2(e[0]/e[1])))
F = lambda x: np.fft.fft(x)/P; es = np.linspace(0.004, 0.05, 10); C = np.linalg.lstsq(np.vander(es, 10, increasing=True), np.array([F(Gper(al(s+0j))) for s in es]), rcond=None)[0]; x1, x2, x3 = C[1], C[2], C[3]; b = {}
for l in (1, 9):
    for m in (1, 9): u, v = [2*np.pi*(i if i < 5 else i-P)/P/2 for i in (l, m)]; b[l, m, 0] = 1/np.tan(u)/np.tan(v)/8; b[l, m, 1] = np.tan(u)*np.tan(v)/8
b[1, 2, 0] = x3[3]/(x1[1]*x2[2]); b[1, 2, 1] = x3[8]/(x1[1]*x2[2]); b[1, 0, 1] = x3[6]/(x1[1]*x2[0])
for (l, m, k) in ((1, 2, 0), (1, 2, 1), (1, 0, 1)): b[-l % P, -m % P, k] = np.conj(b[l, m, k])
def Bt(x):
    X = F(x); out = np.zeros(P, complex)
    for (l, m, k), v in b.items(): out[(l+m+5*k) % P] += v*X[l]*X[m]
    return np.real(np.fft.ifft(out)*P)
for ph in (0.0, 0.7, 2.1):
    r = []
    for s in (0.04, 0.02, 0.01): x = Gper(al(s*np.exp(1j*ph))); y = F(x-Bt(x)); y[1] = y[9] = 0; r.append(np.max(np.abs(y)))
    print('   x - B~(x) outside the frequencies +-theta, phase %.1f: %s, exponents %s' % (ph, ' '.join('%.1e' % v for v in r), np.round(np.log2(np.array(r[:-1])/np.array(r[1:])), 2)))
