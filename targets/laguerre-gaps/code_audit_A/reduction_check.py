# Curated by Paata Ivanisvili
"""Exact checks of Section 3 of constructor_A.md: (3.1) for random (J,k,a), a rational; (3.2) as an identity between rational functions of a (m,n<=9);
and the consequence of Theorem 1 that is proposed in the audit: the norm of f -> f(a) on span{L_j : j in S}, S any set with n elements, is at most n^{1/2} (exact)."""
import random
from flint import fmpq, fmpq_mat, fmpq_poly
from exact_theorem1 import coef, gram, resid, Q
random.seed(23)
for _ in range(300):
    k = random.randint(1, 22); J = sorted(random.sample(range(k), random.randint(0, k-1))); a = Q(random.randint(1, 200), random.choice([3, 10, 25]))
    d2 = resid(coef(a, k, -1), J, k)[0]; E = coef(a, k, 1); I = sorted(k-i for i in range(k) if i not in J)          # X_j = sum_{i<=j} E_{j-i} z^i; distance of 1 to their span
    A = gram(E, I); b = fmpq_mat([[E[j]] for j in I]); c = A.solve(b); dist2 = 1-sum((c[i, 0]*b[i, 0] for i in range(len(I))), Q(0)); assert d2*dist2 == 1
print("(3.1): exact for 300 random (J,k,a)")
x = fmpq_poly([0, 1]); e = [fmpq_poly([1])]
for j in range(1, 11):                                 # E_j(a) as polynomials: sum_{i>=1} C(j-1,i-1) a^i/i!
    s = fmpq_poly([0]); t = fmpq_poly([1]); b = Q(1)
    for i in range(1, j+1): t = t*x*Q(1, i); s += b*t; b = b*(j-i)/i
    e.append(s)
l = [e[0]]
for j in range(1, 11): l.append(l[-1]+e[j])
M = lambda m, n: sum((e[m-q]*e[n-q] for q in range(min(m, n)+1)), fmpq_poly([0]))
for m in range(1, 10):
    for n in range(1, m+1):
        lhs = -(M(m, n).derivative()*e[m]*e[n]-M(m, n)*(e[m]*e[n]).derivative()); rhs = l[m]*l[n]*M(m-1, n-1)-l[m-1]*l[n-1]*M(m, n); assert lhs == rhs and e[m].derivative() == l[m-1]
print("(3.2): exact as an identity of polynomials for 1<=n<=m<=9")
big = Q(0); full = 0
for _ in range(400):
    n = random.randint(1, 9); S = sorted(random.sample(range(random.choice([9, 15, 30])), n)) if random.random() < .9 else list(range(n)); a = Q(random.randint(1, 200), random.choice([3, 10, 25])); d = coef(a, S[-1], -1); v = fmpq_mat([[sum(d[:j+1], Q(0))] for j in S])
    y = gram(d, S).solve(v); K = sum((y[i, 0]*v[i, 0] for i in range(n)), Q(0)); assert K <= n
    if S == list(range(n)): assert K == n; full += 1
    else: assert K < n; big = max(big, K/n)
print("norm of f -> f(a) on span{L_j : j in S}: norm^2 <= |S| for 400 random (S,a), equality exactly for S={0..n-1} (%d cases); largest norm^2/|S| otherwise %.4f" % (full, float(int(big.p))/float(int(big.q)) if big.q < 10**300 else float(int(big.p*10**20//big.q))/1e20))
