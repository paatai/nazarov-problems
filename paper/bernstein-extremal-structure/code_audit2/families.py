# Independent check of Sections 3-6 and 10.2: best polynomials (family I) and the
# polynomials with one alternation point less and a prescribed error (family II).
# Variable t = x^2 on [0,1]; Delta(t) = q(t) - t^(p/2); G = sigma*Delta/M.
import mpmath as mp
import numpy as np

def setup(dps):
    mp.mp.dps = dps

def solve_family(p, m, fam, M=None, iters=60):
    """Return (coefficients a_0..a_m of q, M, alternation points t_j)."""
    p = mp.mpf(p); h = p/2; r = int(mp.floor(h)); sig = (-1)**r
    ell = m+1 if fam == 1 else m
    t = [mp.sin(mp.pi*j/(2*ell))**2 for j in range(ell+1)]
    t[0] = mp.mpf(0); t[-1] = mp.mpf(1)
    f = lambda x: x**h if x > 0 else mp.mpf(0)
    for it in range(iters):
        if fam == 1:
            A = mp.matrix(ell+1, ell+1); b = mp.matrix(ell+1, 1)
            for i, x in enumerate(t):
                w = mp.mpf(1)
                for j in range(m+1):
                    A[i, j] = w; w *= x
                A[i, m+1] = -sig*(-1)**i
                b[i] = f(x)
            sol = mp.lu_solve(A, b)
            a = [sol[j] for j in range(m+1)]; M_ = sol[m+1]
        else:
            A = mp.matrix(ell+1, ell+1); b = mp.matrix(ell+1, 1)
            for i, x in enumerate(t):
                w = mp.mpf(1)
                for j in range(m+1):
                    A[i, j] = w; w *= x
                b[i] = f(x) + sig*(-1)**i*M
            sol = mp.lu_solve(A, b)
            a = [sol[j] for j in range(m+1)]; M_ = mp.mpf(M)
        d1 = lambda x: sum(j*a[j]*x**(j-1) for j in range(1, m+1)) - h*x**(h-1)
        d2 = lambda x: sum(j*(j-1)*a[j]*x**(j-2) for j in range(2, m+1)) - h*(h-1)*x**(h-2)
        new = [t[0]]; shift = mp.mpf(0)
        for i in range(1, ell):
            # locate the extremum of (sign)*Delta between the neighbours on a grid in x = sqrt(t), then Newton
            xl, xr = mp.sqrt(t[i-1]), mp.sqrt(t[i+1]); s0 = sig*(-1)**i; best = None
            for k in range(1, 60):
                xx = xl + (xr-xl)*k/60; tt = xx*xx
                val = s0*(mp.polyval(a[::-1], tt) - tt**h)
                if best is None or val > best[0]: best = (val, tt)
            x = best[1]; step = (xr-xl)/60
            for _ in range(60):
                y = x - d1(x)/d2(x)
                if y <= 0 or abs(mp.sqrt(y)-mp.sqrt(x)) > step: y = x
                if abs(y-x) < mp.mpf(10)**(-mp.mp.dps+12): x = y; break
                x = y
            shift = max(shift, abs(x-t[i])/t[i]); new.append(x)
        new.append(t[-1]); t = new
        if shift < mp.mpf(10)**(-mp.mp.dps//2): break
    return a, M_, t, shift

def lift(coef, M, sig, h, z1, N=1200):
    """Continuous branch of arccos G along a path from 0 to z1 (double precision)."""
    s = np.linspace(0, 1, N+1)[1:]**2
    z = z1*s
    w = z*z
    G = sig*(np.polyval(coef[::-1], w) - z**(2*h))/M
    phi = 0j; vals = np.empty(N, complex)
    A = np.arccos(G)
    for k in range(N):
        base = np.floor(phi.real/(2*np.pi))
        c = np.array([sg*A[k] + 2*np.pi*(base+n) for sg in (1, -1) for n in (-1, 0, 1, 2)])
        phi = c[np.argmin(abs(c-phi))]
        vals[k] = phi
    return z, G, vals

if __name__ == '__main__':
    setup(50)
    rng = np.random.default_rng(155)
    print('p m fam | ell | signs of eps_1..eps_m | sigma(-1)^ell a_m>0 | eps0/M | max|G| on [0,1] | min|G| on (1,2.2]')
    print('   | min over paths of dist(G,[-1,1])/|z|^min(p,2) | range of Re Phi - 2 ell Re arcsin | min Im Phi')
    for p in ['0.5', '1', '1.5', '3', '3.7', '5.3', '7.2']:
        for fam in (1, 2):
            r = int(mp.floor(mp.mpf(p)/2)); sig = (-1)**r
            m = r+4
            if fam == 1:
                a, M, t, sh = solve_family(p, m, 1)
            else:
                _, Mprev, _, _ = solve_family(p, m-1, 1)
                M = Mprev*mp.mpf('1.7')
                a, M, t, sh = solve_family(p, m, 2, M)
            ell = m+1 if fam == 1 else m
            h = float(p)/2
            eps = [sig*(-1)**j*a[j] for j in range(m+1)]
            sg = ''.join('+' if e > 0 else '-' if e < 0 else '0' for e in eps[1:])
            c = np.array([float(x) for x in a]); Mf = float(M)
            x = np.linspace(0, 1, 4001); g = sig*(np.polyval(c[::-1], x*x)-x**(2*h))/Mf
            y = np.linspace(1.001, 2.2, 500); g2 = sig*(np.polyval(c[::-1], y*y)-y**(2*h))/Mf
            lo, hi, dm, im = np.inf, -np.inf, np.inf, np.inf
            for _ in range(60):
                th = rng.uniform(0.01, np.pi/2-0.005); R = rng.choice([0.2, 0.5, 0.8, 1.0, 1.3, 2.0, 4.0])
                z1 = R*np.exp(1j*th)
                z, G, ph = lift(c, Mf, sig, h, z1)
                d = np.where(abs(G.real) <= 1, abs(G.imag), abs(G-np.sign(G.real)))
                dm = min(dm, (d/abs(z)**min(2*h, 2)).min()); im = min(im, ph.imag.min())
                v = ph.real - 2*ell*np.arcsin(z).real
                lo = min(lo, v.min()); hi = max(hi, v.max())
            print(p, m, fam, '|', ell, '|', sg, '|', bool(sig*(-1)**ell*a[m] > 0), '|', mp.nstr(eps[0]/M, 10), '| %.10f | %.6f' % (abs(g).max(), abs(g2).min()))
            print('   | %.3e | [%.6f, %.6f] pi=%.6f | %.2e | Remez step %s' % (dm, lo, hi, np.pi, im, mp.nstr(sh, 2)))
