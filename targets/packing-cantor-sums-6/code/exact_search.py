# Curated by Paata Ivanisvili
# Exact search for exact coincidences (1-a) sum_{i in {0}uS} d_i a^{J+i} = (1-b) sum_{i in {0}uS'} d'_i b^{K+i}  (lambda = 1)
# for units a, b of the cubic field Q(e), e^3 + e^2 - 2e - 1 = 0 (e = 2cos(2pi/7)); exact arithmetic in Z[e] (integer triples).
# Usage: python3 exact_search.py MODE Jmax La ta Kmax Lb tb [i j k l]   MODE = test (resonant pair, must find all-ones overlaps), main,
#        or pair (a = w^i v^j, b = w^k v^l with w = 2 - e^2 = 0.445, v = e^2 - 1 = 0.555; 1 - w = v)
import sys, itertools, math
def mul(u, v):
    c = [0]*5
    for i in range(3):
        for j in range(3): c[i+j] += u[i]*v[j]
    for k in (4, 3):                      # e^k = e^{k-3}(-e^2 + 2e + 1)
        t = c[k]; c[k] = 0; c[k-1] -= t; c[k-2] += 2*t; c[k-3] += t
    return tuple(c[:3])
def sub(u, v): return tuple(x-y for x, y in zip(u, v))
E = 2*math.cos(2*math.pi/7)
def val(u): return u[0] + u[1]*E + u[2]*E*E
ONE = (1, 0, 0); v = (-1, 0, 1)            # v = e^2 - 1 = 0.555 (unit), w = 2 - e^2 = -eta_2 = 0.445 (unit)
w = (2, 0, -1)
def pw(u, n):
    r = ONE
    for _ in range(n): r = mul(r, u)
    return r
mode = sys.argv[1]; Jmax, La, ta, Kmax, Lb, tb = map(int, sys.argv[2:8])
if mode == 'test': a, b = pw(v, 2), pw(v, 3)       # a^3 = b^2: resonant
elif mode == 'main': a, b = w, pw(v, 9)
else:
    i_, j_, k_, l_ = map(int, sys.argv[8:12]); a, b = mul(pw(w, i_), pw(v, j_)), mul(pw(w, k_), pw(v, l_))
fa, fb = val(a), val(b); s = math.log(2)/math.log(1/fa) + math.log(2)/math.log(1/fb)
print('a = %.6f  b = %.6f  s = %.4f' % (fa, fb, s), flush=True)
A = [mul(sub(ONE, a), pw(a, n)) for n in range(Jmax+La+1)]
B = [mul(sub(ONE, b), pw(b, n)) for n in range(Kmax+Lb+1)]
def sides(P, nmax, L, tmax):
    out = {}
    for J in range(nmax+1):
        for t in range(tmax+1):
            for S in itertools.combinations(range(1, L+1), t):
                for sg in itertools.product((1, -1), repeat=t):
                    x = P[J]
                    for i, d in zip(S, sg):
                        x = tuple(p + d*q for p, q in zip(x, P[J+i]))
                    out.setdefault(x, []).append((J, S, sg))
    return out
DA = sides(A, Jmax, La, ta); DB = sides(B, Kmax, Lb, tb)
print('a-side values %d, b-side values %d' % (len(DA), len(DB)), flush=True)
hits = [(DA[k], DB[k]) for k in DB if k in DA]
for ha, hb in hits: print('EXACT', ha, hb)
print('number of exact coincidences found:', sum(len(x)*len(y) for x, y in hits))
