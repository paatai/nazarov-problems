# Curated by Paata Ivanisvili
"""Negative tests of verify2_cov.py on real records: wrong certificates must be refused.   usage: python3 negtest2.py DATADIR n [k]        (k records of the dimension n, default 1)
(A) damaged records: signs, multipliers, grid, box, bounds;   (B) a record gets small multipliers of every new kind (extra radial functions, phi, kappa), chosen such that it must stay correct, then damaged versions;
(C) the constant 5.568 (Var|X|^2 <= 5.568 n) must not enter the Letwin block p11,p12,p22: certificates that would be correct with n+5.568 in the block are constructed and must be refused in both disguises.
A changed certificate that is accepted is not an error by itself: every set of multipliers that passes the tests is a proof (records with a large margin tolerate changes).  The lists marked MUST FAIL are decisive."""
import sys, json, copy, random
from collections import Counter
from flint import fmpq
import verify2_cov as W
DATA, n = sys.argv[1], int(sys.argv[2]); K = int(sys.argv[3]) if len(sys.argv) > 3 else 1; L = W.read(DATA, n, 'certs.jsonl'); proved = W.chain(n, W.read(DATA, n, 'pre.jsonl')); random.seed(5); wrong = []
dec = lambda q, d=30: '%.*f' % (d, W.fl(W.dq(q)) if not isinstance(q, float) else q); geo = lambda c: W.geometry(n, [W.dq(z) for z in c['box']], [W.dq(z) for z in c['iota']] if 'iota' in c else None)
def run(c):
    try: z = W.verify(json.loads(json.dumps(c)), proved(c)); return z[0]
    except W.Fail as e: return 'refused: %s' % e
    except (KeyError, ValueError, ZeroDivisionError, TypeError) as e: return 'refused: %s' % type(e).__name__
def must(name, c, ok=False):
    r = run(c); good = (r == 'ok') == ok
    if not good: wrong.append(name)
    print('   %-52s %-8s %s%s' % (name, 'MUST ' + ('PASS' if ok else 'FAIL'), r, '' if good else '     <<<<<< WRONG'), flush=True)
S = [c for c in L if c['type'] == 'sdp' and not isinstance(geo(c), str)]
# ------------------------------------------------------------------------------------------------ (A)
for c in random.sample(S, min(K, len(S))):
    print('(A) record', c['box'], c.get('iota'), 'a', c['a'], 'q', c['q'], run(c)); p = c['p']; f = lambda z: W.fl(W.dq(z)); tab = Counter(); small = 1e-3
    def ch(key, val, name): m = copy.deepcopy(c); m['p'][key] = val; must(name, m)
    for k in ('tau', 'taug', 'tauD', 'W1', 'W2', 'W3', 'W4', 'bb'):
        if f(p[k]) > small: ch(k, dec(-f(p[k])), 'negative ' + k)
    for k in ('eta', 'H', 'y1', 'N', 'la', 'ga', 'be'):
        if k in p and max(f(z) for z in p[k]) > small: i = max(range(len(p[k])), key=lambda i: f(p[k][i])); w = list(p[k]); w[i] = dec(-f(w[i])); ch(k, w, 'one negative value of ' + k)
    for k in ('lat', 'zl', 'tr', 'pb', 'wu', 'cap'):
        i = max(range(len(c.get(k, []))), key=lambda i: f(c[k][i][-1]), default=None)
        if i is not None and f(c[k][i][-1]) > small: m = copy.deepcopy(c); m[k][i][-1] = dec(-f(m[k][i][-1])); must('negative weight ' + k, m)
    m = copy.deepcopy(c); m['kn'] = m['kn'][:-1]; must('last knot removed', m); m = copy.deepcopy(c); m['q'] = dec(f(c['q']) * 2 + 10 ** 9); must('q too large', m); m = copy.deepcopy(c); m['a'] = '1' + '0' * 15; must('a too large (10^15)', m)
    if 'V1' in c: m = copy.deepcopy(c); m['V1'] = '0.000000001'; must('V1 too small', m)
    for k, v in p.items():
        if isinstance(v, str) and abs(f(v)) > small:
            for name, w in (('reversed', -f(v)), ('* 1.5', 1.5 * f(v))): m = copy.deepcopy(c); m['p'][k] = dec(w); tab[name + ': ' + ('accepted' if run(m) == 'ok' else 'refused')] += 1
    print('   single multipliers reversed / multiplied by 1.5 (either outcome possible):', dict(tab))
# ------------------------------------------------------------------------------------------------ (B)
T = [c for c in S if W.fl(W.dq(c['a'])) > 1e-3 and not any(c.get(k) for k in ('xf', 'phi', 'vm'))]
for c in random.sample(T, min(K, len(T))):
    G = geo(c); kn = c['kn']; N = len(kn) - 1; j = max(i for i in range(1, N) if W.fl(W.dq(kn[i])) < .97); print('(B) record', c['box'], c.get('iota'), 'a', c['a'], run(c))
    for k_ in (8, 11, 14, 17, 20):                                                        # size of the artificial multipliers: small compared with the margin of the record (rho^(2(n+6)) is large at the long rays)
        e = fmpq(1, 10 ** k_)
        m = copy.deepcopy(c); Dc = (G['Dlo'] + G['Dhi']) / 2; I5 = lambda z: [dec(z if a == b else z / 10) for b in range(5) for a in range(b + 1)]
        m['ext'] = [['step', kn[j - 1], kn[j + 1]], ['D', 3]]; m['phi0'] = dec(Dc, 8); m['Be'] = {'2': I5(e / 10), '3': I5(e / 10), '5': I5(e / 10)}; m['Bphi'] = I5(e / 100); m['ph'] = {k: [dec(e / 10)] * (2 * N) for k in ('mu', 'nu', 'om')}
        m['eid'] = [['E0', 'E0', dec(e)], ['E1', 'E1', dec(e)], ['E0', 'E1', dec(e / 5)], ['E0', 'X', dec(e / 1000)], ['E1', 'D', dec(-e / 1000)], ['E0', 'g', dec(e / 1000)], ['E0', 'd', dec(e / 1000)], ['E0', 't', dec(e / 10 ** 4)], ['E1', 'Y', dec(-e / 1000)], ['E0', 'phi', dec(e / 1000)], ['E0', 'kappa', dec(e / 1000)],
                    ['E1', '1', dec(-e / 1000)], ['phi', 'phi', dec(-e / 100)], ['phi', 'd', dec(e / 1000)], ['phi', 't', dec(e / 10 ** 4)], ['phi', 'kappa', dec(e / 1000)], ['kappa', 'kappa', dec(-e)], ['kappa', 'X', dec(2 * e)]]
        m['lat'] = m['lat'] + [['E0', 'f-E0', '0.3', dec(e / 1000)], ['E1', 'E1', '0.4', dec(e / 1000)]]; m['wu'] = m['wu'] + [['f-E0', dec(e / 100)], ['E1', dec(e / 100)]]; m['zl'] = [['E0', '0.3', dec(e / 1000)]]
        m['sg'] = m['sg'] + [['D-', 'D+', dec(e)], ['g-', 'g+', dec(e)], ['E0-', 'E0+', dec(e / 10)], ['E1-', 'E1+', dec(e / 10)], ['k-', 'k+', dec(e / 10)]]; hi = W.linear_forms(W.Cert(m), G)['E1+'][0]; m['a'] = dec(W.dq(c['a']) - 100 * e * (1 + (G['Dhi'] - G['Dlo']) ** 2 + (G['hg'] - G['lg']) ** 2 + hi ** 2), 12)
        if run(m) == 'ok': break
    print('   size of the artificial multipliers: 1e-%d' % k_)
    must('small multipliers of every new kind', m, True)
    def bad(name, f): t = copy.deepcopy(m); f(t); must(name, t)
    bad('E0*E0 negative', lambda t: t['eid'].__setitem__(0, ['E0', 'E0', dec(-e)])); bad('E0*E1 too large', lambda t: t['eid'].__setitem__(2, ['E0', 'E1', dec(5 * e)])); bad('phi*phi large', lambda t: t['eid'].append(['phi', 'phi', '1000'])); bad('Be not >= 0', lambda t: t['Be'].__setitem__('3', I5(-e)))
    bad('Bphi not >= 0', lambda t: t.__setitem__('Bphi', I5(-e))); bad('step not at knots', lambda t: t['ext'].__setitem__(0, ['step', dec(W.dq(kn[j]) + fmpq(1, 10 ** 5)), kn[j + 1]])); bad('f-E for D_3', lambda t: t['wu'].append(['f-E1', '0.1'])); bad('mu negative', lambda t: t['ph']['mu'].__setitem__(3, '-0.0001'))
    bad('unknown linear form', lambda t: t['sg'].append(['E2-', '1', '0.1'])); bad('unknown field', lambda t: t['eid'].append(['E3', 'X', '0.1'])); bad('five extra functions', lambda t: t['ext'].extend([['D', 4], ['D', 5], ['D', 6]])); bad('zl negative', lambda t: t['zl'].append(['E0', '0.3', '-0.001']))
# ------------------------------------------------------------------------------------------------ (C)
T = [c for c in S if not c.get('ce') and abs(W.fl(W.dq(c['p']['p12']))) > 1e-6]; need = W.need
for c in random.sample(T, min(K, len(T))):
    p11 = W.dq(c['p']['p11']); print('(C) record', c['box'], c.get('iota'), 'p11', W.fl(p11), run(c))
    def block(t): d = copy.deepcopy(c); d['ce'] = '5.568'; d['p']['p11'] = dec(t * p11, 12); return d
    def moved(t): d = copy.deepcopy(c); d['ce'] = '5.568'; d['p']['p11'] = '0'; d['pe'] = dec(t * p11, 12); return d
    good, bad_ = fmpq(1), None
    while bad_ is None and good < 10 ** 6: good, bad_ = (good * 4, None) if run(block(good * 4)) == 'ok' else (good, good * 4)
    if bad_ is None: print('   no limit found for p11: record not suitable'); continue
    for _ in range(14): t = (good + bad_) / 2; good, bad_ = (t, bad_) if run(block(t)) == 'ok' else (good, t)
    for q in (fmpq(1001, 1000), fmpq(102, 100), fmpq(110, 100)):
        t = bad_ * q; W.need = lambda q_, msg: None if msg == 'Letwin block' else need(q_, msg); wv = run(moved(t)); W.need = need
        if wv == 'ok': must('p11 * %.4f (correct only with n+5.568)' % W.fl(t), block(t)); must('   the same, p11 moved to pe', moved(t))
    for k, v in (('ce', '5.5'), ('ce', '5.5680001'), ('pe', '-0.001')): m = copy.deepcopy(c); m['ce'] = '5.568'; m[k] = v; must('%s = %s' % (k, v), m)
print('NEGATIVE TESTS ' + ('OK' if not wrong else 'NOT OK: %s' % wrong)); sys.exit(1 if wrong else 0)
