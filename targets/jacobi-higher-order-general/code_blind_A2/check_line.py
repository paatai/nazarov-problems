# Curated by Paata Ivanisvili
# Blind reconstruction A2, test 2 (line): H_A(G(alpha)) = H_{W_A}(alpha)/2 for the two-sided Geronimus map G, second order of G = B,
# the vanishing of the quadratic part of grad H_A(G(alpha)), examples for Theorems D, D' and Corollary 2. Evidence only.
import numpy as np, math
from numpy.polynomial import polynomial as P
from check_circle_lib import H
rng = np.random.default_rng(2)
print('Curated by Paata Ivanisvili')

def G(al):
    """al: real, indices 0..n-1 (zero outside). Returns x = dj on indices 0..n+3 (x_{2m} = 2(p_m-1), x_{2m+1} = q_m)"""
    a = np.concatenate([np.zeros(4), al, np.zeros(8)]); A = lambda j: a[j+4]; J = np.arange(0, len(al)+4); x = np.zeros(len(J)); e = J % 2 == 0; j = J[e]
    x[e] = 2*(np.sqrt((1-A(j-3))*(1-A(j-2)**2)*(1+A(j-1)))-1); j = J[~e]; x[~e] = (1-A(j-2))*A(j-1)-(1+A(j-2))*A(j-3); return x

def sc(k): return 0. if k % 2 else math.comb(k, k//2)/(k//2+1)       # (1/2pi) int t^k sqrt(4-t^2) dt
def phi(A):
    """A: coefficients. Phi_A' = zA - (1/pi) int (A(t)-A(z))/(t-z) sqrt(4-t^2) dt ; a_0 = (1/pi) int A sqrt(4-x^2)"""
    d = P.polymul([0, 1], A); r = np.zeros(max(len(A)-1, 1))
    for k in range(1, len(A)):
        for i in range(k): r[i] += A[k]*2*sc(k-1-i)
    return P.polyint(P.polysub(d, r)), sum(A[k]*2*sc(k) for k in range(len(A)))
def HA(x, A):
    """x on indices 0..: H_A of the two-sided matrix J_0+x"""
    Ph, a0 = phi(A); D = len(Ph); n = len(x)//2+1; x = np.append(x, np.zeros(2*n+2-len(x))); pad = 2*D+4; N = n+2*pad
    p = np.ones(N+1); q = np.zeros(N); p[pad:pad+n] += x[0:2*n:2]/2; q[pad:pad+n] = x[1:2*n+1:2]
    def diagpoly(p, q):                                              # diagonal of Ph(J) by banded Horner: band[k] = (J^i)_{n,n+k}
        W = 2*D+1; M = np.zeros((N, W)); M[:, D] = Ph[-1]
        for c in Ph[-2::-1]:
            R = np.zeros_like(M); R += M*0
            # (M J)_{n,m} = M_{n,m-1} p_m + M_{n,m} q_m + M_{n,m+1} p_{m+1}
            idx = np.arange(N)[:, None]+np.arange(-D, D+1)[None]; ok = (idx >= 0) & (idx < N); im = np.clip(idx, 0, N-1)
            R += np.where(ok, M*q[im], 0); R[:, 1:] += np.where(ok[:, 1:], M[:, :-1]*p[im[:, 1:]], 0); R[:, :-1] += np.where(ok[:, :-1], M[:, 1:]*p[np.clip(im[:, :-1]+1, 0, N)], 0)
            R[:, D] += c; M = R
        return M[:, D]
    d = diagpoly(p, q)-diagpoly(np.ones(N+1), np.zeros(N)); return d[D:N-D].sum()-a0*np.log(p[pad:pad+n]).sum()

def WA(A):
    """Fourier coefficients of 4 sin^2(phi) A(2 cos phi)"""
    c = np.array([0.]); pw = np.array([1.])
    for k in A: L = (len(pw)-len(c))//2; c = np.pad(c, max(L, 0))+k*np.pad(pw, max(-L, 0)); pw = np.convolve(pw, [1, 0, 1])
    return np.convolve(c, [-1, 0, 2, 0, -1]).astype(complex)

for name, A in (('(x-0.7)^4', P.polyfromroots([.7]*4)), ('(x-1)^4 (x+1/2)^2', P.polyfromroots([1]*4+[-.5]*2)), ('(x+0.3)^2 (x^2+1)', P.polymul(P.polyfromroots([-.3]*2), [1, 0, 1]))):
    for n in (9, 14):
        al = .5*(rng.random(n)-.5); print('A = %s: H_A(G(alpha)) = %.12f, H_{W_A}(alpha)/2 = %.12f' % (name, HA(G(al), A), H(al, WA(A))/2))

# second order of G against B: alpha = sum of waves c_w e^{iwj}, xi_w = 2i sin w e^{-2iw} alpha_w
w = [.9, 2.1]; c0 = [.3+.4j, -.5+.2j]; j = np.arange(60); wave = lambda s: s*sum(2*(c*np.exp(1j*t*j)).real for c, t in zip(c0, w))
def second(s): return (G(wave(s))+G(-wave(s)))[4:56]/2
s2 = (4*second(5e-3)/(5e-3)**2-second(1e-2)/(1e-2)**2)/3; jj = np.arange(4, 56); Om = [(t, 2j*np.sin(t)*np.exp(-2j*t)*c) for c, t in zip(c0, w)]; Om += [(-t, np.conj(x)) for t, x in Om]
B = (sum(1/np.tan(t/2)*x*np.exp(1j*t*jj) for t, x in Om)**2/8+(-1.)**jj*sum(np.tan(t/2)*x*np.exp(1j*t*jj) for t, x in Om)**2/8).real
print('second-order part of G on two waves against B(xi): max error %.1e (max |B| = %.2f)' % (abs(s2-B).max(), abs(B).max()))

# mixed term <g_2(alpha), r>: alpha = critical waves (one critical point of multiplicity 2), r = slowly varying (frequency 0)
c = np.cos(.9); A = P.polyfromroots([2*c]*4)
def mixed(al, r, e): return (sum(sg*HA(G(e*sa*al)+e*sg*r, A)/4 for sa in (1, -1) for sg in (1, -1))-sum(sg*HA(e*sg*r, A)/2 for sg in (1, -1)))/e**3
for L in (5, 10, 20, 40):
    n = np.arange(12*L); bump = np.exp(-((n-6*L)/L)**2.); al = np.cos(.9*n)*bump; r = np.exp(-((np.arange(12*L+4)-6*L)/L)**2.)
    v = (4*mixed(al, r, .02)-mixed(al, r, .04))/3; print('slow scale L = %2d: <g_2(alpha),r>/sum bump^3 = %.2e (the size without cancellation is about 1; the proof gives O(L^-3))' % (L, v/np.sum(bump**3)))

# Theorem D on the example xi_j = b j^{-s} cos(w j), one zero of multiplicity 4; truncations at n
def bump2(j, waves):
    s1 = sum(1/np.tan(om/2)*2j*xi.imag for om, xi in waves); s2 = sum(np.tan(om/2)*2j*xi.imag for om, xi in waves); return (s1**2/8+(-1.)**j*s2**2/8).real
def example(corr, waves, mult, nmax=60000):
    """waves: (omega, b, s): xi_j = b j^-s e^{i omega j}/2; corr 1: B(xi) added, 0: not, 2: B of each wave alone (cross terms missing)"""
    A = P.polyfromroots([2*np.cos(o) for (o, _, _), m in zip(waves, mult) for _ in range(2*m)]); j = np.arange(1, nmax+1.); x = np.zeros(nmax+1)
    W = [(o, b*j**(-s)*np.exp(1j*o*j)/2) for o, b, s in waves]; x[1:] = sum(2*xi.real for _, xi in W)
    if corr == 1: x[1:] += bump2(j, W)
    if corr == 2: x[1:] += sum(bump2(j, [w]) for w in W)
    return [HA(x[:n], A) for n in (nmax//16, nmax//8, nmax//4, nmax//2, nmax)], x
T = lambda v: ' '.join('%.4f' % t for t in v)
for om in (.9, 2*np.pi/3):
    for corr in (1, 0):
        v, x = example(corr, [(om, .6, .18)], [2]); print('omega = %.3f, xi = 0.6 j^-0.18 cos(omega j), dj = xi + %d*B(xi): H_A of the truncations %s' % (om, corr, T(v)))
        c = np.cos(om); n = np.arange(1, len(x)//2-2); y = x.copy()       # Corollary 2: y from dj
        y[2*n] += (1+c*c)*(x[2*n+1]-c*x[2*n])**2/4/(1-c*c)**2; y[2*n+1] += c*(x[2*n+2]-c*x[2*n+1])**2/2/(1-c*c)**2
        y = y[2:-6]; d = y[4:]-4*c*y[3:-1]+(4*c*c+2)*y[2:-2]-4*c*y[1:-3]+y[:-4]; k = len(d); print('    Corollary 2: partial sums of the squares of the fourth-order expression %s' % T([np.sum(d[:k//2**i]**2) for i in (4, 3, 2, 1, 0)]))
for corr in (1, 2, 0):
    v, x = example(corr, [(.9, .5, .18), (2.0, .5, .27)], [2, 1]); print('two zeros, multiplicities 4 (omega = 0.9, j^-0.18) and 2 (omega = 2.0, j^-0.27), correction type %d (1: B(xi), 2: without cross terms, 0: none): %s' % (corr, T(v)))
for corr in (1, 2, 0):
    v, x = example(corr, [(.9, .5, .18), (1.7, .5, .18)], [2, 2]); print('two zeros of multiplicity 4 (omega = 0.9 and 1.7, both j^-0.18), correction type %d: %s' % (corr, T(v)))
