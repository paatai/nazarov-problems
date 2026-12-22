# Curated by Paata Ivanisvili
# For which powers F(t) = c t^q does the deduction of sheet N112, item (xi) (Minkowski's first inequality, then Hoelder) work near the ball?
# It needs (E A^(q-1))^n E A^n <= (E A^q)^n for A close to 1; second order in the variance V of A.
import sympy as sp, numpy as np
n, q, V = sp.symbols('n q V'); m = lambda p: p*(p - 1)/2*V                                  # E A^p = 1 + p(p-1)V/2 + ... if E A = 1
d = sp.factor(sp.expand(n*m(q - 1) + m(n) - n*m(q))); print('log(left/right) to second order =', d)
assert sp.simplify(d - n*V/2*(n + 1 - 2*q)) == 0
rng = np.random.default_rng(0)
for N in (3, 5, 8):
    for Q in (0, (N + 1)/2 - .5, (N + 1)/2 + .5, N + 1):
        r = [];
        for _ in range(2000):
            A = 1 + .02*rng.normal(size=6)*rng.uniform(.2, 1); p = rng.dirichlet(np.ones(6)); E = lambda e: np.sum(p*A**e); v = E(2) - E(1)**2; r.append((N*np.log(E(Q - 1)) + np.log(E(N)) - N*np.log(E(Q)))/v)
        print('n = %d, q = %.1f: log(left/right)/Var A in [%.2f, %.2f], predicted %.2f' % (N, Q, min(r), max(r), N*(N + 1 - 2*Q)/2))
