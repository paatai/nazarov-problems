# Curated by Paata Ivanisvili
# Test 5: Theorem II.11 on explicit sequences whose status is known from other theorems.
# (a) A=x^4, q_n=(1/2)(-1)^n n^{-1/5}, p_n=1-(c/4)q_n^2: Lambda_A<infty iff c=1/2 (sheet, Theorem 8).
#     n*|y_n-Psi_A(s_n)|^2 must tend to 0 fast (summable) for c=1/2 and grow like n^{1/5} for c=0,1.
# (b) A=x^2, q_n=0.4(-1)^{[n/2]}.. : dj_j=a j^{-s} cos(pi j/2+pi/4): Lambda_A<infty iff s>1/4 (r=4), Psi_A by (11.1).
# (c) A=(x-1)^2 with dj_j=0.5 j^{-s}cos(pi j/3): iff s>1/4.
import numpy as np
from krein_min import *
def defect(W, qf, pf, n):
    k = W.k
    q = np.array([qf(n + i) for i in range(k + 1)]); p = np.array([pf(n + 1 + i) for i in range(k + 1)])
    o = minimizer(W, q[:k], p[:k])
    return np.sum((np.array([q[k], p[k]]) - o.Psi) ** 2), o
ns = [10 ** j for j in range(2, 8)]
W = Weight([0] * 4)
for c in (0.0, 0.5, 1.0):
    qf = lambda n: 0.5 * (-1.0) ** n * float(n) ** (-0.2)
    pf = lambda n: 1 - c / 4 * qf(n) ** 2
    r = []
    for n in ns:
        v = [defect(W, qf, pf, n + i)[0] for i in range(2)]
        r.append(n * np.mean(v))
    print(f"(a) A=x^4 c={c}: n*|defect|^2 at n=1e2..1e7:", " ".join(f"{v:.2e}" for v in r), flush=True)
for name, z, th, tau in (('x^2', [0, 0], np.pi / 2, np.pi / 4), ('(x-1)^2', [1, 1], np.pi / 3, 0.0)):
    W = Weight(z)
    for s in (0.2, 0.25, 0.3):
        dj = lambda j: 0.5 * float(j) ** (-s) * np.cos(th * j + tau)
        qf = lambda n: dj(2 * n + 1); pf = lambda n: 1 + dj(2 * n) / 2
        r = []
        for n in ns:
            v = [defect(W, qf, pf, n + i)[0] for i in range(6)]
            r.append(n * np.mean(v))
        print(f"(b,c) A={name} s={s}: n*|defect|^2:", " ".join(f"{v:.2e}" for v in r), f" expected power n^(1-4s)={1-4*s:+.2f}, observed {np.log10(r[-1]/r[-2]):+.2f}", flush=True)
