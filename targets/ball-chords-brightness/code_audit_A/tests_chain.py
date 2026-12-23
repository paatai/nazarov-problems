# Curated by Paata Ivanisvili
# Hostile audit A: (1) sharp negative controls for verify_ineq.py; (2) the lemmas on explicit bodies of revolution in R^3 that satisfy (H1) but not (H2), with my own code (floating point);
# (3) Lemma 7(b) against the sharp constant 1/P_nu(0), nu(nu+1)=lambda; (4) second-order expansion of the whole argument in dimension d=n+1 for sections of dimension p, symbolic.
import numpy as np, sympy as sp
from flint import arb
import verify_ineq as V
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): from controls import fmin, eta, D      # controls.py prints its own tests when imported
from scipy.special import gamma
print('Curated by Paata Ivanisvili\n'); rng = np.random.default_rng(7)
def passes(p, f):                        # the rigorous program with G replaced by 2+f(G-2)
    Q, end, cap = (2.25 if p == 1 else 100/81), 80.0, (4 if p == 1 else 2.62)
    while Q < end:
        h = 1.0
        while True:
            Q1 = min(Q+h, end); Q1 = 9.0 if Q < 9 < Q1 else Q1; G = min(2+2*float((V.D1 if p == 1 else V.D2)(V.eta(arb(Q1))).upper()), cap); G = arb(2+f*(G-2)+1e-12)
            if V.slab(p, arb(Q), arb(Q1), G, [0]): break
            h /= 2
            if h < 2e-3: return Q
        Q = Q1
    return None
for p, fs in ((1, (1.0, 1.05, 1.075)), (2, (1.0, 1.36, 1.41))):
    for f in fs: r = passes(p, f); print('(1) p=%d, factor %.3f: %s' % (p, f, 'verified on the whole range' if r is None else 'not verified, stops at Q=%.2f' % r))
ph = np.linspace(1e-4, np.pi-1e-4, 20001); c, s = np.cos(ph), np.sin(ph); dph = ph[1]-ph[0]; stat = {1: [9, 9, 9, 9, 0, 0], 2: [9, 9, 9, 9, 0, 0]}
def body(p, co):
    k = np.array([1, 3, 5, 7])[:len(co)]; g = sum(a*c**j for a, j in zip(co, k)); g1 = sum(-a*j*c**(j-1)*s for a, j in zip(co, k)); g2 = sum(a*j*((j-1)*c**np.maximum(j-2, 0)*s**2-c**j) for a, j in zip(co, k))
    if abs(g).max() >= .98: return None
    R = 1+g; f1 = g1/(p*R); f2 = (g2/R-(g1/R)**2)/p; rho = R**(1/p); l1 = 1+f1**2-f2; l2 = 1-f1*c/s; x = f1**2
    return (rho, f1, x, rho/np.sqrt(1+x), rho**2*(1+x)**2/(l1*l2)) if min(l1.min(), l2.min()) > 1e-3 else None
tries = 0
while min(stat[1][5], stat[2][5]) < 400 and tries < 200000:
    tries += 1; p = rng.integers(1, 3); co = rng.normal(size=4)*np.array([.5, .3, .15, .08])*rng.random()*(2.2 if p == 2 else 1.3); K = body(p, co)
    if K is None or stat[p][5] >= 400: continue
    rho, f1, x, h, sK = K; U = h < 1; j = np.argmax(np.where(U, sK/h**2, -1)); Q = sK[j]/h[j]**2; e = eta(Q); d = rho.min(); al = np.arctan2(s*1-f1*c, c+f1*s)          # angle of the normal: N = (t-v)/sqrt(1+x)
    # value of s_L at the same normal n1 = s_K at -n1: angle pi-al[j]
    o = np.argsort(al); sL = np.interp(np.pi-al[j], al[o], sK[o]); hL = np.interp(np.pi-al[j], al[o], h[o]); mean = np.sum(rho**2*np.sqrt(1+x)*s)*dph/2; st = stat[p]
    st[0] = min(st[0], d-4**-e); st[1] = min(st[1], D[p](e)-(mean-1)); q = Q**-.5; a = np.linspace(d**p, 1, 500)[:, None]; b = 2-a; w = 1+np.expm1(np.linspace(0, 4, 500))[None]
    J = (2-3*q)*(1-a)-q*a*a/4 if p == 1 else 3*(1-q)-(2.5-3*q)*a-q*a*a/4; z = 1-q*a/2+(w-1)*np.maximum(J, 0)/b; F = Q*a*a*((1+w)/2)**2+b**4/(4*z*z) if p == 1 else Q*a*w+b**3/(4*z*z)
    st[2] = min(st[2], sK[j]+sL-F.min()); st[3] = min(st[3], h[j]**p+hL**p-2); st[4] = max(st[4], Q); st[5] += 1
    if Q > 9: g = 1-3*q; l = 2*g*(1-q); assert d >= (1+l*np.log(2)+l*l/(2-l))**(-1/g)-1e-9
for p in (1, 2): print('(2) p=%d: %d bodies, largest Q %.1f;  smallest slack: d-4^-eta %.2e | D_p(eta)-(S/4pi-1) %.2e | s_K(n1)+s_L(n1)-min f_p %.2e | (3.1) at n1 %.2e' % (p, stat[p][5], stat[p][4], *stat[p][:4]))
print('    (negative values in the last two columns are errors of the grid, which starts at 1e-4 from the poles: with 40 digits all slacks are positive for the same 800 bodies, see lemma6_slack.txt)')
lam = np.linspace(1e-3, 1.999, 4000); nu = (-1+np.sqrt(1+4*lam))/2; P0 = np.sqrt(np.pi)/(gamma((1-nu)/2)*gamma(1+nu/2)); r = (1+lam*np.log(2)+lam**2/(2-lam))*P0
print('(3) bound of Lemma 7(b) divided by the sharp value 1/P_nu(0): between %.6f and %.4f' % (r.min(), r.max()))
n, p, al, et = sp.symbols('n p alpha eta', positive=True); ps, X, H2 = -al, n*et, n*et**2      # at a point with grad psi=0: psi=-alpha, Laplacian n eta, |Hess|^2 >= n eta^2
E = n*(1-p)/2*ps**2+(1-p)*ps*X+H2+(X**2-H2)/2+(n-1)*ps*X+n*(n-1)/2*ps**2; print('(4) second order of s_K+s_L-2 at n1, minimal over |Hess|: ', sp.factor(sp.expand(2*E)), ';  minimum over alpha:', sp.factor(sp.simplify((2*E).subs(al, sp.solve(sp.diff(E, al), al)[0]))))
eps = sp.symbols('eps', positive=True)
for N, M in ((2, 1), (2, 2), (3, 2), (5, 3)):                                                 # expansion of Phi of (7.6), resp. f_p(a,1), at x=0
    a = 1-eps*p*0-eps*M*al; b = 2-a; q = 1-eps*et; Ph = q**(-N)*a**sp.Rational(N, M)+b**(N+sp.Rational(N, M))/(2-q*a)**N; print('    n=%d p=%d: eps^2-coefficient of Phi at x=0: %s   against %s' % (N, M, sp.expand(sp.series(Ph, eps, 0, 3).removeO().coeff(eps, 2)), sp.expand((2*E).subs({n: N, p: M}))))
g_, X_, H_, T_, s_ = sp.symbols('g X H T psi')                                                     # |grad|^2, Laplacian, |Hess|^2, <grad psi, grad X>, psi: second-order part of s_K+s_L, general point, p=n (hyperplane sections)
chi = lambda p: ((1-p)/2*s_**2+g_/2, (1-p)*(s_*X_+g_)+H_+T_+(n-1)*g_)                                # chi and Laplacian of chi, by Bochner's formula
c0, c1 = chi(n); print('(5) second-order part of s_K(n)+s_K(-n)-2 for constant central sections, minus D of Proposition 3:', sp.simplify(2*(n*c0+c1+(X_**2-H_)/2+(n-1)*s_*X_+n*(n-1)/2*s_**2)-(2*T_+X_**2+H_+n*g_)))
