# Curated by Paata Ivanisvili
# Numerical sanity checks for the paper "Sums of two central Cantor sets with algebraic ratios".
# They are not used in the proofs.
#  (1) Lemma 2.1, inequality (2.4): |cos(pi u)|^{p_*} <= phi_tau(u), and the product bound of Lemma 2.2.
#  (2) Lemma 4.1: corrections and prefixes defined by the minimal polynomial.
#  (3) Lemma 9.2: states, window corrections and the clock.
from mpmath import mp, mpf, sqrt, log, floor, nint, cos, pi, polyroots
import random, math
mp.dps = 420
random.seed(1)
S2, S3, S10 = sqrt(mpf(2)), sqrt(mpf(3)), sqrt(mpf(10))
SAL = max(r.real for r in polyroots([1, -2, -2, -2, 1], maxsteps=500, extraprec=2000) if abs(r.imag) < mpf(10)**-200)
# value, coefficients a_0,...,a_D of the primitive minimal polynomial
B = {'5/2': (mpf(5)/2, [-5, 2]), '7/3': (mpf(7)/3, [-7, 3]), '3': (mpf(3), [-3, 1]), '4': (mpf(4), [-4, 1]),
     '5': (mpf(5), [-5, 1]), '9': (mpf(9), [-9, 1]), 'sqrt10': (S10, [-10, 0, 1]), '2+sqrt3': (2+S3, [1, -4, 1]),
     '3+sqrt2': (3+S2, [7, -6, 1]), '(5+sqrt3)/2': ((5+S3)/2, [11, -10, 2]),
     '3*2^(1/3)': (3*mpf(2)**(mpf(1)/3), [-54, 0, 0, 1]), 'Salem 2.89': (SAL, [1, -2, -2, -2, 1])}

def masks():
    for b, g in (('5/2', '5'), ('3', '4'), ('7/3', '9'), ('3', '2+sqrt3'), ('3', 'sqrt10')):
        s = float(log(2)/log(B[b][0]) + log(2)/log(B[g][0]))
        m = 4
        while s*(1-math.log2(1+2/m)) <= 1: m += 1
        ka = 1/m; ps = 2-2*ka; tau = ka/2
        worst = max(abs(math.cos(math.pi*u/4000))**ps
                    / ((2*ka+(1-2*ka)*math.cos(math.pi*u/4000)**2)*math.exp(-2*tau*math.sin(math.pi*u/4000)**2)) for u in range(2001))
        print('(1) (%s,%s): d_a+d_b=%.4f kappa=1/%d p_*=%.4f max of the ratio in (2.4)=%.12f' % (b, g, s, m, ps, worst))
        assert worst <= 1+1e-12

def prefixes():
    for name, (b, P) in B.items():
        assert abs(sum(c*b**e for e, c in enumerate(P))) < mpf(10)**-150
        D = len(P)-1; n1 = sum(map(abs, P))
        q = [sum(P[D-i]*b**(-i) for i in range(t+1)) for t in range(D)]
        qb = sum(q); dP = sum(e*c*b**(e-1) for e, c in enumerate(P) if e)
        assert abs(qb-b**(1-D)*dP) < mpf(10)**-150
        worst = 0; quiet = 0
        for _ in range(40):
            w = mpf(random.uniform(-3, 3)) if random.random() < .5 else mpf(random.randint(1, 500))*b**(-random.randint(1, 8))
            J = 25
            k = [int(nint(b**j*w)) for j in range(J+1)]; e = [abs(b**j*w-k[j]) for j in range(J+1)]
            pre = lambda JJ: sum(q[t]*b**(t-JJ)*k[JJ-t] for t in range(D))/qb
            c = {j: sum(P[i]*k[j-D+i] for i in range(D+1)) for j in range(D, J+1)}
            for j in c:
                assert abs(c[j]) <= n1/2
                if c[j]: assert max(e[j-D:j+1]) >= mpf(1)/n1-mpf(10)**-100
                else: quiet += 1
            tel = pre(D-1)
            for j in range(D, J+1):
                tel += c[j]*b**(-j)/qb
                assert abs(tel-pre(j)) < mpf(10)**-100
                worst = max(worst, abs(w-pre(j))*b**j)
        print('(2) %-12s degree %d |P|_1=%d q_b=%.5f max b^J|w-prefix|=%.4f zero corrections %d' % (name, D, n1, float(qb), float(worst), quiet))

def states():
    for x, y in (('5/2', '5'), ('7/3', '9'), ('3', 'sqrt10'), ('3', '(5+sqrt3)/2'), ('3', '2+sqrt3'), ('2+sqrt3', '3+sqrt2'), ('Salem 2.89', '4')):
        (b, Pb), (g, Pg) = B[x], B[y]
        th = log(b)/log(g); Db, Dg = len(Pb)-1, len(Pg)-1
        k = lambda h: int(floor(h*th))
        L0 = max(Db, int(mp.ceil((Dg+1)/th))); cs = 1/(4*mpf(max(sum(map(abs, Pb)), sum(map(abs, Pg)))))
        quiet = adv = 0; mx = [0, 0]
        for _ in range(40):
            n = random.randint(30, 60); d = random.randint(0, 40); lam = random.choice([mpf(1), S2, mpf('0.37'), pi])
            z = random.choice([random.randint(0, int(b**n)), int(nint(b**random.randint(1, n-1))), int(nint(b**(n-3)+b**(n//2)))])
            chi = mpf(random.randint(334, 666))/1000
            l = [k(d+n-i) for i in range(n+1)]
            r = [(b**(i-n)*z, lam*b**d*g**(-l[i])*z) for i in range(n+1)]
            st = [tuple(int(floor(t+chi)) for t in p) for p in r]
            ds = [max(abs(t-nint(t)) for t in p) for p in r]
            til = {l[i]: st[i][1] for i in range(n+1)}
            for i in range(L0, n+1):
                assert all(l[i]+j in l[i-L0:i] for j in range(1, Dg+1)) and l[i]+Dg <= l[0]
                a = l[i] < l[i-1]; adv += a
                c1 = sum(Pb[e]*st[i-Db+e][0] for e in range(Db+1))
                c2 = sum(Pg[e]*til[l[i]+Dg-e] for e in range(Dg+1)) if a else 0
                assert 3*abs(c1) <= 2*sum(map(abs, Pb)) and 3*abs(c2) <= 2*sum(map(abs, Pg))
                mx = [max(mx[0], abs(c1)), max(mx[1], abs(c2))]
                if max(ds[i-L0:i+1]) < cs: quiet += 1; assert c1 == c2 == 0
                assert Pb[Db]*st[i][0] == c1-sum(Pb[e]*st[i-Db+e][0] for e in range(Db))
                assert (Pg[Dg]*st[i][1] == c2-sum(Pg[e]*til[l[i]+Dg-e] for e in range(Dg))) if a else st[i][1] == st[i-1][1]
        print('(3) (%s,%s): theta=%.4f L_0=%d max|c_1|,|c_2|=%s quiet windows %d advances %d' % (x, y, float(th), L0, mx, quiet, adv))

print('Curated by Paata Ivanisvili'); masks(); prefixes(); states(); print('all checks passed')
