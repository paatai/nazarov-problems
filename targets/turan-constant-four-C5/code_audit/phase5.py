# Curated by Paata Ivanisvili
# Hostile audit of n129_C5: (i) (1.1) and Theta (sign and value) by numerical differentiation; (ii) arg Theta and |log Theta| for random lists,
# S|J| = s m, against B(r), r = s/c with c = 1; (iii) the inequality (5.2) with B; (iv) Lemma 1.2 for explicit univalent functions.
import sys, random, math, cmath
sys.path.insert(0, '/tmp/pylib')
from flint import arb, acb, acb_mat, ctx
from capa5 import rand_list, sep
ctx.prec = 2600
I1 = acb(0, 1)
def IL(lam, X):
    """HCIZ integral up to a constant that depends on lam only: det/Vandermonde (X real, separated)"""
    n = len(lam); M = acb_mat([[(I1*l*x).exp() for l in lam] for x in X]); d = M.det()
    v = arb(1)
    for i in range(n):
        for j in range(i): v *= X[i]-X[j]
    return d/v
def clog(z): return complex(float(abs(z).log()), float(z.arg()))
def theta(lam, s, x, xs, Tp, e):
    f = lambda a, b: IL(lam, [a, b]+Tp)
    return f(s, s+e)*f(x, xs)/(f(s, x)*f(s, xs))
if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[1])); trials = int(sys.argv[2]); e = arb('1e-9')
    # (i)
    worst = 0
    for t in range(40):
        m = rnd.randint(1, 5); L, _ = rand_list(rnd, m, rnd.uniform(.2, 2)); lam = sep(L, e)
        Tp = [arb(rnd.random()) for _ in range(m-1)]; s, x, xs = (arb(rnd.random()) for _ in range(3))
        h = arb('1e-40')
        def q(y, s0):
            v = IL(lam, [y, s0]+Tp)*(s0-y)
            for u in Tp: v *= u-y
            return v
        g = lambda s0: (q(x, s0)/q(xs, s0))
        num = (g(s+h)-g(s-h))/(2*h)/g(s)
        fo = (x-xs)*theta(lam, s, x, xs, Tp, arb('1e-60'))/((s-x)*(s-xs))
        worst = max(worst, float(abs(num-fo)/(1+abs(fo))))
    print('(1.1): largest relative error', worst)
    # (ii), (iii)
    for sp in (.44, .64, 1.0):
        B = 2*math.log((1+sp*sp)/(1-sp*sp)) if sp < 1 else float('inf')
        ma = ml = m2 = 0; am = None
        for t in range(trials):
            m = rnd.randint(1, 9); L, kind = rand_list(rnd, m, sp); lam = sep(L, e)
            mode = rnd.randint(0, 2)
            Tp = [rnd.random() for _ in range(m-1)] if mode == 0 else [1.0]*(m-1) if mode == 1 else [float(rnd.randint(0, 1)) for _ in range(m-1)]
            Tp = sep(Tp, e)
            pt = lambda: arb(rnd.choice([rnd.random(), .001*rnd.random(), 1-.001*rnd.random()]))
            s, x, xs, s2 = pt(), pt(), pt(), pt()
            th = clog(theta(lam, s, x, xs, Tp, e))
            if abs(th.imag) > ma: ma = abs(th.imag); am = (m, kind, mode)
            ml = max(ml, abs(th))
            f = lambda a, b: IL(lam, [a, b]+Tp)
            m2 = max(m2, abs(clog(f(xs, s)*f(x, s2)/(f(xs, s2)*f(x, s)))))
        print('S|J| = %.2f m: max |arg Theta| = %.4f %s, max |log Theta| = %.4f, max |(5.2)| = %.4f, B(r) = %.4f' % (sp, ma, am, ml, m2, B), flush=True)
    # (iv) univalent functions in the disc: Koebe k_a(z) = z/(1-az)^2, |a|=1; z+b/z type (meromorphic); Moebius of them; z -> ((1+z)/(1-z))^p, |p| <= 2
    fam = [lambda z, a: z/(1-a*z)**2, lambda z, a: ((1+z*a)/(1-z*a))**(1.9*abs(a)), lambda z, a: 1/(1/z+a*z) if z != 0 else 0, lambda z, a: 1/(1/z+a*z+cmath.exp(1j)*.3) if z != 0 else 0]
    worst = -9
    for t in range(20000):
        f = rnd.choice(fam); a = cmath.exp(2j*math.pi*rnd.random()) if f is not fam[1] else 1.0
        if f in fam[2:]: a *= rnd.random()**.2
        R = rnd.uniform(.1, .97); s, x, xs = (rnd.choice([rnd.uniform(-R, R), R, -R]) for _ in range(3))
        if min(abs(s-x), abs(s-xs), abs(x-xs)) < 1e-3: continue
        try:
            d = (f(s+1e-6, a)-f(s-1e-6, a))/2e-6
            th = d*(f(x, a)-f(xs, a))*(s-x)*(s-xs)/((x-xs)*(f(s, a)-f(x, a))*(f(s, a)-f(xs, a)))
        except ZeroDivisionError: continue
        worst = max(worst, abs(cmath.log(th))-2*math.log((1+R*R)/(1-R*R)))
    print('(iv) Lemma 1.2: max of |log Theta_w|-B(R) over 20000 cases: %.2e (principal branch)' % worst)
