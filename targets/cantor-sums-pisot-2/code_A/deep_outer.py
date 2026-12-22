# Curated by Paata Ivanisvili
#
# Evidence only: outer approximation U(n,m,lam) of C_a + lam*C_b (C_a in union of 2^n
# intervals of length a^n, C_b in 2^m of length b^m) computed by the exact recursion
#   U(0,0,mu) = [0, 1+mu];
#   U(n,m,lam) = aV u (aV + 1 - a),        V = U(n-1, m, lam/a)        (split C_a)
#              = W u (W + lam(1-b)),       W = U(n, m-1, lam*b)        (split C_b)
# with merging of overlapping intervals after every step (floating point).
# Run: nice -n 10 python3 deep_outer.py a b lam N M
import sys
import numpy as np

a = float(eval(sys.argv[1])); b = float(eval(sys.argv[2])); lam0 = float(eval(sys.argv[3]))
N = int(sys.argv[4]); M = int(sys.argv[5])

def merge(st, en):
    o = np.argsort(st, kind='mergesort'); st = st[o]; en = en[o]
    Rm = np.maximum.accumulate(en)
    br = np.where(st[1:] > Rm[:-1])[0]
    return np.concatenate([[st[0]], st[br + 1]]), np.concatenate([Rm[br], [Rm[-1]]])

# order of splits from the top: split the factor whose current piece is larger
ops = []
pa, pb, lam = 1.0, 1.0, lam0
n, m = 0, 0
while n < N or m < M:
    if (n < N) and (m >= M or pa >= lam0 * pb):
        ops.append('a'); n += 1; pa *= a
    else:
        ops.append('b'); m += 1; pb *= b
# lambdas along the recursion
lams = [lam0]
for op in ops:
    lams.append(lams[-1] / a if op == 'a' else lams[-1] * b)
mu = lams[-1]
st = np.array([0.0]); en = np.array([1.0 + mu])
for k in range(len(ops) - 1, -1, -1):
    op = ops[k]; lam = lams[k]
    if op == 'a':
        st, en = merge(np.concatenate([a * st, a * st + 1 - a]), np.concatenate([a * en, a * en + 1 - a]))
    else:
        sh = lam * (1 - b)
        st, en = merge(np.concatenate([st, st + sh]), np.concatenate([en, en + sh]))
ln = en - st
k = ln.argmax()
print("lam=%.6f N=%d M=%d: components=%d measure=%.6f longest=%.5f at [%.5f,%.5f]" % (lam0, N, M, len(ln), ln.sum(), ln[k], st[k], en[k]))
