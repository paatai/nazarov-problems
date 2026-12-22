# Curated by Paata Ivanisvili
# Numerical test by the recorder (evidence only): the linear problem of the blind reconstruction (Lemmas 4 and 5; Lemma 11.4 of version 2 of the paper) and one step of
# the iteration in the form of the paper (Lemma 11.5: w -> w + z, S_i(x) -> S_i(x + tau_i(x))).  Approximate loops: the field V = eps sin - (2 kappa/3) eps^2 sin^2 (M = 2).
# Double precision; the exponentials are normalised to the height of the strips.  The gap is smaller than in the proof, which needs very small eps.
# usage: python3 one_step.py N p eps
import numpy as np
from numpy.polynomial.legendre import leggauss
import sys
N, p, eps = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); beta = np.pi*p/N; kap = np.tan(beta)/N
e = lambda t: N*np.cos(beta)**2*(np.tan(beta+t/N)-np.tan(beta)); de = lambda t: np.cos(beta)**2/np.cos(beta+t/N)**2
E1, D1 = {1: e, 2: lambda t: -e(-t)}, {1: de, 2: lambda t: de(-t)}
# field V = eps sin - (2 kap/3) eps^2 sin^2 (M = 2): V_1 = eps sin (1 - q sin), V_2 = eps sin (1 + q sin), q = 2 kap eps/3
q = {1: 2*kap*eps/3, 2: -2*kap*eps/3}; nu = eps
Th = lambda xi: 2*np.arctan(np.exp(xi))
def G(qq, th):
    f = lambda t: 2/np.sqrt(1-qq*qq)*np.arctan((np.tan(t/2)-qq)/np.sqrt(1-qq*qq)); return qq*(f(th)-f(np.pi/2))
def S0(i, x):
    xi = eps*x+0j
    for _ in range(40): xi = xi-(xi+G(q[i], Th(xi))-eps*x)/(1+q[i]*np.sin(Th(xi))/(1-q[i]*np.sin(Th(xi))))
    return Th(xi)
V = {i: (lambda t, i=i: eps*np.sin(t)*(1-q[i]*np.sin(t))) for i in (1, 2)}
k1 = 4*kap/3; eta0, xi1 = 1.25, 1.5; A0, A1 = np.arctanh(np.sin(eta0)), np.arctanh(np.sin(eta0)/np.cosh(xi1)); D = k1*(A0+A1)/2
r = 0.5; H = {1: eta0/eps, 2: eta0/eps-D}
if H[2] < 1.5: sys.exit('strip too narrow')
K = 4; t, wt = leggauss(24); t, wt = (t+1)/2, wt/2; n = 32
# grid lines: x = m/n - i h, for h = 0 (real axis) and h = H_i - r (the new strip); everything on [-X, X]
X = int(np.ceil(19/eps)); s = np.arange(-X*n, X*n+1)/n
def sums(i, h):                                                    # base point, derivative on the line Im x = -h
    S = S0(i, s-1j*h); return S, V[i](S)
Sr, dS = {}, {}
for i in (1, 2):
    for nm, h in (('0', 0.0), ('b', H[i]-r)): Sr[i, nm], dS[i, nm] = sums(i, h)
P = {1: xi1/eps+t-1j*(H[1]-r/2), 2: t-1j*(H[2]-r/2)}; c = {i: S0(i, P[i]) for i in (1, 2)}
per = lambda f: f[:len(f)-1].reshape(-1, n).sum(0)                  # sum over integer shifts
def L(i, S): return E1[i](np.roll(S, -n)-S)-E1[i](S-np.roll(S, n))
def w0(u):                                                         # pi-periodic part of E[T_V]
    def ET(u):
        # T_V from the closed form: x(theta)+1 ; solve by Newton
        def adv(u, sg):
            y = u+sg*V[1](u)
            for _ in range(30): y = y-((np.log(np.tan(y/2))+G(q[1], y))-(np.log(np.tan(u/2))+G(q[1], u))-sg*eps)/(1/np.sin(y)+q[1]/(1-q[1]*np.sin(y)))
            return y
        return e(adv(u, 1)-u)-e(u-adv(u, -1))
    return ET(u)
# errors: with w = common part.  Use w := (L_1 as a function of theta + L_2 as a function of theta)/2 through the expansion in theta: here E_1 = +wbar, E_2 = -wbar with
# wbar(theta) = (E[T_V](theta) - E[T_V](theta+pi))/2 = (L_1 at theta - L_2 at theta)/2.  L_i(theta) computed from the closed form of the flow of V_i.
def Lth(i, u):
    def adv(sg):
        y = u+sg*V[i](u)
        for _ in range(30): y = y-((np.log(np.tan(y/2))+G(q[i], y))-(np.log(np.tan(u/2))+G(q[i], u))-sg*eps)/(1/np.sin(y)+q[i]/(1-q[i]*np.sin(y)))
        return y
    return E1[i](adv(1)-u)-E1[i](u-adv(-1))
ker = lambda u, cc: (np.sin(u)[:, None]**2/np.sin(cc)[None, :]**2)/np.tan(u[:, None]-cc[None, :])
ks = np.arange(1, K+1); core = np.abs(s) < 17/eps; mid = np.abs(s) < 5/eps
E = {}
for i in (1, 2):
    for nm in ('0', 'b'):
        u = Sr[i, nm]; f = np.zeros_like(u); f[core] = (Lth(1, u[core])-Lth(2, u[core]))/2*(1 if i == 1 else -1); E[i, nm] = f
om = 1/np.cosh(eps*s)
print('N=%d p=%d eps=%.3f: H = %.2f, %.2f ; half gap %.2f ; sup|E|/omega^2 on R: %.2e %.2e' % (N, p, eps, H[1], H[2], k1*(A0-A1)/2, *(np.max(np.abs(E[i, '0'][mid])/om[mid]**2) for i in (1, 2))))
# coefficients alpha_l(k) e^{2 pi k (H_l - r)} from the line Im x = -(H_l - r)
def coef(f): return np.fft.fft(per(f))[1:K+1]/n
al = np.concatenate([coef(dS[l, 'b']*E[l, 'b']) for l in (1, 2)])
# matrix: unknown b_{ik} = a_{ik} e^{2 pi k (H_i - r/2)}; density a_i(p_i(t)) = sum b_{ik} e^{2 pi i k Re p_i(t)}
def block(l, i, conj):
    cc = np.conj(c[i]) if conj else c[i]; ph = np.exp(2j*np.pi*np.outer(P[i].real, ks)); ph = ph.conj() if conj else ph; fac = (-1j if conj else 1j)/(2*np.pi)
    M = np.zeros((K, K), complex); kr = ker(Sr[l, 'b'], cc)*dS[l, 'b'][:, None]
    col = (kr*wt)@ph
    for j in range(K): M[:, j] = coef(col[:, j])*fac
    return M
A = np.block([[block(l, i, False) for i in (1, 2)] for l in (1, 2)]); Bc = np.block([[block(l, i, True) for i in (1, 2)] for l in (1, 2)])
scale = np.concatenate([np.exp(-2*np.pi*ks*r/2)]*2)               # expected diagonal: a_{lk} e^{2 pi k (H_l - r)} = b e^{-2 pi k r/2}
M = A/scale[:, None]; print('  own arc: |diag - 1| <= %.1e, off-diagonal <= %.1e ; other arc: k = 1..%d: %s | %s ; conjugate part %.1e' % (np.max(np.abs(np.diag(M)-1)), max(np.max(np.abs(M[a:a+K, a:a+K]-np.diag(np.diag(M[a:a+K, a:a+K])))) for a in (0, K)), K, np.round(np.abs(np.diag(M[:K, K:])), 4), np.round(np.abs(np.diag(M[K:, :K])), 4), np.max(np.abs(Bc/scale[:, None]))))
big = np.block([[A, Bc], [Bc.conj(), A.conj()]]); b = np.linalg.solve(big, np.concatenate([al, al.conj()]))[:2*K]
b = {1: b[:K], 2: b[K:]}; den = {i: np.exp(2j*np.pi*np.outer(P[i].real, ks))@b[i] for i in (1, 2)}
def z(u):
    za = lambda v: sum((ker(v, c[i])*wt)@den[i]*1j/(2*np.pi)+(ker(v, np.conj(c[i]))*wt)@np.conj(den[i])*(-1j)/(2*np.pi) for i in (1, 2))
    return (za(u)-za(-u))/2
for i in (1, 2):
    S, d = Sr[i, '0'], dS[i, '0']; zz = z(S); g = d*(zz-E[i, '0'])
    Q = g.reshape(-1)[:len(g)-1].reshape(-1, n); cum = np.vstack([np.cumsum(Q, 0), np.full((1, n), 0)]).reshape(-1)[:len(g)]
    per_res = np.max(np.abs(Q.sum(0)))
    B = D1[i](np.roll(S, -n)-S)*d*np.roll(d, -n); hh = np.where(np.abs(s) < 14/eps, cum/B, 0)
    h2 = hh[:len(hh)-1].reshape(-1, n); left = np.vstack([np.zeros((1, n)), np.cumsum(h2, 0)[:-1]]); tau = (left-(h2.sum(0)-left))/2; tau = np.concatenate([tau.reshape(-1), [0]])
    # new family S(x + tau(x)), new right-hand side w + z ; residual on the real axis
    y = s+tau.real; Sn = S0(i, y).real; ms = np.abs(s) < 5/eps
    wn = (Lth(1, Sn[ms])+Lth(2, Sn[ms]))/2+z(Sn[ms]+0j); res = (E1[i](np.roll(Sn, -n)-Sn)-E1[i](Sn-np.roll(Sn, n)))[ms]-wn
    print('  family %d: periodisation of z - E: %.1e ; sup|tau| %.1e ; error/omega^2: before %.2e -> after %.2e' % (i, per_res, np.max(np.abs(tau)), np.max(np.abs(E[i, '0'][ms])/om[ms]**2), np.max(np.abs(res)/om[ms]**2)))
