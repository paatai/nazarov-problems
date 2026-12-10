"""R2 controls: (1) negative controls (one coefficient changed by 1; one multiplier dropped; theta-dependence broken) must fail;
(2) every P_r and Q vanish on the prism boundary family Z = D_l = 0 (y = z3 = d0 = a_l = w_l = v_l = e_l = 0, k0 = 0,
k_l = A_0 sig_0 / A_l - 4 H_l) for random positive t, masses, a0, x -- exact rationals."""
import json, os, sys, random
from fractions import Fraction
sys.path.insert(0, os.path.dirname(__file__))
from polysys import System, parse_var, parse_eq

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, '..', 'code_F', 'cert_P5_free_homog.json')))
N = 4
S = System(N, masses=True)
P = S.residuals()
cvars = [parse_var(v) for v in d['variables']]
perm = [S.index[k] for k in cvars]


def build(mult):
    lam = {}
    for ename, terms in mult.items():
        dd = {}
        for ev, c in terms:
            my = [0] * len(S.keys)
            for i, x in enumerate(ev):
                my[perm[i]] += x
            dd[tuple(my)] = dd.get(tuple(my), 0) + c
        lam[parse_eq(ename)] = S.ctx.from_dict(dd) if dd else S.zero
    Q = S.zero
    for r in P:
        if r in lam and not lam[r].is_zero():
            Q += lam[r] * P[r]
    return lam, Q


def nonneg(Q):
    cs = [int(c) for c in Q.coeffs()]
    return len(cs) > 0 and min(cs) >= 0


lam, Q = build(d['multipliers'])
print('original: Q >= 0:', nonneg(Q))
random.seed(3)
fails = 0
trials = 0
for _ in range(20):
    m = json.loads(json.dumps(d['multipliers']))
    eq = random.choice([e for e in m if m[e]])
    i = random.randrange(len(m[eq]))
    delta = random.choice([-1, 1])
    m[eq][i][1] += delta
    _, Qm = build(m)
    trials += 1
    fails += (not nonneg(Qm))
    if nonneg(Qm):
        print('  not rejected: %s term %d changed by %+d (the perturbed identity is again a valid certificate)' % (eq, i, delta))
print('negative control A (one coefficient +-1, 20 trials): rejected %d of %d' % (fails, trials))
fails = 0
eqs = [e for e in d['multipliers'] if d['multipliers'][e]]
for eq in eqs:
    m = json.loads(json.dumps(d['multipliers']))
    m[eq] = []
    _, Qm = build(m)
    fails += (not nonneg(Qm))
print('negative control B (one multiplier dropped, %d equations): rejected %d of %d' % (len(eqs), fails, len(eqs)))
# negative control C: replace residuals by the system with theta_12 shifted (t12 -> t12 + 1 inside the residuals)
sub = []
for k in S.keys:
    g = S.g[k]
    sub.append(g + 1 if k == ('t', 1, 2) else g)
Qc = S.zero
for r in P:
    if not lam[r].is_zero():
        Qc += lam[r] * P[r].compose(*sub)
print('negative control C (t12 -> t12+1 in the residuals only): Q >= 0:', nonneg(Qc))

# prism family
random.seed(11)
okall = True
for trial in range(5):
    val = {k: Fraction(0) for k in S.keys}
    for k in S.keys:
        if k[0] in ('t', 's', 'sq', 'x', 'a0'):
            val[k] = Fraction(random.randint(1, 9), random.randint(1, 9))
    # k0 = 0; k_l from C_l: A0 sig0 = A_l sig_l
    A0 = val[('a0',)] + 4 * sum(val[('s', l)] * val[('x', l)] for l in range(1, N + 1)) + \
        4 * sum(val[('t', l, m)] * val[('s', l)] * val[('s', m)] for l in range(1, N + 1) for m in range(l + 1, N + 1))
    H0 = val[('sq',)]
    sig0 = 4 * H0
    for l in range(1, N + 1):
        Al = 4 * val[('sq',)] * val[('s', l)]
        Hl = val[('x', l)] + sum(val[('t', min(l, m), max(l, m))] * val[('s', m)] for m in range(1, N + 1) if m != l)
        val[('k', l)] = A0 * sig0 / Al - 4 * Hl
    args = [val[k] for k in S.keys]
    # evaluate with exact rationals: use fmpq via Fraction -> evaluate dict manually
    def ev(p):
        tot = Fraction(0)
        for mon, c in zip(p.monoms(), p.coeffs()):
            term = Fraction(int(c))
            for i, e in enumerate(mon):
                if e:
                    term *= args[i] ** int(e)
            tot += term
        return tot
    vals = {r: ev(P[r]) for r in P}
    qv = ev(Q)
    ok = all(v == 0 for v in vals.values()) and qv == 0
    okall &= ok
print('prism family (5 random exact points): all P_r = 0 and Q = 0:', okall)
