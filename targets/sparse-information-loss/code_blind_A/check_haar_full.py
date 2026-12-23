# Curated by Paata Ivanisvili
# Blind reconstruction A, target sparse-information-loss: n = 1, pair (sigma_0, w_2) of Example 1 with the full number
# K = 2^N of generations for N = 3 and truncated K for N = 4, 5.  Tree arithmetic without a grid.
# f is constant on the cubes F(R) and on the cubes of generation K, g is constant on these cubes and on the two pieces of
# P \ R'(P).  For Haar multipliers and for A_S this is no restriction, except for the trivial part inside F(R) (norm 1).
# Lower bounds for the suprema by alternating maximization; floating point; evidence only.
import sys
import numpy as np

rng = np.random.default_rng(280)


class Tree:
    def __init__(self, N, K):
        self.N, self.K, self.M = N, K, 2 ** N
        self.iF = self.M // 2 - 1
        self.nz = np.array([p for p in range(self.M) if p != self.iF])
        eps = 2.0 ** (-N)
        self.r = [2.0 ** (-(N + 2) * j) for j in range(K + 1)]
        self.x = [4.0 ** j for j in range(K + 1)]
        lam = [self.r[j] * eps for j in range(K)]
        self.lam = lam
        # square roots of sigma- and w-masses of the pieces
        self.sF = [np.sqrt(self.x[j] * lam[j]) for j in range(K)]
        self.wF = [np.sqrt(lam[j] / self.x[j]) for j in range(K)]
        self.w1 = [np.sqrt(eps / self.x[j] * lam[j] / 4) for j in range(K)]
        self.w2 = [np.sqrt(eps / self.x[j] * lam[j] / 2) for j in range(K)]
        self.sK = np.sqrt(self.x[K] * self.r[K])
        self.wK = np.sqrt(eps / self.x[K] * self.r[K])
        self.cnt = [(self.M - 1) ** j for j in range(K + 1)]

    def rand_f(self):
        return [rng.standard_normal(self.cnt[j]) for j in range(self.K)] + [rng.standard_normal(self.cnt[self.K])]

    def one_f(self):
        return [np.full(self.cnt[j], self.sF[j]) for j in range(self.K)] + [np.full(self.cnt[self.K], self.sK)]

    def coef(self, F, top, G1=None, G2=None, isw=False):
        """bottom-up: masses and Haar coefficients. F[j]: normalized values on F(R), top: on generation K"""
        K, M = self.K, self.M
        m = top * (self.wK if isw else self.sK)
        self.low = [None] * K
        out = [None] * K
        for j in reversed(range(K)):
            mR = m.reshape(self.cnt[j], M - 1)
            lam = self.lam[j]
            if isw:
                a1, a2 = G1[j] * self.w1[j], G2[j] * self.w2[j]
            else:
                a1 = a2 = 0.0
            cP = (a1 + mR - a2) / np.sqrt(lam)
            cH = (a1 - mR) / np.sqrt(lam / 2)
            leaf = np.empty((self.cnt[j], M))
            leaf[:, self.nz] = mR + a1 + a2
            leaf[:, self.iF] = F[j] * (self.wF[j] if isw else self.sF[j])
            lev, a, L = [], leaf, lam
            while a.shape[1] > 1:
                L *= 2
                lev.append((a[:, 0::2] - a[:, 1::2]) / np.sqrt(L))
                a = a[:, 0::2] + a[:, 1::2]
            m = a[:, 0]
            out[j] = (lev, cP, cH)
        return out

    def synth(self, C, S, tow):
        """top-down: values of sum s_I c_I h_I on the pieces times the square root of the mass"""
        K, M = self.K, self.M
        v = np.zeros(1)
        F, G1, G2 = [None] * K, [None] * K, [None] * K
        for j in range(K):
            lev, cP, cH = C[j]
            slev, sP, sH = S[j]
            a = v[:, None]
            L = self.r[j]
            for c, s in zip(reversed(lev), reversed(slev)):
                t = s * c / np.sqrt(L)
                b = np.empty((a.shape[0], 2 * a.shape[1]))
                b[:, 0::2] = a + t
                b[:, 1::2] = a - t
                a = b
                L /= 2
            lam = self.lam[j]
            vF = a[:, self.iF]
            vP = a[:, self.nz]
            tP, tH = sP * cP / np.sqrt(lam), sH * cH / np.sqrt(lam / 2)
            if tow:
                F[j] = vF * self.wF[j]
                G1[j] = (vP + tP + tH) * self.w1[j]
                G2[j] = (vP - tP) * self.w2[j]
            else:
                F[j] = vF * self.sF[j]
            v = (vP + tP - tH).ravel()
        return F, v * (self.wK if tow else self.sK), G1, G2

    def haar_sup(self, start, it=40):
        F, top = start[:-1], start[-1]
        ones = None
        best = []
        # start for g: same as f with all signs +1
        Cf = self.coef(F, top)
        S = [([np.ones_like(c) for c in lev], np.ones_like(p), np.ones_like(h)) for lev, p, h in Cf]
        for _ in range(it):
            nf = np.sqrt(sum((a ** 2).sum() for a in F) + (top ** 2).sum())
            F = [a / nf for a in F]
            top = top / nf
            Cf = self.coef(F, top)
            gF, gt, g1, g2 = self.synth(Cf, S, True)
            ng = np.sqrt(sum((a ** 2).sum() for a in gF + g1 + g2) + (gt ** 2).sum())
            gF, g1, g2, gt = [a / ng for a in gF], [a / ng for a in g1], [a / ng for a in g2], gt / ng
            Cg = self.coef(gF, gt, g1, g2, True)
            S = [([np.where(c * d >= 0, 1.0, -1.0) for c, d in zip(A[0], B[0])], np.where(A[1] * B[1] >= 0, 1.0, -1.0),
                  np.where(A[2] * B[2] >= 0, 1.0, -1.0)) for A, B in zip(Cf, Cg)]
            F, top, _, _ = self.synth(Cg, S, False)
            best.append(np.sqrt(sum((a ** 2).sum() for a in F) + (top ** 2).sum()))
        return best[-1]

    def sparse(self, it=40, para=False, reverse=False):
        """power iteration for A_S (positive, start sigma) or, if para, for the dyadic paraproduct sum <h>_{R_i} e_{R_i},
        e_{R_i} = +1 on R_{i+1} and -1/(2^n - 1) on the rest of R_i, i < N, from L^2(sigma) to L^2(w)"""
        K, M, N = self.K, self.M, self.N
        rng_i = [(0, M)] + [(self.iF + 1 - 2 ** (N - i), self.iF + 1) for i in range(1, N + 1)]

        def up(F, top, G1, G2, isw, dual):
            m = top * (self.wK if isw else self.sK)
            av = [None] * K
            for j in reversed(range(K)):
                leaf = np.empty((self.cnt[j], M))
                leaf[:, self.nz] = m.reshape(self.cnt[j], M - 1) + ((G1[j] * self.w1[j] + G2[j] * self.w2[j]) if isw else 0)
                leaf[:, self.iF] = F[j] * (self.wF[j] if isw else self.sF[j])
                A = []
                for i, (a, b) in enumerate(rng_i):
                    if para and i == N:
                        continue
                    q = leaf[:, a:b].sum(1)
                    if dual:
                        c, d = rng_i[i + 1]
                        q = 2 * leaf[:, c:d].sum(1) - q
                    A.append(q / ((b - a) * self.lam[j]))
                av[j] = A
                m = leaf.sum(1)
            return av

        def down(av, tow, primal):
            v = np.zeros(1)
            F, G1, G2 = [None] * K, [None] * K, [None] * K
            for j in range(K):
                val = np.repeat(v[:, None], M, 1)
                for i, q in enumerate(av[j]):
                    a, b = rng_i[i]
                    if para and primal:
                        c, d = rng_i[i + 1]
                        val[:, a:b] -= q[:, None]
                        val[:, c:d] += 2 * q[:, None]
                    else:
                        val[:, a:b] += q[:, None]
                vP = val[:, self.nz]
                if tow:
                    F[j], G1[j], G2[j] = val[:, self.iF] * self.wF[j], vP * self.w1[j], vP * self.w2[j]
                else:
                    F[j] = val[:, self.iF] * self.sF[j]
                v = vP.ravel()
            return F, v * (self.wK if tow else self.sK), G1, G2

        if reverse:
            # the paraproduct (or A_S) from L^2(w) to L^2(sigma)
            gF = [np.full(self.cnt[j], self.wF[j]) for j in range(K)]
            g1 = [np.full((self.cnt[j], M - 1), self.w1[j]) for j in range(K)]
            g2 = [np.full((self.cnt[j], M - 1), self.w2[j]) for j in range(K)]
            gt = np.full(self.cnt[K], self.wK)
            first = None
            for _ in range(it):
                ng = np.sqrt(sum((a ** 2).sum() for a in gF + g1 + g2) + (gt ** 2).sum())
                gF, g1, g2, gt = [a / ng for a in gF], [a / ng for a in g1], [a / ng for a in g2], gt / ng
                F, top, _, _ = down(up(gF, gt, g1, g2, True, False), False, True)
                nf = np.sqrt(sum((a ** 2).sum() for a in F) + (top ** 2).sum())
                if first is None:
                    first = nf
                F, top = [a / nf for a in F], top / nf
                gF, gt, g1, g2 = down(up(F, top, None, None, False, para), True, False)
            return first, nf
        F = self.one_f()
        F, top = F[:-1], F[-1]
        first = None
        for _ in range(it):
            nf = np.sqrt(sum((a ** 2).sum() for a in F) + (top ** 2).sum())
            F = [a / nf for a in F]
            top = top / nf
            gF, gt, g1, g2 = down(up(F, top, None, None, False, False), True, True)
            ng = np.sqrt(sum((a ** 2).sum() for a in gF + g1 + g2) + (gt ** 2).sum())
            if first is None:
                first = ng
            F, top, _, _ = down(up(gF, gt, g1, g2, True, para), False, False)
        return first, ng

if __name__ == "__main__":
    print("N K | ||A_S(1_H sigma)||, ||A_S|| | dyadic paraproduct (T1 in BMO, T*1 = 0): on sigma, norm | sup over Haar multipliers (lower bounds, several starts)")
    for N, K in ((3, 2), (3, 4), (3, 6), (3, 8), (4, 2), (4, 3), (4, 4), (4, 5), (5, 2), (5, 3), (5, 4)):
        t = Tree(N, K)
        big = t.cnt[K] > 5e5
        a1, a = t.sparse(it=15 if big else 40)
        p1, p = t.sparse(it=15 if big else 40, para=True)
        hs = [t.haar_sup(t.one_f(), it=15 if big else 40)] + [t.haar_sup(t.rand_f(), it=20 if big else 60) for _ in range(1 if big else 4)]
        print("%d %d | %.3f %.3f | %.3f %.3f | %s" % (N, K, a1, a, p1, p, " ".join("%.3f" % h for h in hs)))
        sys.stdout.flush()
