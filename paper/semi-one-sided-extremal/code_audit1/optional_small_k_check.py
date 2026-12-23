# Curated by Paata Ivanisvili
# Paper audit 1, optional addition 1 (Conjecture 1 for K = {k}, k <= 7): exact checks of the identity and of the vector y; random test of the inequalities.
from fractions import Fraction as F
import random, cmath, math
def Q(k): return [[F(m*(2*k-m)) if i == m else -F(min(i, m)*(k-max(i, m))**2, max(i, m)) for m in range(1, k)] for i in range(1, k)]
y = [42, 33, 20, 10, 4, 1]
for k in range(2, 8):
    q = Q(k); v = [sum(a*c for a, c in zip(r, y)) for r in q]; assert min(v) > 0
    for i in range(k):                                                    # the identity, coefficient by coefficient (i = m: coefficient of |u_i|^2; i < m: coefficient of 2 Re<u_i,u_m>)
        assert k*k-(k-i)**2 == (q[i-1][i-1] if i else 0)
        for m in range(i+1, k): assert -(k-i)*(k-m) == -F(k*(k-m)*(m-i), m)+(q[i-1][m-1] if i else 0)
    print('k = %d: Qy = %s' % (k, ', '.join(map(str, v))))
random.seed(3); w1 = w2 = 0.0; err = 0.0
for _ in range(4000):
    k = random.randint(2, 7); J = random.randint(1, 5); w = [random.expovariate(1)*10**random.uniform(-1, 1) for _ in range(J)]; x = [random.random() for _ in range(J)]; M = sum(w); z = [cmath.exp(2j*math.pi*t) for t in x]
    c = [sum(a*b.conjugate()**n for a, b in zip(w, z)) for n in range(k+1)]; d = [1]
    for n in range(1, k+1): d.append(-2/n*sum(n1*c[n1]*d[n-n1] for n1 in range(1, n+1)))
    G = sum(abs(t)**2 for t in d[:k]); W = lambda m, b: sum((m-i)*d[i]*b**i for i in range(m)); I = sum(a*abs(W(k, b))**2 for a, b in zip(w, z)); w1 = max(w1, I/(k*k*M*G)); w2 = max(w2, abs(d[k])**2/(4*M*M*G))
    for m in range(1, k): err = max(err, abs(sum(a*W(m, b)*(d[m]*b**m).conjugate() for a, b in zip(w, z))+m/2*abs(d[m])**2)/(1+abs(d[m])**2*M))
print('4000 random measures: largest int|W_k|^2 dmu/(k^2 M G) = %.5f, largest |d_k|^2/(4 M^2 G) = %.5f (both must be <= 1); error of <W_m,u_m> = -m|d_m|^2/2: %.1e' % (w1, w2, err))
