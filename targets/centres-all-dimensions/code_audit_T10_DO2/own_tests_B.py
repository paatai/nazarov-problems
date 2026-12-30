# Curated by Paata Ivanisvili
# N121 audit DO2: tests of the own verifier (does it reject wrong certificates?), of the moment formula in Lemma 9, of the hand part d >= 49, and the table
import json, random, math
from fractions import Fraction as Fr
import numpy as np
import own_verifier as V
# 1. positive definiteness test against numpy
rng = np.random.default_rng(1); bad = 0
for k in range(300):
    n = rng.integers(1, 9); A = rng.integers(-9, 10, (n, n)); B = A @ A.T + int(rng.integers(-40, 5))*np.eye(n, dtype=int)
    e = np.linalg.eigvalsh(B.astype(float))[0]
    if abs(e) > 1e-6 and V.is_pd_int([[int(x) for x in r] for r in B]) != (e > 0): bad += 1
print('pd test, disagreements:', bad)
# 2. perturbed certificates must be rejected: change one entry / one sign / delta
line = open('cert_d4_small_diameter.jsonl').readline(); c = json.loads(line)
def rho(c):
    r = V.check((0, json.dumps(c), 1, 5)); return r[6], float(r[5]) if r[5] is not None else None
print('original', rho(c))
c1 = json.loads(line); c1['blocks'][16]['Q'][3][1] = (float.fromhex(c1['blocks'][16]['Q'][3][1])+1e-3).hex(); print('L entry +1e-3', rho(c1))
c1 = json.loads(line); c1['b'] = '24/80'; print('delta 23/80 -> 24/80', rho(c1))
c1 = json.loads(line); c1['d'] = 5; c1['a'] = '1/5'; print('d 4 -> 5', rho(c1))
c1 = json.loads(line); c1['blocks'][6]['Q'][0][0] = (-float.fromhex(c1['blocks'][6]['Q'][0][0])).hex(); print('negative diagonal entry in P', rho(c1))
# 3. moments: m=1: E X^k = B(k+1,k+1); m=2,3: direct sum over monomials of q_m^k
print('m=1:', all(V.moments(1, 6)[k] == Fr(math.factorial(k)**2, math.factorial(2*k+1)) for k in range(7)))
from itertools import combinations
def direct(m, k):
    P = {(0,)*(m+1): 1}
    for _ in range(k):
        Q = {}
        for e, v in P.items():
            for i, j in combinations(range(m+1), 2):
                f = list(e); f[i] += 1; f[j] += 1; f = tuple(f); Q[f] = Q.get(f, 0)+v
        P = Q
    return sum(Fr(v*math.factorial(m)*math.prod(math.factorial(a) for a in e), math.factorial(m+sum(e))) for e, v in P.items())
print('m=2..5:', all(V.moments(m, 4)[k] == direct(m, k) for m in range(2, 6) for k in range(5)))
# 4. hand part
F = lambda d: Fr(d*d*(d+3)**3, (d+1)**3*(d+2)*(d-1)); E = lambda d: Fr((d+2)*(d+4), d*(d+1)); q = Fr(105, 100)**2
print('F(51) =', F(51) == Fr(409563864, 372611200), float(F(51)), 'E(50) =', float(E(50)), 'all d in 50..5000 below 1.05^2:', all((E(d) if d % 2 == 0 else F(d)) < q for d in range(50, 5001)))
print('exact quotient check:', all((Fr(d*d, 2*(d+1)*(d+2))/(Fr(d//2, d//2+1)**2*Fr(d//2, 2*(d//2+2))) == E(d)) for d in range(50, 100, 2)), all((Fr(d*d, 2*(d+1)*(d+2))/(Fr((d+1)//2, (d+3)//2)**2*Fr((d-1)//2, 2*((d-1)//2+2))) == F(d)) for d in range(51, 101, 2)))
print('smallest d for which (4.1), Jung and Cor. 3(b) give 1.05:', [d for d in range(4, 60) if (E(d) if d % 2 == 0 else F(d)) < q][0], '; with L_d of Lemma 9:', [d for d in range(4, 60) if Fr(d, d+2) <= 2*(1+Fr(1, d))*(Fr(105, 100)*V.L_lower(d)[0])**2][0])
# 5. table of Section 5: bound = max(certificates, end range by (4.1))
R = [json.loads(l) for l in open('cert_105.jsonl')]
row = {}
for x in R: row.setdefault(x['d'], []).append((Fr(x['a']), Fr(x['b']), float.fromhex(x['M'])))
for d in (4, 6, 7, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48):
    L = V.L_lower(d)[0]; b = max(M/math.sqrt(2*(1+a)) for a, _, M in row[d]); e = max(y for _, y, _ in row[d]); t = math.sqrt(d/(d+2)/(2*(1+e))) if e < 1 else 0
    print(d, len(row[d]), 'cert %.5f end %.5f max %.5f ratio %.4f' % (b, t, max(b, t), max(b, t)/float(L)), end=' | ')
print()
