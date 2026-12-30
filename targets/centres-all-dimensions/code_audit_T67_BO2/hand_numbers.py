# Curated by Paata Ivanisvili
# T67, Section 6.3, 6.4: every number that is used in the hand part, recomputed in ball arithmetic (python-flint, arb).
from flint import arb, fmpq, ctx
ctx.prec = 120
I = lambda s: arb(fmpq(*map(int, (lambda a, b: (a + b, 10 ** len(b)))(*s.split('.'))))) if '.' in s else arb(int(s))
up = lambda x: float(x.upper()) * (1 + 1e-15) if x > 0 else float(x.upper()); lo = lambda x: float(x.lower()) * (1 - 1e-15) if x > 0 else float(x.lower())
pi = arb.pi()
gam = {10: arb(768) / (945 * pi), 11: arb(945) / 3840}       # gamma_d = Gamma(d/2)/(sqrt(pi) Gamma((d+1)/2))
EG = {10: arb(2).sqrt() * 24 / (arb(105) / 16 * pi.sqrt()), 11: arb(2).sqrt() * (arb(945) / 32 * pi.sqrt()) / 24}   # E|G'| in R^n
ok = True


def need(name, cond, *vals):
    global ok
    ok &= bool(cond); print(('ok   ' if cond else 'FAIL ') + name, *['%.6f' % v for v in vals])


for d in (10, 11):
    n = d - 1; g = gam[d]; th = g / (d - 2); k = (pi / 8).sqrt() * EG[d]
    print(f'--- d = {d}: gamma = {lo(g):.6f}, theta = {lo(th):.6f}, k = {lo(k):.6f}')
    # Lemma 6.2: phi = angle(q,e) <= arccos t + arcsin(sqrt(1-t^2)/((d-2)(1-theta)+t)), t >= .945
    N0 = (d - 2) * (1 - th)
    t = I('0.945'); phi = t.acos() + ((1 - t * t).sqrt() / (N0 + t)).asin()
    print(f'     (d-2)zeta+t >= {lo(N0+t):.4f} at t = .945; phi <= {up(phi):.5f} (text: .37)')
    need('.17 cos^2(phi) > .1035', lo(I('0.17') * phi.cos() ** 2) > 0.1035, lo(I('0.17') * phi.cos() ** 2))
    # ratio phi_lower/sqrt(2 eps) on (0,.055]: subdivide; near 0 use arccos(1-e) >= sqrt(2e), arcsin x <= x/sqrt(1-x^2)
    worst, worst2 = 9, 9
    M = 4000
    for i in range(M):
        e1, e2 = arb(55 * i) / (1000 * M), arb(55 * (i + 1)) / (1000 * M); e = e1.union(e2)
        x = (1 - e / 2).sqrt() / (N0 + 1 - e)                                  # sqrt(1-t^2)/sqrt(2e) / (N0+t)
        r = 1 - x / (1 - 2 * e * x * x).sqrt()                                 # lower bound of phi/sqrt(2e): arcsin X <= X/sqrt(1-X^2)
        worst = min(worst, lo(r))
        s = (arb(lo(r)) * (2 * e2).sqrt() / 2).sin(); val = I('0.1035') * s / (1 + s) / e2     # with fixed r the quotient decreases in e
        worst2 = min(worst2, lo(val))
    need('phi/sqrt(2 eps) lower bound (text: .885, from 8.6 only .8837)', worst > 0.88, worst)
    need('.1035 s/((1+s) eps) >= .225', worst2 >= 0.225, worst2)
    need('.225 >= (1+1/1.3)/(d-2)', 0.225 >= up((1 + 1 / I('1.3')) / (d - 2)), up((1 + 1 / I('1.3')) / (d - 2)))
    # 6.4
    c0, c1 = (I('0.175'), I('0.2735')) if d == 10 else (I('0.146'), I('0.2588'))
    need('(1) constant term', up(I('2.3') * d / (n * (d - 2)) / k) <= lo(c0), up(I('2.3') * d / (n * (d - 2)) / k))
    need('(1) slope 1/(2k)', up(1 / (2 * k)) <= lo(c1), up(1 / (2 * k)))
    Mmax = (1 + I('0.1') / (d - 2)) / (1 - th); need('M <= 1.05', up(Mmax) <= 1.05, up(Mmax))
    rho = ((I('0.1') + g * I('1.05')) / (d - 2) + 1) / k; need('rho <= .573', up(rho) <= 0.573, up(rho))
    need('(3) (1.3(d-2)+3)/n', up((I('1.3') * (d - 2) + 3) / n) <= (1.49 if d == 10 else 1.48), up((I('1.3') * (d - 2) + 3) / n))
    h = (N0 * I('0.9') + 2 * I('0.81') - 1) / n; need('(4) h >= .83', lo(h) >= 0.83, lo(h))
    A = (1 + (1 - I('0.83')) / I('1.83')).sqrt(); need('A <= 1.05', up(A) <= 1.05, up(A))
    s2 = c0 + 2 * c1; need('2 rho(y)/(2-y) <= .97', up(2 * s2 * I('0.573') / (2 - 2 * I('0.573'))) <= 0.97, up(2 * s2 * I('0.573') / (2 - 2 * I('0.573'))))
    J = (s2 ** n - c0 ** n) / (n * c1); cap = I('0.0217') if d == 10 else I('0.0065'); need('int sigma^(n-1)', up(J) <= lo(cap), up(J))
    F = I('2.02') * n * cap / I('1.83'); fc = I('0.216') if d == 10 else I('0.073'); need('1-f^n <= const*rho', up(F) <= lo(fc), up(F))
    fn = 1 - fc * I('0.573'); f = (fn.log() / n).exp(); S = sum((f ** i for i in range(1, n)), arb(1)); sc = 8.4 if d == 10 else 9.8
    need('1+f+...+f^(n-1)', lo(S) >= sc, lo(S))
    G = (2 * I(str(sc)) - 2 * fc) / d; need('G/rho lower bound against (3)', lo(G) > (1.49 if d == 10 else 1.48), lo(G))
print('ALL OK' if ok else 'SOMETHING FAILS')
