# Curated by Paata Ivanisvili
# Exponents in proof_A.tex (N165, part 4), written from my own reading; exact rational arithmetic, 0 < eps <= 1/500.
# Every quantity is kappa^(c0 + c1 eps + c2 eps^2 + c3 eps^3). "X << Y" means exponent(X) - exponent(Y) > 0 for all eps in (0, 1/500].
# The difference is a polynomial d(eps) of degree <= 3. If d(0) > 0, I check d(0) > |c1| e + |c2| e^2 + |c3| e^3 at e = 1/500 (or the exact value of the
# minimum for linear d). If d(0) = 0, I check c1 > |c2| e + |c3| e^2. So the test is a proof, not a sample.
from fractions import Fraction as Fr
E0 = Fr(1, 500)
def P(*c): return tuple(Fr(x) for x in c) + (Fr(0),) * (6 - len(c))
def add(*ps): return tuple(sum(p[i] for p in ps) for i in range(6))
def sc(q, p): return tuple(Fr(q) * x for x in p)
def mul(p, q):
    r = [Fr(0)] * 6
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            if x and y: r[i + j] += x * y
    return tuple(r)
one = P(0); k = P(1); ep = P(0, 1); b = P(Fr(1, 3), 10); Y0 = b; Y = add(b, sc(-1, ep)); rho = P(Fr(1, 5)); om = P(Fr(1, 3), 1); Hs = add(k, om)
bk = add(b, sc(-1, k))                               # b/kappa = R(T); exponent -2/3 + 10 eps
def pw(p, q): return mul(p, q)                        # exponent of (kappa^p)^q, q a polynomial in eps
res = []
def positive(d):
    if d[0] > 0: return d[0] - sum(max(Fr(0), -d[i]) * E0**i for i in range(1, 6)) > 0
    if d[0] == 0: return d[1] - sum(max(Fr(0), -d[i]) * E0**(i - 1) for i in range(2, 6)) > 0
    return False
def ll(name, X, Z): d = add(X, sc(-1, Z)); res.append((name, d, positive(d)))
def eq(name, X, Z): d = add(X, sc(-1, Z)); res.append((name + '  (identity)', d, all(x == 0 for x in d)))
# 5.1 parameters
ll('kappa << b^2', k, sc(2, b)); ll('b^3 << kappa', sc(3, b), k); ll('Y0 << Y', Y0, Y); ll('Y << rho', Y, rho); ll('b << omega', b, om); ll('kappa^0.36 <= b', P(Fr(36, 100)), b)
ll('(5.3): (1+eps)^2 * 0.18 < 0.19', sc(-1, mul(mul(P(1, 1), P(1, 1)), P(Fr(18, 100)))), P(Fr(-19, 100)))
ll('(5.3): (b/kappa)^0.19 <= kappa^-0.127', sc(Fr(19, 100), bk), P(Fr(-127, 1000)))
ll('T_1 <= log(1/kappa): (1+eps)(2/3-10eps)/0.74 < 1', sc(-1, mul(P(1, 1), sc(-1 / Fr(74, 100), bk))), P(-1))
# 5.3 barrier
ll('kappa/b << kappa^(1/5)', add(k, sc(-1, b)), P(Fr(1, 5))); ll('kappa^5 << b^3 kappa^2', P(5), add(sc(3, b), sc(2, k))); ll('b << kappa^(1/5)', b, P(Fr(1, 5)))
# 5.4 stability; M_* = kappa^(4/9) e^{0.18 a t} between kappa^(4/9) and kappa^(4/9-0.127)
Mlo, Mhi = P(Fr(4, 9)), P(Fr(4, 9) - Fr(127, 1000))
ll('M_* <= kappa^0.317', Mhi, P(Fr(317, 1000))); ll('M_* << kappa^(3/10)', Mhi, P(Fr(3, 10))); ll('b^(3/2) << M_*(0)', sc(Fr(3, 2), b), Mlo)
ll('kappa^(1/2) << kappa^0.05 M_*', P(Fr(1, 2)), add(P(Fr(5, 100)), Mlo)); ll('b M_*^(1/2) << kappa^0.1 M_*', add(b, sc(Fr(-1, 2), Mlo)), P(Fr(1, 10)))
ll('M_*^(3/2) << kappa^0.15 M_*', sc(Fr(1, 2), Mhi), P(Fr(15, 100))); ll('b^(1/2) M_* << kappa^0.16 M_*', sc(Fr(1, 2), b), P(Fr(16, 100))); ll('b^(3/2) << kappa^0.05 M_*', sc(Fr(3, 2), b), add(P(Fr(5, 100)), Mlo))
# final bound: coefficients of e^{0.18 a t}
for nm, X in {'kappa^(1/2)': P(Fr(1, 2)), 'b M^(1/2)': add(b, P(Fr(2, 9))), 'M^(3/2)': P(Fr(2, 3) - Fr(127, 2000)), 'b^(1/2) M': add(sc(Fr(1, 2), b), P(Fr(4, 9))), 'b^(3/2)': sc(Fr(3, 2), b)}.items(): ll('final: ' + nm + ' << kappa^0.49', X, P(Fr(49, 100)))
ll('final: kappa^(0.488-0.127) << kappa^0.36', P(Fr(488 - 127, 1000)), P(Fr(36, 100))); ll('L1 bound: b^2 << kappa^(3/5)', sc(2, b), P(Fr(3, 5)))
# 6.3 first plateau bound: x_1(T_1) = b^2 (b/kappa)^((1+eps)^2) up to logs
ll('x_1: b^2 (b/kappa)^((1+eps)^2) << kappa^(27 eps)', add(sc(2, b), mul(bk, mul(P(1, 1), P(1, 1)))), P(0, 27)); ll('|lambda-lambda_0|: b << kappa^0.3', b, P(Fr(3, 10)))
# 6.4 velocity
for nm, X in {'kappa/Y': add(k, sc(-1, Y)), 'b^3/rho^3': add(sc(3, b), sc(-3, rho)), 'kappa/rho': add(k, sc(-1, rho)), 'rho^2': sc(2, rho), 'rho b': add(rho, b), 'b': b}.items(): ll('E: ' + nm + ' << omega', X, om)
ll('E (ii): kappa << omega Y', k, add(om, Y))
for nm, X in {'kappa/Y^2': add(k, sc(-2, Y)), 'b^3/rho^4': add(sc(3, b), sc(-4, rho)), 'kappa/rho^2': add(k, sc(-2, rho)), 'rho': rho, 'b': b}.items(): ll('Gamma: Y * ' + nm + ' << kappa^(1/10) omega', add(Y, X), add(P(Fr(1, 10)), om))
# 6.5 sharp plateau
dA = add(sc(-1, Y), sc(-1, mul(bk, mul(P(1, 1), P(1, Fr(1, 4)))))); ll('(6.12): kappa^(1/3-18eps) << Y^-1 (b/kappa)^-(1+eps)(1+eps/4)', P(Fr(1, 3), -18), dA)
ll('b << dist to y = pi', b, P(Fr(1, 3), -18)); ll('b/dist << kappa^(27 eps)', add(b, sc(-1, P(Fr(1, 3), -18))), P(0, 27)); ll('rho Y << b', add(rho, Y), b)
for nm, X in {'kappa/b': add(k, sc(-1, b)), 'kappa^(3/5)': P(Fr(3, 5)), 'b': b, 'b^3/rho^3': add(sc(3, b), sc(-3, rho)), 'kappa/Y': add(k, sc(-1, Y)), 'kappa^eps omega': add(ep, om)}.items(): ll('I: ' + nm + ' << omega', X, om)
ll('(iii): kappa Y^2 << b^3', add(k, sc(2, Y)), sc(3, b)); ll('(iii): omega << b/Y', om, add(b, sc(-1, Y))); eq('(iii): b^3/Y^3 = kappa^(3 eps)', add(sc(3, b), sc(-3, Y)), P(0, 3))
# 7
ll('Y << Z_* = b/omega', Y, add(b, sc(-1, om))); ll('kappa omega << kappa (B(Y0) <= b)', om, one); ll('kappa Y << b^2', add(k, Y), sc(2, b))
S = add(P(0, 2), b, rho, sc(2, k)); RT = sc(1, bk)
X1 = add(rho, sc(3, Y), sc(2, Hs), sc(-1, k), sc(-1, b)); eq('rho Y^3 (kappa omega)^2/(kappa b) = kappa^(9eps) b rho kappa^2', X1, add(P(0, 9), b, rho, sc(2, k)))
X2 = add(P(0, -1), sc(2, om), rho, b, k, Y); eq('kappa^-eps omega^2 rho b kappa Y = kappa^(10eps) b rho kappa^2', X2, add(P(0, 10), b, rho, sc(2, k)))
X3 = add(P(0, -1), sc(2, om), rho, b, sc(2, k), sc(2, RT)); eq('kappa^-eps omega^2 rho b h^2 R^2 = kappa^(11eps) b rho kappa^2 R(T)', X3, add(P(0, 11), b, rho, sc(2, k), RT))
ll('sizes: kappa^-eps X1 << kappa^(4eps) S', add(P(0, -1), X1), add(P(0, 4), S)); ll('sizes: X2 << kappa^(4eps) S', X2, add(P(0, 4), S)); ll('sizes: X3 << kappa^(4eps) S R(T)', X3, add(P(0, 4), S, RT))
ll('feedback: rho kappa Y0^2 Y^-4 << kappa^(1/5)', add(rho, k, sc(2, Y0), sc(-4, Y)), P(Fr(1, 5))); ll('R(T)^(1/2) << Y^(-7/2)', sc(Fr(1, 2), RT), sc(Fr(-7, 2), Y)); ll('alpha_0 << kappa^-2', add(rho, sc(3, b)), add(S, P(-2)))
bad = [r for r in res if not r[2]]
for nm, d, ok in res: print(('ok  ' if ok else 'BAD ') + f'{nm:66s} difference = {float(d[0]):.5f} + ({float(d[1]):.4f}) eps')
print('number of tests', len(res), ' failures', len(bad), [r[0] for r in bad])
