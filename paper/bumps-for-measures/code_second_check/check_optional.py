# Curated by Paata Ivanisvili
# Second check of Proposition 7.2 for all 1 < p < oo and of Remark 7.4: numerical sanity checks (evidence only).
import math, random
random.seed(11)
thetas = {"(1+log+)^1.3": lambda t: (1 + max(0.0, math.log(t))) ** 1.3, "exp(sqrt(log+))": lambda t: math.exp(math.sqrt(max(0.0, math.log(t)))),
          "t^0.2 v 1": lambda t: max(1.0, t) ** 0.2, "steps": lambda t: 1.0 + 3 * sum(t > 10.0 ** k for k in range(1, 40))}
# (1) reduction to p <= 2: the power 1/(p-1) of the condition for p is the condition for p' with mu, nu exchanged
w = 0
for _ in range(100000):
    p = random.uniform(2, 9); q = p / (p - 1); a, b = (10 ** random.uniform(-12, 12) for _ in "ab"); th = random.choice(list(thetas.values()))
    l = (a ** (p - 1) * b * th(max(a, b))) ** (1 / (p - 1)); r = b ** (q - 1) * a * th(max(a, b)) ** (1 / (p - 1)); w = max(w, abs(l / r - 1))
print("(1) largest relative error of the identity:", "%.1e" % w)
# (2) sufficiency: a^(p-1) b psi(a) <= max{M, 1} with M = a^(p-1) b theta(max{a,b}), and psi is monotone on both sides of 1
w = 0; bad = 0
for _ in range(300000):
    p = random.uniform(1.02, 2); s = (p - 1) / 2; th = random.choice(list(thetas.values()))
    psi = lambda t: th(t) if t > 1 else min(th(t ** -s), t ** -s)
    a = 10 ** random.uniform(-30, 30); b = 10 ** random.uniform(-30, 30) if random.random() < .5 else a ** -s * 10 ** random.uniform(-1, 1)
    M = a ** (p - 1) * b * th(max(a, b)); w = max(w, a ** (p - 1) * b * psi(a) / max(M, 1.0))
    u, v = sorted(10 ** random.uniform(-20, 0) for _ in "uv"); bad += psi(u) < psi(v) * (1 - 1e-12) or psi(u) < 1
print("(2) largest quotient (must be <= 1): %.6f; monotonicity violations: %d" % (w, bad))
# (3) necessity: the supremum in the condition for mu = delta_0, nu = sum 2^(-knp) eta_k delta, eta_k = 1/theta(2^(kn))
def sup(p, n, th, eta, rem=None, K=60):
    m = 0.0
    for k in range(1, K):
        nu = sum(2.0 ** (-(j - k) * n * p) * eta(j) for j in range(k, k + 80))       # nu(Q) * 2^(knp)
        for u in [1 + 1e-9, 1.1, 1.5, 2, 3, 10, 1e3, 1e6]:
            a = 2.0 ** (k * n) * u ** -n; b = nu * 2.0 ** (-k * n * (p - 1)) * u ** -n
            m = max(m, a ** (p - 1) * b * th(max(a, b)) if rem is None else b ** (p / (p - 1) - 1) * a * rem(b))
    return m
one = lambda t: 1 + max(0.0, math.log(t))                                             # the integral diverges
print("(3) theta = 1 + log+: sup in the condition (proof: <= 2):", " ".join("p=%.1f,n=%d: %.3f" % (p, n, sup(p, n, one, lambda j: 1 / one(2.0 ** (j * n)))) for p in (1.1, 1.5, 2.0) for n in (1, 2)))
# (4) Remark 7.4: M_2 for nu = sum 2^(-knp) k^(-1) delta, psi = (1+|log|)^(1+eps), eps = min(r-1, 1): bounded in the depth
for p in (1.2, 1.5, 1.8):
    r = 1 / (p - 1); e = min(r - 1, 1.0); f = lambda b: (1 + abs(math.log(b))) ** (1 + e)
    print("(4) p=%.1f: sup up to depth 20, 60, 150:" % p, " ".join("%.3f" % sup(p, 1, None, lambda j: 1 / j, f, K) for K in (20, 60, 150)))
