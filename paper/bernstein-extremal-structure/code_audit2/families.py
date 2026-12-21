# Independent check of Sections 3-6 and 10.2: best polynomials (family I) and the
# polynomials with one alternation point less and a prescribed error (family II).
# Variable t = x^2 on [0,1]; Delta(t) = q(t) - t^(p/2); G = sigma*Delta/M.
import mpmath as mp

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
            x = t[i]; lo = (t[i-1]+t[i])/2; hi = (t[i]+t[i+1])/2
            for _ in range(8):
                s = d1(x)/d2(x); y = x - s
                if not (lo < y < hi):
                    y = (x+lo)/2 if y <= lo else (x+hi)/2
                if abs(y-x) < mp.mpf(10)**(-mp.mp.dps+12):
                    x = y; break
                x = y
            shift = max(shift, abs(x-t[i])/t[i]); new.append(x)
        new.append(t[-1]); t = new
        if shift < mp.mpf(10)**(-mp.mp.dps//2): break
    return a, M_, t, shift

if __name__ == '__main__':
    setup(60)
    import random
    random.seed(155)
    print('p  m fam | ell  signs of eps_1..eps_m | #|G|=1 | sigma(-1)^ell a_m>0 | min dist of G(Q) to [-1,1] | min,max of Re Phi - 2 ell Re arcsin | Stieltjes sign')
    for p in ['0.5', '1', '1.5', '3', '3.7', '5.3', '7.2']:
        for fam in (1, 2):
            r = int(mp.floor(mp.mpf(p)/2)); sig = (-1)**r
            m = r+5
            if fam == 1:
                a, M, t, sh = solve_family(p, m, 1)
            else:
                _, Mprev, _, _ = solve_family(p, m-1, 1)
                M = Mprev*mp.mpf('1.7')
                a, M, t, sh = solve_family(p, m, 2, M)
            ell = m+1 if fam == 1 else m
            h = mp.mpf(p)/2
            eps = [sig*(-1)**j*a[j] for j in range(m+1)]
            sg = ''.join('+' if e > 0 else '-' if e < 0 else '0' for e in eps[1:])
            G = lambda z: sig*(sum(a[j]*z**(2*j) for j in range(m+1)) - z**(2*h))/M
            # grid check of |G|<=1 on [0,1] and |G|>1 beyond 1
            mx = max(abs(G(mp.mpf(k)/400)) for k in range(401))
            out = min(abs(G(1+mp.mpf(k)/50)) for k in range(1, 60))
            # continuous lift Phi along paths from 0, compare with arcsin
            def dist(w):
                x = mp.re(w); y = mp.im(w)
                if abs(x) <= 1: return abs(y)
                return abs(w-mp.sign(x))
            dmin = mp.inf; lo = mp.inf; hi = -mp.inf
            for _ in range(14):
                th = mp.mpf(random.uniform(0.02, 1.55)); R = mp.mpf(random.choice([0.3, 0.7, 1.0, 1.6, 3.0]))
                z1 = R*mp.expj(th)
                N = 1500; phi = mp.mpc(0)
                for k in range(1, N+1):
                    z = z1*(mp.mpf(k)/N)**2
                    g = G(z); w = mp.acos(g)
                    best = None
                    base = mp.floor(mp.re(phi)/(2*mp.pi))
                    for s in (1, -1):
                        for n in (-1, 0, 1, 2):
                            c = s*w + 2*mp.pi*(base+n)
                            d = abs(c-phi)
                            if best is None or d < best[0]: best = (d, c)
                    phi = best[1]
                    dmin = min(dmin, dist(g)/ (abs(z)**min(mp.mpf(p), 2)))
                if mp.im(phi) < 0: phi = mp.conj(phi)  # sign convention; must not happen
                val = mp.re(phi) - 2*ell*mp.re(mp.asin(z1))
                lo = min(lo, val); hi = max(hi, val)
            print(p, m, fam, '|', ell, sg, '|', len(t), '|', sig*(-1)**ell*a[m] > 0, '|', mp.nstr(dmin, 5), '|', mp.nstr(lo, 6), mp.nstr(hi, 6), '| max|G| on [0,1]', mp.nstr(mx, 12), ' min|G| on (1,2.2]', mp.nstr(out, 6), 'eps0/M', mp.nstr(eps[0]/M, 10), 'conv', mp.nstr(sh, 3))
