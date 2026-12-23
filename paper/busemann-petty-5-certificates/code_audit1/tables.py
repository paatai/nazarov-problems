# Curated by Paata Ivanisvili
# Paper audit 1: numbers of Tables 1 and 2 and the statements about the lists C_n, from the certificate files and the outputs (own parser).
import re, math, collections, sys
D = sys.argv[1]
def certs(fn):
    t = [w for l in open(fn) if not l.startswith('#') for w in l.split()]; p = 0; out = []
    while p < len(t):
        n, k, e, I, J, M = map(int, t[p:p+6]); p += 6; f = lambda m: [float(x) for x in t[p:p+m]]
        c1, c2, r, R = f(4); p += 4; a = list(map(int, t[p:p+k])); p += k; T0 = f(16); p += 16; T1 = f(16); p += 16; s = f(4); p += 4; tau = f(4); p += 4; eta, Z, m1, m2, m1b, m2b = f(6); p += 6
        om = [f(3) if False else [float(x) for x in t[p+3*j:p+3*j+3]] for j in range(I)]; p += 3*I; h = [[float(x) for x in t[p+2*j:p+2*j+2]] for j in range(J)]; p += 2*J; F = [(int(t[p+3*j]), int(t[p+3*j+1]), float(t[p+3*j+2])) for j in range(M)]; p += 3*M
        out.append(dict(n=n, near=e, c1=c1, c2=c2, r=r, R=R, a=a, T0=T0, T1=T1, om=om, h=h, F=F, Z=Z, eta=eta, m=(m1, m2, m1b, m2b)))
    return out
for n in range(5, 13):
    C = certs('%s/certs_n%d.txt' % (D, n)); V = [re.search(r'near=(\d) c=\[(\S+),(\S+)\].*: (\w+) boxes=(\d+) largest=(\S+)', l) for l in open('%s/verify_n%d.txt' % (D, n)) if 'boxes=' in l]
    assert len(V) == len(C) and all(m[4] == 'VERIFIED' for m in V) and all(c['n'] == n for c in C)
    near = [c for c in C if c['near']]; A = {tuple(c['a']) for c in C}; nz = sum(1 for c in C if not any(f[2] > 0 for f in c['F'])); n1 = all(any(f[1] == 1 and f[2] > 0 for f in c['F']) for c in near)
    S = [l for l in open('%s/second_verify_n%d.txt' % (D, n))]; sb = sum(int(re.search(r'P: (\d+) boxes', l)[1]) for l in S if 'P: ' in l); sh = [re.search(r'ball: d=\(([^)]*)\)', l) for l in S]; sh = [tuple(map(float, m[1].split(','))) for m in sh if m]
    print('n=%d a=%s elements %d near %d c2 %s boxes %d largest %.1e | no zeta %d of %d (%s) near have m=1: %s | second: verified %d boxes %d shapes of N %s' % (n, sorted(A), len(C), len(near), sorted({c['c2'] for c in near}), sum(int(m[5]) for m in V), max(float(m[6]) for m in V), nz, len(C), nz > len(C)/2, n1, sum(': VERIFIED' in l for l in S), sb, sh))
    print('     cover:', [l.strip() for l in open('%s/cover_n%d.txt' % (D, n)) if 'n=' in l], '\n     second:', [l.strip()[:230] for l in open('%s/second_cover_n%d.txt' % (D, n)) if 'n=' in l])
    assert all(c['T0'][4*i+j] == c['T0'][4*j+i] and c['T1'][4*i+j] == c['T1'][4*j+i] for c in C for i in range(4) for j in range(4)); assert all(o[2] >= 0 for c in C for o in c['om']) and all(q[0] > 0 and q[1] >= 0 for c in C for q in c['h']) and all(f[1] >= 1 and f[2] >= 0 for c in C for f in c['F']) and all(1 <= c['c1'] <= c['c2'] and 0 < c['r'] < c['R'] and c['Z'] > 0 for c in C)
    assert all(c['c1'] == 1 and c['m'][0] == c['m'][1] == 0 and all(o[1] == 0 for o in c['om']) for c in near)
dig = max(len(re.sub(r'e.*|[-.]', '', w).lstrip('0')) for n in range(5, 13) for l in open('%s/certs_n%d.txt' % (D, n)) if l[0] != '#' for w in l.split()); print('largest number of digits in the files:', dig)
