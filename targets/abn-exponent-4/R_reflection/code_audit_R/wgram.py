# Curated by Paata Ivanisvili
# Hostile audit of n131_O (weighted reflection): Gram matrices for the norm  int_{R minus S} |F|^2 e^{-2 pi t l} dx  on PW_{t Sigma}.
# l = value L_k on the interval I_k (disjoint from S), 0 elsewhere.  Quadratic form = 1 - A_S - sum_k (1-e^{-2 pi t L_k}) A_{I_k},  A_J = P_Sigma 1_J P_Sigma.
import math, sys
from flint import arb, acb, acb_mat, ctx
from abn_hp import A, gl, nodes_needed
from gram import conj, relmax

class WGram:
    def __init__(s, S, Sig, t, steps=(), extra=0):
        s.t = t; J = [(A(a), A(b), None) for a, b in S] + [(A(a), A(b), A(L)) for a, b, L in steps]; G = [(A(a) * A(t), A(b) * A(t)) for a, b in Sig]
        LG = float(sum((b - a for a, b in G), arb(0))); m = float(sum((b - a for a, b, _ in J), arb(0))); Lm = max([float(A(L)) for _, _, L in steps] + [0.])
        digits = int(2 * math.pi * (m * LG + t * Lm) / math.log(10)) + 50; ctx.prec = int(3.4 * digits) + 120
        hull = float(max(float(b) for _, b, _ in J) - min(float(a) for a, _, _ in J)) + 1.0; xs = []; ws = []; comp = []
        for j, (a, b) in enumerate(G):
            n = nodes_needed(float(b - a), hull, digits // 2 + 20) + extra; r, w = gl(n); h = (b - a) / 2; c = (a + b) / 2
            for k in range(n): xs.append(c + h * r[k]); ws.append((h * w[k]).sqrt()); comp.append(j)
        n = len(xs); s.n = n; s.xs = xs; s.ws = ws; s.comp = comp; s.N = len(G); pi = arb.pi(); s.I2 = I2 = acb(0, 1) * 2 * pi
        E = []
        for a, b, L in J:
            th = arb(1) if L is None else 1 - (-2 * pi * A(t) * L).exp()
            E.append((th, b - a, [(-I2 * a * x).exp() for x in xs], [(-I2 * b * x).exp() for x in xs]))
        M = acb_mat(n, n)
        for i in range(n):
            for j in range(i + 1):
                v = acb(0)
                if i == j:
                    for th, l, Ea, Eb in E: v += th * l
                else:
                    for th, l, Ea, Eb in E: v += th * (Eb[i] * Eb[j].conjugate() - Ea[i] * Ea[j].conjugate())
                    v = v / (-I2 * (xs[i] - xs[j]))
                v = v * ws[i] * ws[j]
                if i == j: M[i, i] = 1 - v
                else: M[i, j] = -v; M[j, i] = -v.conjugate()
        inv = M.inv(); s.inv = acb_mat(n, n, [acb(inv[i, j].real.mid(), inv[i, j].imag.mid()) for i in range(n) for j in range(n)])
    def K(s, x):
        x = A(x) if not isinstance(x, (arb, acb)) else x; R = acb_mat(s.n, s.N)
        for i in range(s.n): R[i, s.comp[i]] = (-s.I2 * x * s.xs[i]).exp() * s.ws[i]
        Q = s.inv * R; P = acb_mat(s.N, s.N)
        for k in range(s.N):
            col = [acb(0)] * s.N
            for i in range(s.n): col[s.comp[i]] = col[s.comp[i]] + R[i, s.comp[i]].conjugate() * Q[i, k]
            for j in range(s.N): P[j, k] = acb(col[j].real.mid(), col[j].imag.mid())
        return P
    def logpe(s, x):  # log p_x(e)
        P = s.K(x); return float(sum((P[j, k] for j in range(s.N) for k in range(s.N)), acb(0)).real.log()) / 2

if __name__ == "__main__":
    what = sys.argv[1]
    Sig = [(0, '0.55'), ('0.8', '1.25')]
    if what == "reality":  # S = [0,1], l = 0.35 on (1,1.5): contact near 1, no contact farther out
        for t in (6, 12, 18, 24, 30):
            g = WGram([(0, 1)], Sig, t, [(1, '1.5', '0.35')]); out = []
            for x in ('-0.1', '0.5', '0.95', '1.05', '1.15', '1.25', '1.35', '1.45', '1.6'):
                K = g.K(x); out.append(f"{x}: psi={relmax(conj(K), K) / (2 * t):.4f}, chi/pi={g.logpe(x) / (math.pi * t):.3f}")
            print(f"t={t} n={g.n}: " + "; ".join(out), flush=True)
    if what == "reflect":  # S = [0,1] u [1.2,1.3]; mirror c = 0.8 (admissible for S). ok: l larger on the left; bad: l only on the right
        for t in (6, 12, 18, 24):
            for nm, st in (("(ii) holds", [('0.3', '0.31', 0)][:0] + [('-0.6', 0, '0.4'), ('1.3', '1.6', '0.2')]), ("(ii) VIOLATED", [('1.3', '2.2', '0.45')])):
                g = WGram([(0, 1), ('1.2', '1.3')], Sig, t, st); row = []
                for c in ('0.7', '0.85', '1.05'):
                    row.append(f"c={c}: " + " ".join(f"{relmax(g.K(A(c) + A(d)), g.K(A(c) - A(d))) / (2 * t):.4f}" for d in ('0.05', '0.2', '0.4', '0.6', '0.8')))
                print(f"t={t} {nm}: rho at d=.05,.2,.4,.6,.8  " + "; ".join(row), flush=True)
