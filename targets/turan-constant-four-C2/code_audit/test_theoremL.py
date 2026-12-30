# Curated by Paata Ivanisvili
# Hostile audit: direct test of Theorem L.  K_Lambda(0;E) <= 2 kappa, kappa = sup{|q(0)| : deg q <= m, int_E |q|^2 W^-2 <= 1},
# W = smallest nonincreasing majorant of max(1, K_Lambda(y;E)) over the gaps of E (constant on each component of E).
# Everything in 200-400 bit arithmetic (python-flint); Gram matrices in closed form.
import random, sys, math
from multiprocessing import Pool
from flint import arb, acb, arb_mat, acb_mat, ctx
ctx.prec = 400
I_ = acb(0, 1)
def gram(lam, E):
    n = len(lam)
    def g(j, k):
        d = lam[j] - lam[k]
        s = acb(0)
        for a, b in E:
            s += (acb(b - a) if j == k else ((I_ * d * b).exp() - (I_ * d * a).exp()) / (I_ * d))
        return s
    return acb_mat([[g(j, k) for k in range(n)] for j in range(n)])
def Ksq(Ginv, lam, y):
    v = [(I_ * l * y).exp() for l in lam]; n = len(lam); s = acb(0)
    for j in range(n):
        for k in range(n): s += v[j].conjugate() * Ginv[j, k] * v[k]
    return s.real
# K^2(y) = v^* H^{-1} v with H_{jk} = int_E e^{i(l_j-l_k)t} dt, v_j = e^{i l_j y}. (Corrected 30 December 2026: a first version used v^T H^{-1} conj(v), the value at -y; this affected only the weight W.)
def polyK(E, Ws, m):
    n = m + 1
    M = arb_mat([[sum(((b ** (j + k + 1) - a ** (j + k + 1)) / (j + k + 1)) / (w * w) for (a, b), w in zip(E, Ws)) for k in range(n)] for j in range(n)])
    return M.inv()[0, 0].sqrt()
def job(seed):
    rng = random.Random(seed); out = []
    for _ in range(12):
        n = rng.randint(2, 8); m = n - 1; kind = rng.randint(0, 4)
        S = 10 ** rng.uniform(-0.5, 2.2) * m
        if kind == 0: x = [rng.random() for _ in range(n)]
        elif kind == 1: x = [0.02 * rng.random() if rng.random() < .5 else 1 - 0.02 * rng.random() for _ in range(n)]
        elif kind == 2: x = [10 ** (-4 * rng.random()) for _ in range(n)]
        elif kind == 3: x = [j / m + 1e-3 * rng.random() / m for j in range(n)]
        else: x = [rng.choice([0, .5, 1]) + 0.01 * rng.random() for _ in range(n)]
        lam = [arb(S * t) for t in x]
        r = rng.randint(1, 3); cuts = sorted(rng.random() ** rng.choice([1, 1, 2]) for _ in range(2 * r)); cuts[-1] = 1.0
        E = [(arb(cuts[2 * i]), arb(cuts[2 * i + 1])) for i in range(r)]
        if min(cuts[2 * i + 1] - cuts[2 * i] for i in range(r)) < 1e-3 or cuts[0] < 1e-4: continue
        try: Hi = gram(lam, E).inv()
        except Exception: continue
        def K(y): return Ksq(Hi, lam, arb(y)).sqrt()
        k0 = K(0.)
        if not (k0.rad() < 1e-6 * abs(k0.mid())): continue
        Ws = [None] * r; cur = arb(1)
        for i in range(r - 1, -1, -1):
            Ws[i] = cur           # value of W on component i = sup over gaps to the right
            if i > 0:
                b0, a1 = cuts[2 * i - 1], cuts[2 * i]
                for q in range(41):
                    v = K(b0 + (a1 - b0) * q / 40)
                    if float(v) > float(cur): cur = arb(float(v))
        kap = polyK(E, Ws, m)
        out.append((float(k0) / float(kap), float(k0) / float(polyK(E, [arb(1)] * r, m)), n, kind, S / m, r, [round(c, 4) for c in cuts], [round(float(w), 3) for w in Ws]))
    return out
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    with Pool(8) as P: R = [x for r in P.map(job, range(N)) for x in r]
    R.sort(key=lambda t: -t[0]); print("cases", len(R)); print("largest K_Lambda(0;E)/kappa (Theorem L says <= 2):")
    for x in R[:4]: print(x)
    R.sort(key=lambda t: -t[1]); print("largest K_Lambda(0;E)/K_0(0;E) (without the weight W; may exceed any bound if E has gaps):")
    for x in R[:4]: print(x)
    one = [x for x in R if x[5] == 1]; print("one interval: largest ratio K_Lambda/K_0 (exact theorem says <= 1): %.6f (%d cases)" % (max(x[1] for x in one), len(one)))
