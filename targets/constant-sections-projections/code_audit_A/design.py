# Curated by Paata Ivanisvili
# Audit A: body K1 (d=3) with an exact double zero of T(z)-z at y0 (condition (C), T(y0)=y0, T'(y0)=1), own code.
# A=a'=-amp*beta(y^2/y0^2), beta_j=delta_j/(1-c_j), delta=w(w-1)^2(w-th); two coefficients are corrected by Newton's method.
from rev3 import *
from math import comb
import scipy.linalg as sl
cj = lambda j: mpf(comb(2*j, j))/4**j
def H_from_beta(be, y0, amp):
    H = [mpf(0)]*(2*len(be) + 2); H[0] = mpf(1)
    for j, b in enumerate(be): H[2*j + 1] = -mpf(amp)*b/((2*j + 1)*mpf(y0)**(2*j))
    return np.array([ld(v) for v in H])
def prof(th, W=None):
    """number: delta=w(w-1)^2(w-th).  string 'lp:deg:dd:B': linear programme, delta''(1)=dd, |delta|<=B on [0,W], delta>=(dd/4)(w-1)^2 and
    beta'>=0 on [1,W], maximal sigma=beta'(1)"""
    if isinstance(th, str):
        from scipy.optimize import linprog
        _, dg, dd, B = th.split(':'); dg = int(dg); dd = float(dd); B = float(B); J = np.arange(1, dg + 1); r = np.array([float(1/(1 - cj(j))) for j in J])
        A = []; b = []
        for w in np.linspace(0, W, 200): A += [w**J, -w**J]; b += [B, B]
        for w in np.linspace(1, W, 120)[1:]: A += [-w**(J*1.0), -J*r*w**(J - 1.0)]; b += [-dd/4*(w - 1)**2, 0]
        s = linprog(-J*r, A_ub=np.array(A), b_ub=b, A_eq=[np.ones(dg), J*1.0, J*(J - 1.0)], b_eq=[0, 0, dd], bounds=[(None, None)]*dg)
        de = [mpf(0)] + [mpf(str(round(v, 6))) for v in s.x]; print('   lp profile delta_j =', [float(v) for v in de[1:]], ' sigma=%.4f' % -s.fun)
    else:
        th = mpf(th); de = [mpf(0), -th, 1 + 2*th, -(2 + th), mpf(1)]
    return de, [mpf(0)] + [de[j]/(1 - cj(j)) for j in range(1, len(de))]
def track(K, x, t0=None):
    """tau(x), y_+-(x), nu-data at x"""
    t = K.tau(x, t0); 
    for _ in range(2): t = t - K.AD(x, t)[1]/(ld(mp.pi)*x)      # polish: dD/dtau is close to pi x
    ym, yp = K.ends(x, t)
    def k(y, sg):
        p, q, X = [v[0] for v in K.pqX(np.array([sg*y], LD))]; dN = -2*x*sg*y*p*q + 2*(1 - x)*(t - X)*q; return q/(y*np.sqrt(abs(dN)))
    return t, ym, yp, k(ym, -1)/k(yp, 1)
def polyder_fit(xs, fs, n):
    """Taylor coefficients at 0 of the interpolating polynomial"""
    A = mp.matrix(len(xs), len(xs)); b = mp.matrix(len(xs), 1)
    for i in range(len(xs)):
        for j in range(len(xs)): A[i, j] = mpf(str(xs[i]))**j
        b[i] = mpf(np.format_float_scientific(fs[i], precision=22))
    s = mp.lu_solve(A, b); return [ld(s[j]) for j in range(n)]
def local(H1, y0, x0g, h=0.006, n=9):
    K = Body(H1); x = LD(x0g)
    g = lambda x: K.ends(x, K.tau(x))[0] - LD(y0)
    a, b = x - LD(0.01), x + LD(0.01); fa, fb = g(a), g(b)
    for _ in range(60):
        c = b - fb*(b - a)/(fb - fa); a, fa = b, fb; b = c; fb = g(b)
        if abs(b - a) < LD('1e-17') or fb == fa: break
    x0 = b; dx = [LD(h)*(i - n//2) for i in range(n)]; D = [track(K, x0 + d) for d in dx]
    ym = polyder_fit(dx, [d[1] for d in D], 5); yp = polyder_fit(dx, [d[2] for d in D], 5); nu = polyder_fit(dx, [d[3] for d in D], 4)
    return x0, D[n//2][0], ym, yp, nu
def design(y0, th, amp):
    de, be = prof(th, float(y0)**-2); be = list(be); y0 = mpf(y0)
    F = lambda b: (lambda r: (r[3][0] - r[2][0], r[3][1] - r[2][1], r))(local(H_from_beta(b, y0, amp), y0, float(y0)**2))
    for it in range(8):
        f0 = F(be); e = mpf('1e-6'); J = np.zeros((2, 2))
        for k in range(2):
            b2 = list(be); b2[k + 1] += e; f1 = F(b2); J[:, k] = [float((f1[i] - f0[i])/ld(e)) for i in range(2)]
        s = np.linalg.solve(J, [-float(f0[0]), -float(f0[1])]); be[1] += mpf(float(s[0])); be[2] += mpf(float(s[1]))
        if max(abs(s)) < 1e-15: break
    f0 = F(be); x0, t0, ym, yp, nu = f0[2]
    # T(y0+u)=y0+u+t2 u^2+t3 u^3, nu(y0+u)=n0+n1 u:  u=ym1 X+ym2 X^2+ym3 X^3
    a1, a2, a3 = ym[1], ym[2], ym[3]; X1 = 1/a1; X2 = -a2/a1**3; X3 = (2*a2**2 - a1*a3)/a1**5
    t2 = yp[1]*X2 + yp[2]*X1**2; t3 = yp[1]*X3 + 2*yp[2]*X1*X2 + yp[3]*X1**3; n0, n1 = nu[0], nu[1]*X1
    c = np.log(n0)/t2; kap = (n1/n0 + c*(t2**2 - t3))/t2
    return dict(H1=H_from_beta(be, y0, amp), y0=ld(y0), x0=x0, tau0=t0, defect=(f0[0], f0[1]), t2=t2, t3=t3, n0=n0, n1=n1, c=c, kap=kap, be=be, amp=amp)
if __name__ == '__main__':
    import sys, time
    for y0, th, amp in ((0.7, 0.8, 0.05), (0.7, 'lp:5:0.5:3', 0.02), (0.7, 'lp:6:0.5:3', 0.02), (0.75, 'lp:6:0.5:3', 0.02)):
        t = time.time(); r = design(y0, th, amp); K = Body(r['H1']); yy = np.linspace(-1, 1, 2001).astype(LD); p, q, X = K.pqX(yy)
        print('y0=%.2f profile %s amp=%.3f: x0=%.10f defects %.1e %.1e  t2=%.5e t3=%.4e nu0-1=%.5e nu1=%.4e  flat exponent c=%.5f kappa=%.4f  min p %.3f min q %.3f  [%.1fs]' % (y0, th, amp, r['x0'], *map(abs, r['defect']), r['t2'], r['t3'], r['n0'] - 1, r['n1'], r['c'], r['kap'], p.min(), q.min(), time.time() - t), flush=True)
        # first order formulas (5.1),(5.2): T-z and nu-1 at several z against -2(1-z^2)delta and -2(1-z^2)(A'/2+delta/z)
