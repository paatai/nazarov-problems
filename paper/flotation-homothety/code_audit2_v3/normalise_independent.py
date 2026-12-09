"""Audit 2 (v3): independent interval evaluation of the normalisation constant (5.6) of Lemma 5.13.

Own implementation, written from the text of Step 4 (not from chain_interval.py): the incomplete Bell
polynomials are generated as polynomials with sympy (exact integer coefficients) and evaluated in mpmath
interval arithmetic; eta and s enter as exact decimal strings.  Prints the full upper endpoints.
Also scans eta in a fine grid to confirm monotonicity of C_M(eta) = RHS/eta below 0.01.
"""
import math
import sympy as sp
from mpmath import iv, mpf, mp

iv.dps = 50


def C_M(M, eta_str, s_str):
    eta = iv.mpf(eta_str)
    s = iv.mpf(s_str)
    nu = 3 * eta
    ch = lambda x: (iv.exp(x) + iv.exp(-x)) / 2
    sh = lambda x: (iv.exp(x) - iv.exp(-x)) / 2
    W0 = (ch(2 * nu) - 1) + sh(2 * nu)
    Ws = (ch(2 * nu) - 1) + sh(2 * nu) * ch(s)
    assert Ws.b < 1
    Ma0 = W0 / (1 + iv.sqrt(1 - W0))
    Ma = Ws / (1 + iv.sqrt(1 - Ws))
    Mt0 = W0 / (1 - W0)
    Mt = Ws / (1 - Ws)
    rho = s / 2
    alpha = {0: 1 + Ma0}
    for j in range(1, M + 1):
        alpha[j] = math.factorial(j) * Ma / rho ** j
    x = {1: 1 + Mt0}
    for j in range(1, M):
        x[j + 1] = math.factorial(j) * Mt / rho ** j
    xs = sp.symbols('x1:%d' % (M + 2))
    best_beta = None
    for k in range(0, M + 1):
        tot = iv.mpf(1) if k == 0 else iv.mpf(0)      # B_{0,0} = 1; B_{n,0} = 0 for n >= 1
        for n in range(max(k, 1), M + 1):
            if k == 0:
                continue
            poly = sp.Poly(sp.bell(n, k, xs[:n - k + 1]), *xs[:n - k + 1])
            val = iv.mpf(0)
            for mon, coef in poly.terms():
                assert coef >= 0
                term = iv.mpf(int(coef))
                for i, e in enumerate(mon):
                    if e:
                        term = term * x[i + 1] ** e
                val = val + term
            tot = tot + val
        if best_beta is None or tot.b > best_beta.b:
            best_beta = tot
    beta = best_beta
    Lm = None
    for k in range(0, M + 1):
        tot = iv.mpf(0)
        for n in range(k, M + 1):
            tot = tot + math.comb(n, k) * alpha[n - k]
        if Lm is None or tot.b > Lm.b:
            Lm = tot
    AM = Ma0 + sum((alpha[j] for j in range(1, M + 1)), iv.mpf(0))
    m0 = Ma0 + (1 + Ma0) * eta
    assert m0.b < 1
    rhs = (AM + Lm * beta * eta + m0) / (1 - m0)
    return rhs / eta, dict(Ws=Ws, beta=beta, L=Lm, A=AM / eta, m0=m0)


for M, s in ((4, '2.65'), (9, '2.80'), (5, '2.742')):
    c, p = C_M(M, '0.01', s)
    print('M = %d, s = %s, eta = 0.01:  C_M <= %s   (W_s <= %s, beta_M <= %s, L_M <= %s, A_M/eta <= %s, m_0 <= %s)'
          % (M, s, mp.nstr(mpf(c.b), 12), mp.nstr(mpf(p['Ws'].b), 8), mp.nstr(mpf(p['beta'].b), 8),
             mp.nstr(mpf(p['L'].b), 8), mp.nstr(mpf(p['A'].b), 8), mp.nstr(mpf(p['m0'].b), 8)))
# monotonicity in eta on a grid (the proof's argument; here only a numerical confirmation)
prev = None
ok = True
for i in range(1, 101):
    e = '%.6f' % (0.0001 * i)
    c = C_M(4, e, '2.65')[0].b
    if prev is not None and c < prev:
        ok = False
    prev = c
print('C_4(eta) non-decreasing on the grid eta = 0.0001, 0.0002, ..., 0.01:', ok)
# the paper's gamma for m = 9 (Remark 6.2(i)) and the quoted products
print('2e-6 / 1.739e8 >= %s' % mp.nstr(mpf((iv.mpf('2e-6') / iv.mpf('1.739e8')).a), 8))
print('357.6 * 3.8e-7 = %s < 1.37e-4 ; 357.6 * 1.95e-7 = %s < 7.0e-5'
      % (mp.nstr(mpf((iv.mpf('357.6') * iv.mpf('3.8e-7')).b), 8), mp.nstr(mpf((iv.mpf('357.6') * iv.mpf('1.95e-7')).b), 8)))
print('189.3 * 1.37e-4 = %s < 0.026 ; 310.1 * 7.0e-5 = %s < 0.02173'
      % (mp.nstr(mpf((iv.mpf('189.3') * iv.mpf('1.37e-4')).b), 8), mp.nstr(mpf((iv.mpf('310.1') * iv.mpf('7.0e-5')).b), 8)))
for G, eps in (('1.37e-4', '1/9'), ('7.0e-5', '0.152')):
    Gi = iv.mpf(G)
    e = iv.mpf(1) / 9 if eps == '1/9' else iv.mpf(eps)
    print('pi((1+G)/(1-G))^2 eps for G = %s, eps = %s: <= %s' % (G, eps, mp.nstr(mpf((iv.pi * ((1 + Gi) / (1 - Gi)) ** 2 * e).b), 8)))
print('1/2 - 0.152 = 0.348; 1/2 - 1/9 = 7/18 = %s' % mp.nstr(mpf(7) / 18, 8))
