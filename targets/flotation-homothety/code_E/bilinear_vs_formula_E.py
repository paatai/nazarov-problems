"""Constructor E: independent check of the closed formula for N_lam(f)''' (evidence only).

For f = s*g, N_lam(s g)''' / s^2 -> Q''' as s -> 0, where Q = (1/2) D^2 Phi_lam(1)[g,g] has the bilinear symbol
b(j,l) of Lemma D.10 (verified symbolically by the hostile audit of the fourth pass).  The closed formula is
round-off free, so small s can be used; the error should scale like s (cubic remainder).
"""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body  # noqa: E402
from t2a_test_E import N3_formula  # noqa: E402

out = []


def say(s):
    print(s, flush=True)
    out.append(s)


def bsym(J, L, lam):
    b0 = np.arcsin(lam)
    c = np.cos(b0)
    K = J + L
    ip = lambda n: 1j ** (np.mod(n, 4))  # noqa: E731
    first = (ip(J) * np.cos(J * b0) + ip(L) * np.cos(L * b0) - ip(K) * np.cos(K * b0) - lam ** 2) / c
    Ks = np.where(K == 0, 1, K)
    sec = np.where(K == 0, (J * L + 1) * b0 / lam, ip(K) * (J * L + 1) * np.sin(K * b0) / (Ks * lam))
    return first + sec


def Q3(coef, lam, th):
    ks, fh = [], []
    for k, (a, b) in coef.items():
        ks += [k, -k]
        fh += [(a - 1j * b) / 2, (a + 1j * b) / 2]
    ks, fh = np.array(ks), np.array(fh)
    vals = np.zeros(len(th), complex)
    for i in range(len(ks)):
        for j in range(len(ks)):
            K = ks[i] + ks[j]
            vals += 0.5 * bsym(ks[i], ks[j], lam) * fh[i] * fh[j] * (1j * K) ** 3 * np.exp(1j * K * th)
    return vals.real


if __name__ == '__main__':
    rng = np.random.default_rng(3)
    th = np.linspace(0, np.pi, 2048, endpoint=False)
    say("max|N'''(s g)/s^2 - Q'''(g)| / max|Q'''(g)|  for random g (modes 4..K), ||g||_C3 = 1")
    for K, lam in [(12, 0.3), (12, 0.05), (40, 0.1), (60, 0.02)]:
        g = {k: tuple(rng.normal(size=2) / k ** 3) for k in range(4, K + 1, 2)}
        B0 = Body(g)
        d3 = sum(np.max(np.abs(B0.h(th, d) - (1.0 if d == 0 else 0.0))) for d in range(4))
        g = {k: (a / d3, b / d3) for k, (a, b) in g.items()}
        q = Q3(g, lam, th)
        row = "  K = %-3d lam = %-5.3f:" % (K, lam)
        for s in [1e-2, 1e-3, 1e-4]:
            Bs = Body({k: (s * a, s * b) for k, (a, b) in g.items()})
            n3 = N3_formula(Bs, th, lam)[0] / s ** 2
            row += "   s = %.0e: %.2e" % (s, np.max(np.abs(n3 - q)) / np.max(np.abs(q)))
        say(row)
    open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(out) + "\n")
