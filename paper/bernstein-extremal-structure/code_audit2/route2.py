# Numerical test of the formulas used in the independent derivation (Section 3 of the report).
import mpmath as mp, random
from families import setup, solve_family
from limit import Lim, rich
setup(50); random.seed(7)

print('A. Stieltjes representation: (Delta - sigma c M)/X_c = kappa + (s/pi) int_0^inf x^(p/2) dx / (X_c(-x)(x+t)), both families')
for p in ['0.5', '1', '3', '3.7']:
    h = mp.mpf(p)/2; r = int(mp.floor(h)); sig = (-1)**r; s = mp.sin(mp.pi*h); m = r+4
    for fam in (1, 2):
        if fam == 1: a, M, t, sh = solve_family(p, m, 1); ell = m+1; kappa = mp.mpf(0)
        else:
            M = solve_family(p, m-1, 1)[1]*mp.mpf('1.4'); a, M, t, sh = solve_family(p, m, 2, M); ell = m; kappa = a[m]
        D = lambda x: mp.polyval(a[::-1], x) - x**h
        worst = mp.mpf(0)
        for c in (mp.mpf('-0.8'), mp.mpf('0.3')):
            z = []
            for j in range(ell):                      # one zero of G - c in each alternation interval
                lo, hi = t[j], t[j+1]; g = lambda x: sig*D(x)/M - c; s0 = mp.sign(g(lo) if j else 1-c)
                for _ in range(170):
                    mid = (lo+hi)/2
                    if mp.sign(g(mid)) == s0: lo = mid
                    else: hi = mid
                z.append((lo+hi)/2)
            X = lambda x: mp.fprod(x-w for w in z)
            for _ in range(2):
                tt = mp.mpc(random.uniform(-2, 2), random.uniform(0.2, 2))
                I = mp.quad(lambda y: 2*y*(y*y)**h/(X(-y*y)*(y*y+tt)), [0, 0.02, 0.1, 0.3, 0.7, 1.5, 4, 20, mp.inf])
                worst = max(worst, abs((D(tt)-sig*c*M)/X(tt) - kappa - s/mp.pi*I)/abs((D(tt)-sig*c*M)/X(tt)))
        print('   p=%s family %d: largest relative error %s' % (p, fam, mp.nstr(worst, 2)))

print('B. For the extremal function: psi_0\'(z) has positive imaginary part in the first quadrant; Re psi_0 > Re z; Im psi_0 - Im z in (0,pi)')
def psi(o, z):
    vals = []
    for m, a, M, t in o.dat:
        w = -1j*z/(2*m); vals.append(o.sig*(mp.polyval(a[::-1], w*w) - w**o.p)/M)
    re = rich(o.ms, [mp.re(v) for v in vals])[0]; im = rich(o.ms, [mp.im(v) for v in vals])[0]
    w = mp.acosh(mp.mpc(re, im)); y = mp.im(z)
    cand = [sg*w + 2j*mp.pi*k for sg in (1, -1) for k in range(-3, 6)]
    cand = [c for c in cand if mp.re(c) > 0 and y-1e-9 < mp.im(c) < y+mp.pi+1e-9]
    return cand
for p in ['0.5', '1', '3']:
    o = Lim(p, ms=(8, 11, 14, 17, 20)); mn = mp.inf; mr = mp.inf; bad = 0; multi = 0
    for _ in range(120):
        z = mp.mpc(random.uniform(0.05, 6), random.uniform(0.05, 6)); d = mp.mpf(10)**(-6)
        A, B = psi(o, z), psi(o, z+d)
        if len(A) != 1: multi += 1
        if not A or not B: bad += 1; continue
        der = min(((b-a_)/d for a_ in A for b in B), key=abs)
        mn = min(mn, mp.im(der)); mr = min(mr, min(mp.re(a_) for a_ in A)-mp.re(z))
    print('   p=%s: min Im psi_0\' = %s, min(Re psi_0 - Re z) = %s, points without admissible branch %d, with several %d' % (p, mp.nstr(mn, 4), mp.nstr(mr, 4), bad, multi))

print('C. sin v <= x^p/(L sinh x) for the extremal function (consequence of u > x), and phi_0(x_k) = k pi, x_k <= k pi')
for p in ['0.5', '1', '3']:
    o = Lim(p, ms=(8, 11, 14, 17, 20))
    q = max(mp.sin(o.psi(x)[1])*o.L*mp.sinh(x)/mp.mpf(x)**o.p for x in [mp.mpf(k)/5 for k in range(1, 40)])
    print('   p=%s: max of sin v * L sinh x / x^p = %s' % (p, mp.nstr(q, 6)))
