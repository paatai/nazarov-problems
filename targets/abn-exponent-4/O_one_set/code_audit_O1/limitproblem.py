# Curated by Paata Ivanisvili
# Own solver for the limit problem t -> infinity for Sigma = two intervals (lengths s1 >= s2, gap g): largest b1, b2 >= 0 with Lambda b1 = s1, Lambda b2 = s2 on S, b1 = b2 = b off S; where b > 0 off S: Lambda(b1+b2) <= -2g, Lambda b1 <= s1, Lambda b2 <= s2 (all three are needed).
# (Lambda = |d/dx|; log|F_j| ~ pi t b_j.)  Attack on Lemmas 24, 25: |{b>0} u S| <= R(s1-s2, s2, g)|S|, and on Theorem 19: max b2 <= B_2 |S|.
import numpy as np, sys
from rfun import Rfun, B
def solve(S, s1, s2, g, h, W):                      # S = list of intervals; window [x0-W, x1+W]
    a, b = min(x for x, y in S)-W, max(y for x, y in S)+W; n = int(round((b-a)/h)); h = (b-a)/n; x = a+h*(np.arange(n)+.5); inS = np.zeros(n, bool)
    for p, q in S: inS |= (x > p) & (x < q)
    d = np.abs(np.subtract.outer(np.arange(n), np.arange(n))).astype(float); np.fill_diagonal(d, 1.); L = -1/(h*(d*d-.25))/np.pi; np.fill_diagonal(L, 4/h/np.pi); I = np.flatnonzero(inS); Z = ~inS
    O = np.flatnonzero(Z); D = 4/h/np.pi; m = len(I); pol = np.zeros(len(O), int)           # policies off S: 0: b = 0, 1: Lambda(b1+b2) = -2g, 2: Lambda b2 = s2, 3: Lambda b1 = s1; the solution of b = max(0, min(f1,f2,f3)) is unique
    LII = L[np.ix_(I, I)]; LIO = L[np.ix_(I, O)]; LOO = L[np.ix_(O, O)]; seen = set()
    for it in range(300):
        act = np.flatnonzero(pol); k = len(act); q = pol[act]; A = np.zeros((2*m+k, 2*m+k)); r = np.r_[np.full(m, s1), np.full(m, s2), np.select([q == 1, q == 2], [-2*g, s2], s1)]
        A[:m, :m] = A[m:2*m, m:2*m] = LII; A[:m, 2*m:] = A[m:2*m, 2*m:] = LIO[:, act]; c1 = (q != 2).astype(float)[:, None]; c2 = (q != 3).astype(float)[:, None]; LI = LIO[:, act].T
        A[2*m:, :m] = c1*LI; A[2*m:, m:2*m] = c2*LI; A[2*m:, 2*m:] = (c1+c2)*LOO[np.ix_(act, act)]; u = np.linalg.solve(A, r); b = np.zeros(len(O)); b[act] = u[2*m:]; bz = b[act]
        lo = LOO @ b-D*b; o1 = -(LIO.T @ u[:m]+lo); o2 = -(LIO.T @ u[m:2*m]+lo); f = np.array([(-2*g+o1+o2)/(2*D), (s2+o2)/D, (s1+o1)/D]); mf = f.min(0); new = np.where(mf > 0, f.argmin(0)+1, 0); res = np.abs(b-np.maximum(0, mf)).max()
        if res < 1e-11*max(1, u.max()): break
        key = new.tobytes()
        if key in seen: ch = np.flatnonzero(new != pol); new = pol.copy(); pick = ch[np.argmax(np.abs(b-np.maximum(0, mf))[ch])]; new[pick] = f[:, pick].argmin()+1 if mf[pick] > 0 else 0
        seen.add(key); pol = new
    solve.res = res; solve.it = it; ZZ = np.zeros(n, bool); ZZ[O[(pol > 0) & (b > 0)]] = True; return x, h, inS, ZZ, u[:m], u[m:2*m], b[b > 0], abs((I.size)*h)
def report(S, s1, s2, g, h=.004, W=None):
    M = sum(y-x for x, y in S); W = W or .6*M*(s1+s2)/(2*g)+.3; x, h, inS, Z, b1, b2, bz, ms = solve(S, s1, s2, g, h, min(W, 3.)); U = (inS.sum()+Z.sum())*h; return U/(ms), max(b2.max(), bz.max() if len(bz) else 0)/ms, max(b1.max(), bz.max() if len(bz) else 0)/ms
if __name__ == '__main__':
    u, b2, b1 = report([(0., 1.)], .8, .2, 5.); print(f'large gap: max b2 = {b2:.4f}, max b1 = {b1:.4f}, |U|/|S| = {u:.3f}')
    worst = 0
    for s2, g in ((.2, .05), (.2, .15), (.1, .1), (.05, .1), (.02, .05), (.35, .1), (.5, .1), (.03, .02)):
        R = Rfun(1-2*s2, s2, g); B2 = B([(0., 1-s2), (1-s2+g, 1+g)])[1][2][0]; best = (0,); bb = (0,)
        for n in (1, 2, 3, 6, 10):
            for rho in ((1.,) if n == 1 else (1.1, 1.3, 1.6, 2., 2.6, 3.4, 4.5)):
                S = [(i*rho/n, i*rho/n+1/n) for i in range(n)]
                if rho*(n-1)/n > 4: continue
                u, b2, b1 = report(S, 1-s2, s2, g, h=min(.008, .06/n)); worst = max(worst, solve.res); best = max(best, (u, n, rho)); bb = max(bb, (b2, n, rho))
        print(f's2={s2} g={g}: max |U|/|S| = {best[0]:.3f} (comb n={best[1]}, rho={best[2]}), bound R = {R:.3f}, old bound {1+1/(2*g):.2f};  max b2 = {bb[0]:.4f} (n={bb[1]}, rho={bb[2]}), B_2 = {B2:.4f}, quotient {bb[0]/B2:.3f}', flush=True)
    print('largest residual of b = max(0, min f):', worst)
