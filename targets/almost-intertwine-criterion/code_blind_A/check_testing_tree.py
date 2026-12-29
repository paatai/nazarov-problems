# Curated by Paata Ivanisvili
"""Checks for testing_notes_A.md (matrix two-weight problem on separated trees of arcs, problem N013).

Finite tree with b children and n generations on the circle, one point per leaf, random r x r matrix masses.
T = R_t with kernel 1/(x - t y), acting from L^2(M_A) to L^2(M_B).

A = sup over siblings Q', Q'' of ||M_A(Q'')^{1/2} M_B(Q')^{1/2}|| / dist(Q',Q'').
Checked: (1) Lemma 1: sibling blocks have norm <= 4 A, blocks minus constant kernel <= 16 delta A;
         (2) Lemma 2: the oscillation blocks satisfy ||O_{k,i}|| <= 16 b delta^i A;
         (3) the decomposition <Tf,g> = <T P_0 f,P_0 g> + sum <T P_k f,D_k g> + sum <T D_k f,P_k g> + sum <T D_k f,D_k g>;
         (4) the ratio ||T|| / (testing constant + A) for random measures.
"""
import numpy as np

rng = np.random.default_rng(7)


def psd_factor(r, rank, scale):
    return scale * (rng.standard_normal((r, rank)) + 1j * rng.standard_normal((r, rank)))


class Tree:
    """arcs given by angles; children of an arc of length h have length <= delta * gap, equally spaced"""

    def __init__(self, b, n, delta, top=1.0):
        self.b, self.n = b, n
        self.levels = [[(0.0, top)]]
        for _ in range(n):
            new = []
            for (a, h) in self.levels[-1]:
                # b children of length c, gaps g with c = 0.9*delta*g (0.9: chord versus arc length)
                g = h / ((b - 1) + b * 0.9 * delta) if b > 1 else h
                c = 0.9 * delta * g
                for j in range(b):
                    new.append((a + j * (c + g), c))
            self.levels.append(new)
        self.theta = np.array([a + h * rng.uniform(0, 1) for a, h in self.levels[n]])
        self.x = np.exp(1j * self.theta)
        self.N = len(self.x)

    def members(self, k, j):
        m = self.b ** (self.n - k)
        return np.arange(j * m, (j + 1) * m)


def run(b, n, delta, r, t, kind):
    tr = Tree(b, n, delta)
    N = tr.N
    # masses M_A({x}) = Va Va*, M_B({x}) = Vb Vb*, disjoint supports or orthogonal ranges at a common point
    Va, Vb = np.zeros((N, r, r), complex), np.zeros((N, r, r), complex)
    for p in range(N):
        if kind == "disjoint":
            if rng.uniform() < 0.5:
                Va[p] = psd_factor(r, r, np.exp(rng.normal(0, 2.0)))
                if rng.uniform() < .5: Va[p][:, 1:] = 0
            else:
                Vb[p] = psd_factor(r, r, np.exp(rng.normal(0, 2.0)))
                if rng.uniform() < .5: Vb[p][:, 1:] = 0
        else:                                     # common atoms, orthogonal rank one densities
            u = rng.standard_normal(r) + 1j * rng.standard_normal(r); u /= np.linalg.norm(u)
            v = rng.standard_normal(r) + 1j * rng.standard_normal(r); v -= u * np.vdot(u, v); v /= np.linalg.norm(v)
            Va[p][:, 0] = u * np.exp(rng.normal(0, 2.0))
            Vb[p][:, 0] = v * np.exp(rng.normal(0, 2.0))
    x = tr.x
    # matrix of T in the orthonormal pictures L^2(M_A) ~ l^2 (f -> Va* f), L^2(M_B) ~ l^2
    ker = 1.0 / (x[:, None] - t * x[None, :])
    G = np.einsum('pji,qjk->piqk', Vb.conj(), Va)      # Vb_p* Va_q
    Tm = (G * ker[:, None, :, None]).reshape(N * r, N * r)
    idx = lambda mem: (mem[:, None] * r + np.arange(r)[None, :]).ravel()
    MA = lambda mem: np.einsum('pij,pkj->ik', Va[mem], Va[mem].conj())
    MB = lambda mem: np.einsum('pij,pkj->ik', Vb[mem], Vb[mem].conj())

    def sq(M):
        w, U = np.linalg.eigh((M + M.conj().T) / 2)
        return (U * np.sqrt(np.clip(w, 0, None))) @ U.conj().T

    # A = sup over siblings  ||M_A(Q'')^{1/2} M_B(Q')^{1/2}|| / dist(Q',Q'')   (sibling A2 constant)
    Acon, l1a, l1b = 0.0, 0.0, 0.0
    blocks = []
    for k in range(n):
        for j in range(b ** k):
            for c1 in range(b):
                for c2 in range(b):
                    if c1 == c2: continue
                    m1, m2 = tr.members(k + 1, j * b + c1), tr.members(k + 1, j * b + c2)
                    a1, h1 = tr.levels[k + 1][j * b + c1]; a2, h2 = tr.levels[k + 1][j * b + c2]
                    gap = (a2 - a1 - h1) if a2 > a1 else (a1 - a2 - h2)
                    d = 2 * np.sin(gap / 2)
                    s = np.linalg.norm(sq(MA(m2)) @ sq(MB(m1)), 2) / d
                    Acon = max(Acon, s)
                    B = Tm[np.ix_(idx(m1), idx(m2))]
                    z1, z2 = np.exp(1j * (a1 + h1 / 2)), np.exp(1j * (a2 + h2 / 2))
                    B0 = (G[np.ix_(m1, range(r), m2, range(r))] / (z1 - t * z2)).reshape(len(m1) * r, len(m2) * r)
                    blocks.append((np.linalg.norm(B, 2), np.linalg.norm(B - B0, 2), s))
    for (nb, ne, s) in blocks:
        if s > 1e-12:
            l1a, l1b = max(l1a, nb / s), max(l1b, ne / (delta * s))

    # projections P_k onto functions constant on the arcs of generation k (in the l^2 pictures)
    def proj(V, k):
        P = np.zeros((N * r, N * r), complex)
        for j in range(b ** k):
            mem = tr.members(k, j)
            C = V[mem].conj().transpose(0, 2, 1).reshape(len(mem) * r, r)     # e -> V_p* e
            U, sv, _ = np.linalg.svd(C, full_matrices=False)
            U = U[:, sv > 1e-10 * max(sv.max(), 1e-300)]
            P[np.ix_(idx(mem), idx(mem))] = U @ U.conj().T
        return P
    PA, PB = [proj(Va, k) for k in range(n + 1)], [proj(Vb, k) for k in range(n + 1)]
    # level operators T_l and oscillation blocks O_{k,i} = (1-P_k) T_{k-i}
    lev = np.zeros((N, N), int)
    for k in range(1, n + 1):
        g = np.arange(N) // b ** (n - k)
        lev += (g[:, None] == g[None, :])
    lev = np.repeat(np.repeat(lev, r, 0), r, 1)
    Tl = [Tm * (lev == l) for l in range(n)]
    ratio2 = 0.0
    for k in range(1, n + 1):
        for i in range(1, k + 1):
            O = Tl[k - i] - PB[k] @ Tl[k - i]
            ratio2 = max(ratio2, np.linalg.norm(O, 2) / (b * delta ** i * Acon))
    # decomposition (3)
    f = PA[n] @ (rng.standard_normal(N * r) + 1j * rng.standard_normal(N * r))
    g = PB[n] @ (rng.standard_normal(N * r) + 1j * rng.standard_normal(N * r))
    DA = [PA[k + 1] - PA[k] for k in range(n)]; DB = [PB[k + 1] - PB[k] for k in range(n)]
    form = lambda u, v: np.vdot(v, Tm @ u)
    tot = form(PA[0] @ f, PB[0] @ g) + sum(form(PA[k] @ f, DB[k] @ g) + form(DA[k] @ f, PB[k] @ g)
                                           + form(DA[k] @ f, DB[k] @ g) for k in range(n))
    dec = abs(tot - form(f, g)) / abs(form(f, g))
    # testing constants on tree arcs, both sides
    tc = 0.0
    for V, M in ((Va, Tm), (Vb, Tm.conj().T)):
        for k in range(n + 1):
            for j in range(b ** k):
                mem = tr.members(k, j)
                C = V[mem].conj().transpose(0, 2, 1).reshape(len(mem) * r, r)
                U, sv, _ = np.linalg.svd(C, full_matrices=False)
                if sv.max() == 0: continue
                U = U[:, sv > 1e-10 * sv.max()]
                tc = max(tc, np.linalg.norm(M[np.ix_(idx(mem), idx(mem))] @ U, 2))
    return l1a, l1b, ratio2, dec, np.linalg.norm(Tm, 2), tc, Acon


print(" kind      b n  delta  r   blocks/A(<=4)  err/(dA)(<=16)  osc/(b d^i A)(<=16)  decomposition   ||T||/(Test+A)")
for kind in ("disjoint", "orthogonal"):
    for (b, n, delta) in ((2, 5, 1 / 8), (2, 6, 1 / 16), (3, 4, 1 / 8)):
        for r in (1, 2, 3):
            if kind == "orthogonal" and r == 1: continue
            best = np.zeros(4); rat = 0.0
            for rep in range(6):
                l1a, l1b, q, dec, nT, tc, Ac = run(b, n, delta, r, 1 - 1e-9, kind)
                best = np.maximum(best, [l1a, l1b, q, dec]); rat = max(rat, nT / (tc + Ac))
            print(f" {kind:10s}{b} {n}  {delta:.4f} {r}   {best[0]:9.3f}      {best[1]:9.3f}       {best[2]:9.3f}"
                  f"          {best[3]:.1e}       {rat:.3f}")
