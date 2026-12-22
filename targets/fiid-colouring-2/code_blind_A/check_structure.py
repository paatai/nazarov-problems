# Curated by Paata Ivanisvili
# Evidence only: the classes, the offspring laws Phi_kappa, B_0(d) and the colouring process of Theorem 2, on random d-regular
# graphs (pairing model), for short lists of thresholds.  (The lists of Proposition 3 cannot be simulated: the trajectory is
# unstable, a change of c_1 by h changes P(o in A_15) by about 3000 h.)
import math
import numpy as np
C = math.comb
rng = np.random.default_rng(11)

class Model:
    def __init__(s, d, c):
        s.d, s.J, s.c = d, len(c), c; J = s.J
        s.pi = [None] + [[min(1, max(0, cn - i)) for i in range(d + 1)] for cn in c]
        p = [0.0] * (d + 1); p[d] = 1.0
        s.al, s.ga, s.be, s.si, s.de, s.P = ([0.0] * (J + 1) for _ in range(6)); s.P[0] = 1.0
        for n in range(1, J + 1):
            pi = s.pi[n]; l = [a / s.P[n - 1] for a in p]; R = range(1, d + 1)
            al = sum(l[i] * pi[i] for i in R); ga = sum(l[i] * pi[i] * (1 - al) ** (i - 1) for i in R)
            si = sum(l[i] * (1 - pi[i]) * (1 - ga) ** (i - 1) for i in R); be, de = al - ga, 1 - al - si
            p = [0.0] + [sum(p[i] * (1 - pi[i]) * C(i - 1, k - 1) * si ** (k - 1) * (be + de) ** (i - k) for i in range(k, d + 1)) for k in R]
            s.al[n], s.ga[n], s.be[n], s.si[n], s.de[n], s.P[n] = al, ga, be, si, de, sum(p)
        s.phi = [1.0] * (J + 1); s.H1, s.root1 = s.H({})
        s.phi = [1.0] + [s.H1[("d", n)] / s.P[n] for n in range(1, J + 1)]
    def H(s, y):
        d, J = s.d, s.J; g = lambda k: y.get(k, 1.0)
        W = [[0.0] * (d + 1) for _ in range(J + 1)]; W[0][d] = 1.0; B = [None] * (J + 1); e, S, m, z = {}, {}, {}, {}
        for n in range(1, J + 1):
            h = 1 - s.phi[n] + s.phi[n] * g(("d", n)); e[n] = s.de[n] * g(("a", n)) + s.be[n] * g(("b", n))
            S[n] = s.si[n] * h + e[n]; m[n] = s.si[n] * h + s.de[n] * g(("a", n)); z[n] = s.al[n] * g(("c", n))
            for k in range(1, d + 1): W[n][k] = sum(W[n-1][i] * (1 - s.pi[n][i]) * C(i-1, k-1) * s.si[n] ** (k-1) * e[n] ** (i-k) for i in range(k, d + 1))
        yl = g("L"); B[J] = [yl ** i for i in range(d + 1)]
        for n in range(J, 0, -1):
            B[n-1] = [s.pi[n][i] * ((m[n]+z[n]) ** i - m[n] ** i) + (1 - s.pi[n][i]) * ((S[n]+s.ga[n]) ** i - S[n] ** i
                      + sum(C(i, k) * s.si[n] ** k * e[n] ** (i-k) * B[n][k] for k in range(i + 1))) for i in range(d + 1)]
        R, out = range(1, d + 1), {}
        for n in range(1, J + 1):
            w, pi = W[n-1], s.pi[n]
            out["a", n] = sum(w[i] * (1 - pi[i]) * ((S[n]+s.ga[n]) ** (i-1) - S[n] ** (i-1)) for i in R)
            out["b", n] = sum(w[i] * pi[i] * ((m[n]+z[n]) ** (i-1) - m[n] ** (i-1)) for i in R)
            out["c", n] = sum(w[i] * pi[i] * (m[n]+z[n]) ** (i-1) for i in R)
            out["d", n] = sum(W[n][i] * B[n][i-1] for i in R)
        out["L"] = sum(W[J][i] * yl ** (i-1) for i in R)
        return out, B[0][d]
    def x(s, q, t):
        x = {k: 1.0 for k in s.H1 if s.H1[k] > 0}
        for _ in range(100000):
            xn = {k: 0.0 for k in x}
            for j in range(2, q + 1):
                h, _r = s.H({k: (1-t) ** 3 * (1 - j / q * (1 - x[k])) for k in x})
                for k in x: xn[k] += (1-t) * (-1) ** j * (j-1) * C(q, j) * h[k] / s.H1[k]
            err = max(abs(xn[k] - x[k]) for k in x); x = xn
            if err < 1e-12: break
        return x
    def whole(s, q, t):
        x = s.x(q, t)
        return sum((1-t) * (-1) ** j * (j-1) * C(q, j) * s.H({k: (1-t) ** 3 * (1 - j / q * (1 - x[k])) for k in x})[1] / s.root1 for j in range(2, q + 1))

def rounds(M, N):
    """one random graph: returns F, neighbour table, half-edge marks, class codes of (w -> v) and of (v -> w), and the mask 'both ends in F'"""
    d, c, J = M.d, M.c, M.J
    he = rng.permutation(N * d); a, b = he[0::2], he[1::2]
    nb = np.empty(N * d, np.int64); nb[a] = b // d; nb[b] = a // d; nb = nb.reshape(N, d)
    A = np.ones(N, bool); I = np.zeros(N, bool); rem = np.full(N, J + 1); act = np.zeros(N, bool)
    for n in range(1, J + 1):
        Rn = A & (rng.random(N) < c[n-1] - A[nb].sum(1)); In = Rn & ~Rn[nb].any(1); I |= In
        out = A & (Rn | In[nb].any(1)); rem[out] = n; act |= Rn; A &= ~out
    F = ~I; nv, nw, av, aw = rem[:, None], rem[nb], act[:, None], act[nb]
    # codes: a_n = 4n, b_n = 4n+1, c_n = 4n+2, d_n = 4n+3, L = 0
    cls = lambda n1, a1, n2, a2: np.where(n1 < n2, 4 * n1 + a1, np.where(n1 > n2, 4 * n2 + 3, np.where(n1 > J, 0, np.where(a1 & a2, 4 * n1 + 2, 4 * n1 + a1))))
    return F, nb, a, cls(nw, aw, nv, av), cls(nv, av, nw, aw), F[:, None] & F[nb]

def structure(d, c, N, runs):
    """offspring laws: E prod_children y_class, simulation against Phi_kappa(y) and B_0(d)(y)/B_0(d)(1); errors from the spread over independent graphs"""
    M = Model(d, c); names = {0: "L"}; names.update({4 * n + i: ("abcd"[i], n) for n in range(1, M.J + 1) for i in range(4)})
    ys = [{k: rng.random() for k in names.values()} for _ in range(3)]; data = {}
    for _ in range(runs):
        F, nb, a, code, back, ok = rounds(M, N); data.setdefault(("P(F)", 0), []).append(F.mean())
        for tr, y in enumerate(ys):
            tab = np.ones(4 * M.J + 4)
            for k, nm in names.items(): tab[k] = y[nm]
            full = np.where(ok, tab[code], 1.0).prod(1); off = full[nb] / tab[back]      # offspring of w seen from v
            data.setdefault(("root", tr), []).append(full[F].mean())
            for k, nm in names.items():
                sel = ok & (code == k)
                if sel.sum() > 200: data.setdefault((nm, tr), []).append(off[sel].mean())
    print(f"d={d} thresholds {c}, {runs} independent graphs with N={N}"); z = []
    for (nm, tr), v in data.items():
        if len(v) < runs: continue
        Hy, r = M.H(ys[tr]); g = M.root1 if nm == "P(F)" else r / M.root1 if nm == "root" else Hy[nm] / M.H1[nm]
        f, se = np.mean(v), np.std(v, ddof=1) / runs ** .5; z.append((f - g) / se)
        if tr == 0: print(f"  {str(nm):10s} simulation {f:.6f} +- {se:.6f}   formula {g:.6f}")
    z = np.array(z); print(f"  {len(z)} comparisons (3 vectors y): root mean square deviation {np.sqrt((z**2).mean()):.2f} standard errors, largest {abs(z).max():.2f}")

def process(d, c, q, N):
    M = Model(d, c); F, nb, a, *_ = rounds(M, N)
    print(f"d={d} q={q} thresholds {c}, colouring process on one graph with N={N}")
    # colouring process
    tv = np.where(F, rng.random(N), 2.0); u = np.arange(N).repeat(d); wv = nb.ravel(); half = np.zeros(N * d, bool); half[a] = True
    e = np.nonzero(half & F[u] & F[wv])[0]; te = 1 - np.cbrt(1 - rng.random(len(e)))
    ev = sorted([(t, int(v), -1) for v, t in enumerate(tv) if t < 1] + [(t, int(u[i]), int(wv[i])) for t, i in zip(te, e)])
    L = [set(range(q)) for _ in range(N)]; col = [-1] * N; nF = int(F.sum()); unc = nF; Fl = F.tolist(); nbl = nb.tolist(); R = np.random.default_rng(3)
    def paint(v, k):
        nonlocal unc
        st = [(v, k)]
        while st:
            v, k = st.pop()
            if col[v] >= 0: continue
            col[v] = k; unc -= 1
            for w in nbl[v]:
                if Fl[w] and col[w] < 0:
                    L[w].discard(k)
                    if len(L[w]) <= 1: st.append((w, next(iter(L[w])) if L[w] else int(R.integers(q))))
    T = [0.01, 0.03, 0.1, 0.2, 0.4, 0.7]; k = 0
    for t, v, w in ev:
        while k < len(T) and t > T[k]: print(f"  t={T[k]:.2f} uncoloured part of F: simulation {unc / nF:.5f}, formula {M.whole(q, T[k]):.5f}"); k += 1
        pair = [v] if w < 0 else ([v, w] if R.random() < .5 else [w, v])
        for v in pair:
            if col[v] < 0: paint(v, sorted(L[v])[int(R.integers(len(L[v])))])
    mono = sum(1 for v in range(N) if Fl[v] for w in nbl[v] if Fl[w] and col[w] == col[v]) // 2
    print(f"  monochromatic edges at the end: {mono} (caused by cycles of the finite graph), uncoloured {unc}")

if __name__ == "__main__":
    structure(7, [7.4, 6.3, 5.2, 4.3], 50000, 24)
    structure(4, [4.3, 3.2, 2.5, 1.7, 2.2], 80000, 24)
    process(7, [7.4, 6.3, 5.2, 4.3], 4, 200000)
    process(4, [4.3, 3.2, 2.5, 1.7, 2.2], 3, 300000)
