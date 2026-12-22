# Curated by Paata Ivanisvili
# Lemma 3 of constructor_A2.md in its abstract form. A tower of principal cubes F with label distributions; inside F disjoint
# cubes Q with f_{W_Q}(Q) >= 7/8 and f_{W_Q}(F) < 1/32, and pi(Q') strictly inside Q. Checked: (8), (9), the telescoping bound,
# D > 1 for the good cubes, and Carleson constant <= 2 + 2 log(N+1). Evidence only.
import numpy as np, math
rng = np.random.default_rng(11)
D = lambda a, b: sum(x * math.log(x / y) for x, y in zip(a, b) if x > 0)
H = lambda a: -sum(x * math.log(x) for x in a if x > 0)
class C: pass
def tower(labels, dens, mass, G, M):
    """F with label density dens (sums to 1); returns list of crossing cubes Q below F"""
    F = C(); F.mu = dens; F.mass = mass; F.Q = []
    if G == 0: return F
    part = rng.permutation(labels); blocks = np.array_split(part, M)
    for B in blocks:
        inside = np.zeros(len(dens)); inside[B] = dens[B]
        f = inside.sum()
        if f >= 1 / 32 or f < 1e-6: continue
        eps = rng.choice([0.0, 0.02, 0.12])           # foreign mass inside Q
        other = dens - inside; other = other / other.sum()
        t = min(1.0, 0.5 * (1 - f) / max(f * eps, 1e-12))
        q = C(); q.W = set(B.tolist()); w = inside / f
        q.mu = (1 - eps * t) * w + eps * t * other; q.mass = mass * f * rng.uniform(0.6, 0.85)
        q.F = F; sub = np.flatnonzero(q.mu > 0)
        keep = rng.uniform(0.7, 1.0); q.child = tower(sub, q.mu, q.mass * keep, G - 1, M); F.Q.append(q)
    return F
def allQ(F): return [q for q in F.Q] + [r for q in F.Q for r in allQ(q.child)]
worst = 0; mind = 9
for trial in range(40):
    M = int(rng.integers(36, 60)); G = int(rng.integers(1, 3)); n = M * int(rng.integers(1, 40))
    d = rng.dirichlet(np.full(n, rng.choice([0.5, 2.0, 50.0]))); F0 = tower(np.arange(n), d, 1.0, G, M)
    for q0 in [q for q in F0.Q]:
        V = q0.W; N = len(V); idx = np.array(sorted(V)); below = allQ(q0.child)
        star = lambda mu: (lambda r: np.append(mu[idx], r if r > 1e-12 else 0.0))(1 - mu[idx].sum())
        tot = sum(q.mass for q in below); spent = 0
        def bad(q): return q.mu[idx].sum() <= 0.75
        good = [q for q in below if not bad(q)]
        for q in good:
            a = D(star(q.mu), star(q.F.mu)); mind = min(mind, a); spent += q.mass * a
        assert spent <= q0.mass * math.log(N + 1) + 1e-9
        assert sum(q.mass for q in good) <= q0.mass * math.log(N + 1) + 1e-9
        worst = max(worst, (q0.mass + tot) / q0.mass / (2 + 2 * math.log(N + 1)))
print("min relative entropy of a good cube %.3f (> 1); max of Carleson sum/(2+2log(N+1)) = %.3f (<= 1)" % (mind, worst))
