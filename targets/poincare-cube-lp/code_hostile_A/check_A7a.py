"""Check of Lemma A7a: for affine f = a + sum b_i x_i, d/dp Psi_p(f) at p = 2 equals -(|b|^2/2)(E u(F^2) - u(alpha^2)),
u(t) = t log t, F = f/|b|, alpha = a/|b|; it is < 0 unless f = +-|b| x_j.  Also checks the Case 2 constant log 2 - 3/2."""
import itertools
import mpmath as mp
mp.mp.dps = 30

def Psi(p, vals, grads, mean):
    E = lambda xs: sum(xs) / len(xs)
    return E([g**p for g in grads]) - E([abs(v)**p for v in vals]) + abs(mean)**p

rng = mp.rand
import random
R = random.Random(3)
worst_err = 0; max_deriv = -mp.inf
for trial in range(200):
    n = R.choice([1, 2, 3, 4, 5])
    b = [mp.mpf(R.uniform(-2, 2)) for _ in range(n)]
    if trial % 5 == 0:
        b = [mp.mpf(0)] * n; b[R.randrange(n)] = mp.mpf(R.uniform(0.5, 2))
    a = mp.mpf(R.uniform(-2, 2)) if trial % 3 else mp.mpf(0)
    pts = list(itertools.product([1, -1], repeat=n))
    vals = [a + sum(bi * xi for bi, xi in zip(b, x)) for x in pts]
    nb = mp.sqrt(sum(bi**2 for bi in b))
    grads = [nb] * len(pts)
    num = mp.diff(lambda p: Psi(p, vals, grads, a), 2)
    u = lambda t: t * mp.log(t) if t > 0 else mp.mpf(0)
    F2 = [(v / nb)**2 for v in vals]; al2 = (a / nb)**2
    formula = -(nb**2 / 2) * (sum(u(t) for t in F2) / len(F2) - u(al2))
    worst_err = max(worst_err, abs(num - formula))
    dictator = (a == 0 and sum(1 for bi in b if bi != 0) == 1)
    if not dictator:
        max_deriv = max(max_deriv, formula / nb**2)
print('max |numerical d/dp Psi - formula| over 200 affine f:', mp.nstr(worst_err, 5))
print('max of (d/dp Psi)/|b|^2 over non-dictator affine f (must be < 0):', mp.nstr(max_deriv, 8))
print('Case 2 constant log 2 - 3/2 =', mp.nstr(mp.log(2) - mp.mpf(3)/2, 10))
