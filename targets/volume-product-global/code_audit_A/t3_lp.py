"""Curated by Paata Ivanisvili
Audit test 3: cube, cross-polytope, cube x ball, cross-type products, n = 20, 50, 200.  Section function A(u) = density at 0 of <Y,u> = (1/pi) int_0^inf prod gam_i(u_i t) dt
(cube: gam = sin s/s; cross-polytope: gam = 1/(1+s^2), Laplace variables), homogeneous of degree -1 in u; gradient and Laplacian by differentiation under the integral.
Position (P): automatic for cube and cross-polytope (symmetry); for cube x ball the ratio of the sizes is computed from E|X_1|^2|X|^{-3} (Laplace transform).
Output: n^2 S;  A4 = ||r_4||^2/n from sections (for cube, cross-polytope: G_4/lam_4) and from formula (4.2) of the constructor (independent);  T6 = n^2(S-E_4 lam_4^2||r_4||^2);
E(Lap G)^2;  b, b/S, n^2 b;  min over the sample of <grad psi, grad phi>-(1-e^{-d}) (Lemma 5(a));  range of G in the sample and at special directions."""
import numpy as np
from scipy.special import gammaln, jv, gamma
from scipy.optimize import brentq
rng = np.random.default_rng(7)
X, W = np.polynomial.legendre.leggauss(140)
def sinc(s): return np.sinc(s/np.pi)
def dsinc(s): a = np.abs(s) < 1e-3; t = np.where(a, 1, s); return np.where(a, -s/3+s**3/30, (np.cos(t)-np.sin(t)/t)/t)
def d2sinc(s): a = np.abs(s) < 1e-2; t = np.where(a, 1, s); return np.where(a, -1/3+s*s/10-s**4/168, -np.sin(t)/t-2*np.cos(t)/t**2+2*np.sin(t)/t**3)
LAP = (lambda s: 1/(1+s*s), lambda s: -2*s/(1+s*s)**2, lambda s: (6*s*s-2)/(1+s*s)**3); CUB = (sinc, dsinc, d2sinc)
def bess(m):
    """characteristic function of <U,e>, U uniform in the unit ball of R^m, as a function of z = |s|: series/asymptotics by jv, and derivatives with respect to z^2."""
    nu = m/2
    def J(nu, z):
        x = z*z/4; ser = 1-x/(nu+1)*(1-x/(2*(nu+2))*(1-x/(3*(nu+3))*(1-x/(4*(nu+4))))); y = np.maximum(z, 1.0)
        return np.where(z < 1, ser, np.exp(gammaln(nu+1)-nu*np.log(y/2))*jv(nu, y))      # power series for small z (no overflow)
    return lambda z: J(nu, z), lambda z: -J(nu+1, z)/(2*(nu+1)), lambda z: J(nu+2, z)/(4*(nu+1)*(nu+2))*0.5*2/2     # f, df/d(z^2)*2 , spare
class Prod:
    """blocks: list of (kind, size, scale); kind in cube, lap, ball."""
    def __init__(s, blocks, T): s.bl = blocks; s.n = sum(b[1] for b in blocks); s.t = (X+1)/2*T; s.w = W*T/2/np.pi
    def eval(s, u, lap=True):
        N = len(u); t = s.t; val = np.ones((N, len(t))); parts = []; i0 = 0
        for kind, m, sc in s.bl:
            U = u[:, i0:i0+m]
            if kind == "ball":
                z = np.sqrt((U**2).sum(1))[:, None]*t[None, :]*sc; f, g, _ = bess(m); F = f(z); parts.append((kind, i0, m, sc, F, g(z))); val = val*F      # dF/dU_i = 2 g(z) t^2 sc^2 U_i /1  (g = dF/d(z^2)*... )
            else:
                fs = CUB if kind == "cube" else LAP; a = U[:, :, None]*t[None, None, :]*sc; f0, f1, f2 = fs[0](a), fs[1](a), fs[2](a)
                pre = np.ones((N, m+1, len(t))); suf = np.ones((N, m+1, len(t)))
                for j in range(m): pre[:, j+1] = pre[:, j]*f0[:, j]
                for j in range(m-1, -1, -1): suf[:, j] = suf[:, j+1]*f0[:, j]
                parts.append((kind, i0, m, sc, pre[:, m], pre[:, :m]*suf[:, 1:], f1, f2)); val = val*pre[:, m]
            i0 += m
        A = val@s.w; D = np.zeros((N, s.n)); L = np.zeros(N)
        for p in parts:
            oth = np.ones((N, len(t)))
            for q in parts:
                if q is not p: oth = oth*q[4]
            kind, i, m, sc = p[:4]
            if kind == "ball":
                nu = m/2; D[:, i:i+m] = ((oth*p[5]*t*t*sc*sc)@s.w)[:, None]*u[:, i:i+m]
                if lap: L += np.nan
            else:
                D[:, i:i+m] = np.einsum('ijk,ik,k->ij', p[5]*p[6], oth*t*sc, s.w)
                if lap: L += np.einsum('ijk,ik,k->i', p[5]*p[7], oth*(t*sc)**2, s.w)
        g = D-np.sum(D*u, 1)[:, None]*u; hom = np.abs(np.sum(D*u, 1)+A).max()
        return A, g, L+(s.n-3)*A, hom
def sphere(N, n): x = rng.normal(size=(N, n)); return x/np.linalg.norm(x, axis=1)[:, None]
def logG(B, v): A, g, _, _ = B.eval(v, False); return np.log(A), g/A[:, None]
def test(name, blocks, T, N, invariant4=False, fourth=None):
    B = Prod(blocks, T); n = B.n; res = [];
    for i in range(0, N, 40):
        w = sphere(40, n); A, g, LS, hom = B.eval(w); l0, d0 = np.log(A), g/A[:, None]; v = w.copy()
        for _ in range(25):
            c = np.sum(v*w, 1)[:, None]; v1 = w/c+logG(B, v)[1]; v1 /= np.linalg.norm(v1, axis=1)[:, None]; e = np.abs(v1-v).max(); v = v1
            if e < 1e-11: break
        c = np.sum(v*w, 1); d = logG(B, v)[0]+np.log(c)-l0; gphi = w-v/c[:, None]; gpsi = -d0; l5 = np.sum(gpsi*gphi, 1)-(1-np.exp(-d))
        res.append(np.c_[A, np.sum(g*g, 1), LS, d, l5, (w**4).sum(1), np.full(len(w), hom), (w[:, :blocks[0][1]]**2).sum(1)])
    R = np.vstack(res); m = R[:, 0].mean(); G = R[:, 0]/m; S = (R[:, 1]/m**2).mean(); se = (R[:, 1]/m**2).std()/np.sqrt(N); b = R[:, 3].mean(); L2 = ((R[:, 2]/m)**2).mean()
    lam4 = 3/((n-1)*(n+1)); E4 = 4*(n+2); line = f"{name:26s} n={n:4d} n^2S={n*n*S:.4f}(+-{n*n*se:.4f}) E(Lap G)^2={L2:.4f} b/S={b/S:.4f} b/(S+(nS)^2)={b/(S+(n*S)**2):.4f} n^2b={n*n*b:.4f} min L5a={R[:, 4].min():+.1e} G in [{G.min():.4f},{G.max():.4f}] hom={R[:, 6].max():.0e}"
    if invariant4:
        vg = (105*n+9*n*(n-1))/(n*(n+2)*(n+4)*(n+6))-9/(n+2)**2; g4 = (R[:, 5]-3/(n+2))/np.sqrt(vg); c4 = ((G-1)*(g4-g4.mean())).mean()/lam4; line += f" A4={c4*c4/n:.4f}"
        if fourth: f4 = fourth(n)/np.sqrt(vg); line += f" A4(4.2)={f4*f4/n:.4f} T6={n*n*(S-E4*lam4**2*f4**2):.4f}"
    if len(blocks) > 1: q = blocks[0][1]/n; x = R[:, 7]-q; line += f" G_2/lam_2={((G-1)*(x-x.mean())).mean()/np.sqrt((x*x).mean())*(-(n-1)):+.4f}"
    print(line, flush=True)
def lapl(one, n, pw, extra):
    """E[ extra_1(X) |X|^{-pw} ] for iid coordinates: 1/Gamma(pw/2) int t^{pw/2-1} E[extra(x)e^{-t x^2}] (E e^{-t x^2})^{n-1} dt."""
    s = np.linspace(-44, 8, 3001); t = np.exp(s); x, w = one; e = np.exp(-t[:, None]*x[None, :]**2); m0 = e@w; m1 = (e*extra(x)[None, :])@w
    return np.trapezoid(t**(pw/2)*m1*m0**(n-1), s)/gamma(pw/2)
x1, w1 = np.polynomial.legendre.leggauss(400); cube1 = ((x1+1)/2, w1/2)
def cube4(n): L = lapl(cube1, n, 1, lambda x: 0*x+1); return (n*lapl(cube1, n, 5, lambda x: x**4))/L-3/(n+2)
def cross4(n):
    """uniform on the cross-polytope: X = R*Y/|Y|_1, Y iid Laplace; r dsigma is the cone-type law: E F(X/|X|)|X|^{-1} with |X|^{-1} -> |Y|_2^{-1} by independence of Y/|Y|_1 and |Y|_1."""
    # E[Y/|Y|_1 stuff homogeneous of degree -1] = E[stuff(Y)]/E|Y|_1^{-1}; the constant cancels.
    xx, ww = np.polynomial.laguerre.laggauss(120); s = np.linspace(-44, 8, 1801); t = np.exp(s); y = np.linspace(0, 45, 9001); f = np.exp(-y); h = y[1]-y[0]
    def mom(k): return np.array([np.trapezoid(y**k*f*np.exp(-tt*y*y), dx=h) for tt in t])
    m0, m4 = mom(0), mom(4); I = lambda pw, a: np.trapezoid(t**(pw/2)*a*m0**(n-1), s)/gamma(pw/2); return n*I(5, m4)/I(1, m0)-3/(n+2)
def balance(n, m):
    """scale a of the cube [-a,a]^m against the unit ball of R^{n-m} such that E|X_1|^2|X|^{-3} = (m/n) E|X|^{-1}.
    The lower limit of the t-integral must be tiny: int_0^{t0} t^{-1/2} dt = 2 sqrt(t0)."""
    s = np.linspace(-44, 14, 2601); t = np.exp(s); k = n-m; u, wu = np.polynomial.legendre.leggauss(300); u = (u+1)/2; wu = wu/2*k*u**(k-1)
    def f(a):
        e = np.exp(-t[:, None]*(a*cube1[0])[None, :]**2); c0 = e@cube1[1]; c2 = (e*(a*cube1[0])**2)@cube1[1]; b0 = np.exp(-t[:, None]*u[None, :]**2)@wu
        return m*np.trapezoid(t**1.5*c2*c0**(m-1)*b0, s)/gamma(1.5)-m/n*np.trapezoid(t**.5*c0**m*b0, s)/gamma(.5)
    return brentq(f, .2*np.sqrt(3/(k+2)), 5*np.sqrt(3/(k+2)), xtol=1e-13)
if __name__ == "__main__":
    for n, N in ((20, 800), (50, 480), (200, 160)):
        test("cube", [("cube", n, 1.0)], 14, N, True, cube4); test("cross-polytope", [("lap", n, 1.0)], 12, N, True, cross4)
        a = balance(n, n//2); k = n-n//2; test("cube x ball (n/2, n/2)", [("cube", n//2, np.sqrt(3)), ("ball", k, np.sqrt(3)/a)], 9, N)
        test("cube x ball (5, n-5)", [("cube", 5, np.sqrt(3)), ("ball", n-5, np.sqrt(3)/balance(n, 5))], 9, N)
