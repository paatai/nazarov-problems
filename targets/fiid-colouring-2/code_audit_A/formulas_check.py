# Curated by Paata Ivanisvili
"""Audit A, program 4: floating point implementation of (2.1)-(3.4), (4.1), written from the text and independently of verify.cpp, and
(a) comparison with the simulation mc.cpp: class frequencies, generating functions (3.5) at a random point y, root generating function B_0(d), uncoloured fractions;
(b) the alpha_n for the controlled simulation; (c) the spectral radius of M(x(t),t) along the largest solution from the full matrix."""
import numpy as np, subprocess, sys
from math import comb
def phase1(d, c):
    J = len(c); pi = lambda n, i: min(1.0, max(0.0, c[n]-i)); p = np.zeros(d+1); p[d] = 1; out = []; ps = [p]
    for n in range(J):
        l = p/p.sum(); I = range(1, d+1); a = sum(l[i]*pi(n, i) for i in I); g = sum(l[i]*pi(n, i)*(1-a)**(i-1) for i in I); s = sum(l[i]*(1-pi(n, i))*(1-g)**(i-1) for i in I); b = a-g; e = 1-a-s
        p2 = np.zeros(d+1)
        for k in I: p2[k] = sum(p[i]*(1-pi(n, i))*comb(i-1, k-1)*s**(k-1)*(b+e)**(i-k) for i in range(k, d+1))
        out.append((a, b, g, e, s)); p = p2; ps.append(p)
    return out, ps
class Sys:
    def __init__(S, d, q, c, num=None):
        """num: list of (alpha, beta, gamma, delta, sigma, phi) (accurate values for J = 100); otherwise double precision recursion"""
        S.d, S.q, S.c, S.J = d, q, c, len(c)
        if num is None: S.num, S.ps = phase1(d, c); S.phi = np.ones(S.J)
        else: S.num = [t[:5] for t in num]; S.phi = np.array([t[5] for t in num])
        S.NC = 4*S.J+1; one = np.ones(S.NC); H, _ = S.H(one); P = [1.0]
        for t in S.num: P.append(P[-1]*t[4])
        S.P = np.array(P)
        if num is None: S.phi = np.array([H[4*n+3]/P[n+1] for n in range(S.J)])
        S.H1, _ = S.H(one)
    def H(S, y):
        """y: vector or matrix (classes x columns); returns H_kappa(y) and B_0(d)"""
        d, J = S.d, S.J; y = np.asarray(y, float); pi = lambda n, i: min(1.0, max(0.0, S.c[n]-i)); sh = y.shape[1:]; W = [np.zeros((d+1,)+sh)]; W[0][d] = 1; E = []
        for n in range(J):
            a, b, g, e, s = S.num[n]; en = e*y[4*n]+b*y[4*n+1]; h = 1-S.phi[n]+S.phi[n]*y[4*n+3]; E.append((en, s*h+en, s*h+e*y[4*n], a*y[4*n+2])); w = np.zeros((d+1,)+sh)
            for k in range(1, d+1): w[k] = sum(W[n][i]*(1-pi(n, i))*comb(i-1, k-1)*s**(k-1)*en**(i-k) for i in range(k, d+1))
            W.append(w)
        yl = y[4*J]; B = np.array([yl**i for i in range(d+1)]); H = np.zeros((S.NC,)+sh); H[4*J] = sum(W[J][i]*yl**(i-1) for i in range(1, d+1))
        for n in range(J-1, -1, -1):
            a, b, g, e, s = S.num[n]; en, sn, mn, zn = E[n]; I = range(1, d+1)
            H[4*n] = sum(W[n][i]*(1-pi(n, i))*((sn+g)**(i-1)-sn**(i-1)) for i in I); H[4*n+1] = sum(W[n][i]*pi(n, i)*((mn+zn)**(i-1)-mn**(i-1)) for i in I)
            H[4*n+2] = sum(W[n][i]*pi(n, i)*(mn+zn)**(i-1) for i in I); H[4*n+3] = sum(W[n+1][i]*B[i-1] for i in I)
            B = np.array([pi(n, i)*((mn+zn)**i-mn**i)+(1-pi(n, i))*((sn+g)**i-sn**i+sum(comb(i, k)*s**k*en**(i-k)*B[k] for k in range(i+1))) for i in range(d+1)])
        return H, B[d]
    def G(S, x, t):
        q = S.q; r = 0
        for j in range(2, q+1): r = r+(-1)**j*(j-1)*comb(q, j)*S.H((1-t)**3*(1-j/q*(1-x)))[0]/np.where(S.H1 > 0, S.H1, 1).reshape((-1,)+(1,)*(x.ndim-1))
        return (1-t)*r
    def solve(S, t, x=None, tol=1e-13):
        x = np.ones(S.NC) if x is None else x
        for _ in range(100000):
            z = np.minimum(x, S.G(x, t)); 
            if np.abs(z-x).max() < tol: return z
            x = z
    def M(S, x, t, h=1e-20):
        """matrix of partial derivatives by the complex step method would need complex arithmetic; central differences of polynomials are enough here"""
        n = S.NC; e = 1e-6; X = np.repeat(x[:, None], n, 1); return (S.G(X+e*np.eye(n), t)-S.G(X-e*np.eye(n), t))/(2*e)
if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for d, q, c, N, seed in ((5, 3, [5.3, 4.6, 3.7, 2.6], 4000000, 1), (4, 3, [4.45, 3.6, 2.5], 4000000, 2), (7, 3, [7.25, 6.4, 5.3, 4.2, 3.1], 3000000, 3), (6, 4, [6.2, 5.5, 4.4, 3.4, 2.3], 3000000, 4)):
            open('/tmp/n193aud/thr.txt', 'w').write(' '.join(map(str, c))); o = subprocess.run(['nice', '-n', '10', '/tmp/n193aud/mc', str(d), str(q), str(N), str(seed), 'fixed', '/tmp/n193aud/thr.txt'], capture_output=True, text=True).stdout.split('\n')
            S = Sys(d, q, c); J = S.J; H1 = S.H1; y = np.array(list(map(float, o[1].split()[1:]))); Hy, Ry = S.H(y); _, R1 = S.H(np.ones(S.NC)); print("d=%d q=%d c=%s N=%d: density of I %s (tree: %.6f); root generating function %s (tree: %.7f)" % (d, q, c, N, o[0].split()[1], 1-R1, o[2].split()[1], Ry))
            fr = np.zeros(S.NC)
            for n in range(J): a, b, cc, dd = H1[4*n:4*n+4]; fr[4*n:4*n+4] = a*(a+b+dd), b*(a+dd), cc*cc, dd*(a+b)
            fr[4*J] = H1[4*J]**2; worst = 0; wz = 0
            for l in o[3:3+S.NC]:
                k, fe, me, se = int(l.split()[1]), *map(float, l.split()[2:]); th = Hy[k]/H1[k] if H1[k] > 0 else 0; worst = max(worst, abs(fe-fr[k])); wz = max(wz, abs(me-th)/se if se > 0 and fe*N*d > 1000 else 0)
            print("   class frequencies: largest error %.1e (of %d classes); (3.5) at a random y: largest deviation %.1f standard errors" % (worst, S.NC, wz))
            u = dict((float(a.split(':')[0]), float(a.split(':')[1])) for a in o[3+S.NC].split()[1:]); line = []
            for t in sorted(u):
                x = S.solve(t); r = 0; R0 = S.H(np.zeros(S.NC))[1]          # R0 = P(v in F without neighbours in F)
                for j in range(2, q+1): cf = (-1)**j*(j-1)*comb(q, j); r += cf*((1-t)**-2*(S.H((1-t)**3*(1-j/q*(1-x)))[1]-R0)+(1-t)*R0)
                line.append("t=%.3f: %.5f (%.5f)" % (t, u[t], r))
            m = [np.abs(np.linalg.eigvals(S.M(S.solve(t), t))).max() for t in np.linspace(.002, .2, 40)]; print("   uncoloured vertices of F, simulation (tree): %s;  largest spectral radius on a grid %.3f;  %s" % (", ".join(line), max(m), o[4+S.NC]))
    if sys.argv[1] == 'seeds':      # fluctuations between independent graphs: the deviations are random and not systematic
        for d, q, c, N in ((4, 3, [4.45, 3.6, 2.5], 1000000), (5, 3, [5.3, 4.6, 3.7, 2.6], 1000000), (6, 4, [6.2, 5.5, 4.4, 3.4, 2.3], 1000000)):
            S = Sys(d, q, c); J = S.J; H1 = S.H1; open('/tmp/n193aud/thr.txt', 'w').write(' '.join(map(str, c))); Zs, Fs = [], []
            for seed in range(101, 113):
                o = subprocess.run(['nice', '-n', '10', '/tmp/n193aud/mc', str(d), str(q), str(N), str(seed), 'fixed', '/tmp/n193aud/thr.txt'], capture_output=True, text=True).stdout.split('\n')
                y = np.array(list(map(float, o[1].split()[1:]))); Zs.append([float(l.split()[3]) for l in o[3:3+S.NC]]); Fs.append([float(l.split()[2]) for l in o[3:3+S.NC]])
            Hy, _ = S.H(y); th = Hy/H1; fr = np.zeros(S.NC)
            for n in range(J): a, b, cc, dd = H1[4*n:4*n+4]; fr[4*n:4*n+4] = a*(a+b+dd), b*(a+dd), cc*cc, dd*(a+b)
            fr[4*J] = H1[4*J]**2; I = fr*N*d > 2000; Zs, Fs, th, fr = np.array(Zs)[:, I], np.array(Fs)[:, I], th[I], fr[I]; z1 = (np.mean(Zs, 0)-th)/(np.std(Zs, 0, ddof=1)/len(Zs)**.5); z2 = (np.mean(Fs, 0)-fr)/(np.std(Fs, 0, ddof=1)/len(Fs)**.5)
            print("d=%d c=%s, 12 graphs with N=%d, classes with at least 2000 expected edges: (3.5): t-statistics of the %d classes between %.1f and %.1f, largest |mean error| %.1e; class frequencies: between %.1f and %.1f, largest |mean error| %.1e" % (d, c, N, I.sum(), z1.min(), z1.max(), np.abs(np.mean(Zs, 0)-th).max(), z2.min(), z2.max(), np.abs(np.mean(Fs, 0)-fr).max()))
    if sys.argv[1] in ('main', 'radius'):
        for d, q in ((7, 3), (10, 4)):
            L = open('/tmp/n193aud/par_%d.txt' % d).read().split('\n')[1:101]; F = lambda a, i: (float.fromhex(a[i])+float.fromhex(a[i+1]))/2
            num = [(F(a, 1), F(a, 3), F(a, 5), F(a, 7), F(a, 9), F(a, 11)) for a in (l.split() for l in L)]; c = [int(x)/1000 for x in open('thresholds_%d.txt' % d).read().split()]; S = Sys(d, q, c, num)
            if sys.argv[1] == 'main':
                open('/tmp/n193aud/alpha.txt', 'w').write(' '.join('%.17g' % t[0] for t in num)); dens = 1-S.H(np.ones(S.NC))[1]; R0 = S.H(np.zeros(S.NC))[1]; un = {}
                for t in (.005, .01, .02, .03, .1, .3):
                    x = S.solve(t, tol=1e-11); r = 0
                    for j in range(2, q+1): r += (-1)**j*(j-1)*comb(q, j)*((1-t)**-2*(S.H((1-t)**3*(1-j/q*(1-x)))[1]-R0)+(1-t)*R0)
                    un[t] = r
                print("d=%d q=%d: density of I on the tree %.6f, uncoloured vertices of F: %s" % (d, q, dens, ", ".join("t=%.3f: %.5f" % (t, un[t]) for t in un)), flush=True)
                for N, seed in ((100000, 5), (1000000, 6), (4000000, 7)):
                    o = subprocess.run(['nice', '-n', '10', '/tmp/n193aud/mc', str(d), str(q), str(N), str(seed), 'control', '/tmp/n193aud/alpha.txt'], capture_output=True, text=True).stdout.split('\n'); print("   ", o[0], "|", o[1], "|", o[2], flush=True)
            else:
                best = (0, 0); x = None
                for t in np.concatenate([np.linspace(.002, .012, 6), np.linspace(.0125, .0155, 31), np.linspace(.017, .05, 8)]):
                    x = S.solve(t, x, tol=1e-13); A = S.M(x, t); r = np.abs(np.linalg.eigvals(A)).max(); best = max(best, (r, t))
                print("d=%d q=%d: spectral radius of M(x(t),t), full matrix, 45 values of t: maximum %.5f at t = %.4f" % (d, q, *best), flush=True)
