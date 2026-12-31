# Curated by Paata Ivanisvili
"""Theorem 1.2: -log(delta(E,t Sigma))/(2 pi t) in high precision (flint), compared with the bound, for random E, Sigma.
Control: two intervals, exponent 1/2 |E||Sigma| must be seen."""
import flint, math, random, sys, time
from flint import arb, acb, acb_mat, arb_mat, ctx
ctx.prec = 200
random.seed(4)

_leg = {}
def leg(n):
    if n not in _leg:
        _leg[n] = [arb.legendre_p_root(n, k, weight=True) for k in range(n)]
    return _leg[n]

def quad(ints, n):
    pts = []
    for a, b in ints:
        c, r = (arb(a) + arb(b)) / 2, (arb(b) - arb(a)) / 2
        for x, w in leg(n):
            pts.append(((c + r * x).mid(), (r * w).mid()))
    return pts

def logdelta(E, S, t, n):
    """log(1/delta(E,tS)): smallest eigenvalue of I-K*K by inverse iteration; K_{kj}=sqrt(w_k w_j) e(-t xi_k x_j)."""
    # nodes: Gauss rule must resolve all frequencies xi-xi' in the hull of tS (and x-x' in the hull of E); n = extra nodes
    hE, hS = E[-1][1] - E[0][0], t * (S[-1][1] - S[0][0])
    X = [z for (a, b) in E for z in quad([(a, b)], int(math.pi * hS * (b - a) / 2) + n)]
    Y = [z for (a, b) in S for z in quad([(t * a, t * b)], int(math.pi * hE * t * (b - a) / 2) + n)]
    N = len(X)
    K = acb_mat(len(Y), N, [(acb(0, -2 * arb.pi() * xi * x).exp() * (w * v).sqrt()).mid() for xi, v in Y for x, w in X])
    A = acb_mat(len(Y), N, [K[i, j].conjugate() for i in range(len(Y)) for j in range(N)]).transpose() * K
    B = acb_mat(N, N, [((1 if i == j else 0) - A[i, j]).mid() for i in range(N) for j in range(N)])
    v = acb_mat(N, 1, [acb(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(N)])
    Bi = B.solve(acb_mat(N, N, [1 if i == j else 0 for i in range(N) for j in range(N)]), algorithm="approx") if False else None
    lam = None
    for it in range(12):
        w = B.solve(v, algorithm="approx")
        w = acb_mat(N, 1, [w[i, 0].mid() for i in range(N)])
        num = sum((float(1) * (w[i, 0] * w[i, 0].conjugate()).real for i in range(N)), arb(0))
        den = sum(((v[i, 0] * v[i, 0].conjugate()).real for i in range(N)), arb(0))
        new = (num / den).mid().sqrt()
        nr = num.mid().sqrt()
        v = acb_mat(N, 1, [(w[i, 0] / nr).mid() for i in range(N)])
        if lam is not None and abs(float(new / lam) - 1) < 1e-6:
            lam = new; break
        lam = new
    return float(lam.log())

if __name__ == "__main__":
    t0 = time.time()
    # control: interval against interval: slope tends to pi |E||S|
    s = [logdelta([(0, 1)], [(0, 1)], t, 28) for t in (6, 8, 10)]
    print("control interval/interval: slopes/(2pi) =", [(s[i + 1] - s[i]) / 2 / (2 * math.pi) for i in range(2)], "(limit 0.5)", flush=True)
    E, S = [(0, 1)], [(0, .755), (.755 + 2.737, 1 + 2.737)]
    for n in (20, 28, 36):
        a, b, c = [logdelta(E, S, t, n) for t in (9, 12, 15)]
        print("convergence in n for the former outlier: n", n, "slopes/(2pi)", (b - a) / 3 / (2 * math.pi), (c - b) / 3 / (2 * math.pi), "bound", .5 * (.755 + .245 / (2 * 2.737)), flush=True)
    worst = -9
    k = 0
    while time.time() - t0 < float(sys.argv[1]):
        k += 1
        m = random.choice([1, 2, 3])
        l = [random.uniform(.15, 1) for _ in range(m)]; L = sum(l); l = [x / L for x in l]
        E = []; x = 0
        for y in l:
            E.append((x, x + y)); x += y + random.choice([.05, .2, .5, 1, 2]) * random.uniform(.5, 1.5)
        s2 = random.uniform(.15, .5); s1 = 1 - s2; g = random.uniform(.5, 3)
        S = [(0, s1), (s1 + g, 1 + g)]
        bound = .5 * (s1 + s2 * (s1 + s2) / (2 * g))
        n = 26
        a, b = logdelta(E, S, 9, n), logdelta(E, S, 12, n)
        sl = (b - a) / 3 / (2 * math.pi)
        rr = sl / bound
        if rr > worst:
            worst = rr
            print("k", k, "E", [(round(p, 3), round(q, 3)) for p, q in E], "s2 %.3f g %.3f slope/(2pi) %.4f bound %.4f trivial .5" % (s2, g, sl, bound), flush=True)
    print("examples", k, " max slope/bound =", worst)
