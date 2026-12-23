import functools
# Curated by Paata Ivanisvili
# Paper audit 1: negative controls.  Wrong data must be rejected by the programs of the paper.   Usage: python3 negative_controls.py DIRECTORY_WITH_THE_CODE_AND_THE_COMPILED_verify
import sys, subprocess, re, functools
print = functools.partial(print, flush=True)
D = sys.argv[1]
def blocks(fn):
    t = [w for l in open(fn) if not l.startswith('#') for w in l.split()]; p = 0; out = []
    while p < len(t): n, k, e, I, J, M = map(int, t[p:p+6]); q = p + 6 + 4 + 4 + 32 + 8 + 6 + 3*I + 2*J + 3*M; out.append(t[p:q]); p = q
    return out
def run(b):
    s = ' '.join(b) + '\n'; open('/tmp/neg.txt', 'w').write(s); ans = []
    for cmd in ([D + '/verify'], ['python3', D + '/second_verify.py', '/tmp/neg.txt']):
        try: o = subprocess.run(cmd, input=s, capture_output=True, text=True, timeout=15).stdout; ans.append('accepted' if re.search(r': VERIFIED', o) else 'rejected')
        except subprocess.TimeoutExpired: ans.append('not accepted within 15 s')
    return tuple(ans)
B = {n: blocks('%s/certs_n%d.txt' % (D, n)) for n in (6, 9)}; f = lambda x: repr(float(x))
def ch(b, d): b = list(b); [b.__setitem__(i, f(g(float(b[i])))) for i, g in d.items()]; return b
T0, T1, SI, TA, ET = 14, 30, 46, 50, 54            # positions in a block: c1 c2 r R = 6..9, a = 10..13
for n, j in ((6, 0), (6, 60), (9, 1), (9, 120)):
    b = B[n][j]; near = b[2]; print('n = %d, element %d (%s), unchanged: %s' % (n, j, "(P')" if near == '1' else '(P)', run(b)))
    print('   R replaced by 1.06 R, r by r/1.06: %s' % (run(ch(b, {8: lambda x: x/1.06, 9: lambda x: x*1.06})),)); print('   c_2 replaced by c_2 + 0.1: %s' % (run(ch(b, {7: lambda x: x + .1})),))
    print('   Z replaced by 2 Z: %s' % (run(ch(b, {ET + 1: lambda x: 2*x})),)); print('   T^0 replaced by 1.1 T^0: %s' % (run(ch(b, {i: lambda x: 1.1*x for i in range(T0, T0 + 16)})),)); print('   sigma replaced by 0.9 sigma: %s' % (run(ch(b, {i: lambda x: .9*x for i in range(SI, SI + 4)})),))
    print('   marked as (P\') instead of (P) or conversely: %s' % (run(b[:2] + ['0' if near == '1' else '1'] + b[3:]),))
# covering: remove one certificate
L = [l for l in open(D + '/second_verify_n6.txt')]; V = [i for i, l in enumerate(L) if ': VERIFIED' in l]; ans = []
for k in (0, 1, 20, 45, 70, 95, 115):
    open('/tmp/neg2.txt', 'w').write(''.join(l for i, l in enumerate(L) if i != V[k])); o = subprocess.run(['python3', D + '/second_cover.py', '/tmp/neg2.txt'], capture_output=True, text=True).stdout; ans.append((k, 'complete' if 'ALL COVERED' in o else 'not covered'))
print('n = 6, one element removed, second_cover.py:', ans)
open('/tmp/neg2.txt', 'w').write(''.join(l for i, l in enumerate(L) if i not in V[:2])); o = subprocess.run(['python3', D + '/second_cover.py', '/tmp/neg2.txt'], capture_output=True, text=True).stdout; print('n = 6, both elements near the ball removed:', 'complete' if 'ALL COVERED' in o else 'not covered')
