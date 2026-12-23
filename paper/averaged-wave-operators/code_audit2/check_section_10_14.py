"""Curated by Paata Ivanisvili
Paper audit 2 of paper/averaged-wave-operators: independent check of Sections 10-14 (proof of Theorem 4).
Written without looking at the programs of the target folder. Evidence only; the audit is by hand.

1. Lemma 10.1 in exact rational arithmetic: matrix, sums, value -11/9, rank 7, determinant -2310.
2. Formula (11.4) for random families z (not close to z0), relative to the definition (11.3) of k.
3. Proposition 13.1 on finite trees: iteration of the paper; remaining values E_m s_m, E_m s*_m; |z - z0| against delta.
4. rank of the commutator numerator, norm of X_n, value of -i * int Phi^1_v dr/r against -(pi/16)(11/9) = -0.23998.
5. locality |z_us - z_u's| against delta^(|s|/2), only for |u| = |u'|, because the tree is truncated at a fixed depth."""
import itertools, math
import numpy as np
from fractions import Fraction as F

t = [-12, -3, 4, 6]; a0 = [6, 7, 0, 0]; g0 = [F(1, x) for x in t]; h0 = [86, 15, 22, 40]
R4 = range(4)
def Kmat(a, g, h): return [[0 if i == j else (a[i]-a[j]+h[j]*(g[i]-g[j]))/F(t[i]-t[j]) for j in R4] for i in R4]
K0 = Kmat([F(x) for x in a0], g0, [F(x) for x in h0])
print('36 K =', [[int(36*x) for x in row] for row in K0], ' row sums', [str(sum(r)) for r in K0], ' column sums', [str(sum(K0[i][j] for i in R4)) for j in R4])
print('sum sgn * K =', sum(K0[i][j]*(1 if t[i] > t[j] else -1) for i in R4 for j in R4 if i != j))
def Lam(z):
    k = Kmat(z[0:4], z[4:8], z[8:12]); return [sum(k[i]) for i in R4]+[sum(k[i][j] for i in R4) for j in R4]
z0 = [F(x) for x in a0]+g0+[F(x) for x in h0]
D = []
for m in range(12):   # Lam is affine in each single variable
    z = list(z0); z[m] += 1; D.append([x-y for x, y in zip(Lam(z), Lam(z0))])
def rank(M):
    M = [r[:] for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                q = M[i][c]/M[r][c]; M[i] = [x-q*y for x, y in zip(M[i], M[r])]
        r += 1
    return r
print('rank of D Lambda(z0) =', rank(D), '  determinant =', round(np.linalg.det(np.array([[4, -1, -9], [23, -25, 83], [1, 4, -2]], float))))

T = np.array(t, float); Z0 = np.array([float(x) for x in z0])
DL = np.array([[float(x) for x in row] for row in D]).T      # 8 x 12
B = np.linalg.pinv(DL)                                       # W = orthogonal complement of the kernel

class Tree:
    def __init__(self, n, kap):
        self.n, self.kap = n, kap; self.fac = [kap, kap, kap, kap**math.sqrt(2)]
        self.words = [list(itertools.product(R4, repeat=m)) for m in range(n+1)]
        self.rho = {(): kap}
        for m in range(n):
            for v in self.words[m]:
                for i in R4: self.rho[v+(i,)] = self.fac[i]*self.rho[v]
        self.leaves = self.words[n]; self.L = len(self.leaves)
        self.dig = np.array(self.leaves)
        # tail sums sum_{m>l} rho_{w|m-1}/rho_v t_{w_m}, exact relative differences without cancellation
        self.ell = np.zeros((self.L, self.L), int); self.tau = np.ones((self.L, self.L)); self.rv = np.ones((self.L, self.L))
        tail = np.zeros((n+1, self.L))   # tail[l][w] = sum_{m>l} (rho_{w|(m-1)}/rho_{w|(l-1)}) t_{w_m}, l>=1
        for w, om in enumerate(self.leaves):
            for l in range(1, n+1):
                tail[l][w] = sum(self.rho[om[:m-1]]/self.rho[om[:l-1]]*T[om[m-1]] for m in range(l+1, n+1))
        eq = np.ones((self.L, self.L), bool)
        for l in range(1, n+1):
            d = self.dig[:, l-1]; new = eq & (d[:, None] != d[None, :])
            self.ell[new] = l
            tt = (T[d]+tail[l])[:, None]-(T[d]+tail[l])[None, :]
            self.tau[new] = tt[new]
            r = np.array([self.rho[om[:l-1]] for om in self.leaves])
            self.rv[new] = np.broadcast_to(r[:, None], new.shape)[new]
            eq &= (d[:, None] == d[None, :])
    def functions(self, z):
        g = np.zeros(self.L); h = np.zeros(self.L); a = np.zeros(self.L)
        for w, om in enumerate(self.leaves):
            for m in range(1, self.n+1):
                v = om[:m-1]; G = math.sqrt(4**len(v)*self.rho[v]); zz = z[v]; i = om[m-1]
                a[w] += G*G*zz[i]-h[w]*G*zz[4+i]; g[w] += G*zz[4+i]; h[w] += G*zz[8+i]
        return a, g, h
    def kexp(self, z):
        """formula (11.4), evaluated without cancellation"""
        k = np.zeros((self.L, self.L))
        n = self.n
        tab = {}
        for w, om in enumerate(self.leaves):
            for l in range(1, n+1):
                rho = chi = al = sig = 0.0
                for m in range(l+1, n+1):
                    v = om[:m-1]; G = math.sqrt(4**len(v)*self.rho[v]); zz = z[v]; i = om[m-1]
                    sig += chi*G*zz[4+i]; al += G*G*zz[i]; rho += G*zz[4+i]; chi += G*zz[8+i]
                tab[w, l] = (rho, chi, al, sig)
        for w, om in enumerate(self.leaves):
            for w2, om2 in enumerate(self.leaves):
                l = self.ell[w, w2]
                if l == 0: continue
                v = om[:l-1]; G = math.sqrt(4**len(v)*self.rho[v]); zz = z[v]; i, j = om[l-1], om2[l-1]
                r, c, al, s = tab[w, l]; r2, c2, al2, s2 = tab[w2, l]
                k[w, w2] = G*G*(zz[i]-zz[j]+zz[8+j]*(zz[4+i]-zz[4+j]))+(al-s)-(al2-s2)+G*r*(zz[8+j]-zz[8+i])+c2*(G*(zz[4+i]-zz[4+j])+r-r2)
        return k
    def kernel(self, k):
        with np.errstate(divide='ignore', invalid='ignore'):
            Kc = np.where(self.ell > 0, k/(2*np.sin(self.rv*self.tau/2)), 0.0)
        return Kc
    def residual(self, Kc):
        """components 4(E_m s_m(vi) - E_{m-1}s_{m-1}(v)) and the same for s*, for all v"""
        w = 4.0**(-self.n); prev = [np.zeros(1), np.zeros(1)]; out = {}
        cum = [np.zeros(self.L), np.zeros(self.L)]
        for m in range(1, self.n+1):
            mask = self.ell == m
            cum[0] += w*np.where(mask, Kc, 0).sum(1); cum[1] += w*np.where(mask, Kc, 0).sum(0)
            cur = [c.reshape(4**m, -1).mean(1) for c in cum]
            for idx, v in enumerate(self.words[m-1]):
                out[v] = np.concatenate([4*(cur[q].reshape(-1, 4)[idx]-prev[q][idx]) for q in (0, 1)])
            prev = cur
        self.last = max(np.abs(prev[0]).max(), np.abs(prev[1]).max())
        return out
rng = np.random.default_rng(3)
tr = Tree(3, 0.01)
zr = {v: rng.normal(size=12) for m in range(3) for v in tr.words[m]}
a, g, h = tr.functions(zr)
kdef = a[:, None]-a[None, :]+h[None, :]*(g[:, None]-g[None, :]); ke = tr.kexp(zr)
print('formula (11.4), random family: largest error', f'{np.abs(kdef-ke).max():.1e}', ' size of k', f'{np.abs(kdef).max():.1e}')
print('predicted value -(pi/16)(11/9) =', round(-math.pi/16*11/9, 5))
for n, kap in [(3, 0.01), (4, 0.0025), (4, 0.001), (4, 0.0003), (4, 0.00005)]:
    tr = Tree(n, kap); delta = 2*math.sqrt(kap)
    z = {v: Z0.copy() for m in range(n) for v in tr.words[m]}
    for it in range(40):
        Kc = tr.kernel(tr.kexp(z)); res = tr.residual(Kc)
        z = {v: z[v]-B@res[v] for v in z}
        if max(np.abs(r).max() for r in res.values()) < 1e-11: break
    Kc = tr.kernel(tr.kexp(z)); res = tr.residual(Kc)
    dist = max(np.linalg.norm(z[v]-Z0) for v in z)
    norm = np.linalg.norm(Kc*4.0**(-n), 2)
    a, g, h = tr.functions(z); N = a[:, None]-a[None, :]+h[None, :]*(g[:, None]-g[None, :]); sv = np.linalg.svd(N, compute_uv=False)
    vals = []
    for m in range(1, n+1):   # -i int Phi_v^1 dr/r = pi 4^{|v|} iint K sgn(tau), averaged over |v| = m-1
        vals.append(math.pi*(np.where(tr.ell == m, Kc*np.sign(tr.tau), 0)).sum()*16.0**(-n)*1.0)
    loc = max((np.linalg.norm(z[u+s]-z[u2+s])/delta**(len(s)/2) for q in range(0, n) for s in tr.words[q]
               for m1 in range(0, n-q) for u in tr.words[m1][:16] for u2 in tr.words[m1][:16]), default=0)
    print(f'n={n} kappa={kap}: iterations {it+1}, residual {max(np.abs(r).max() for r in res.values()):.0e}, |E_n s_n| {tr.last:.0e}, |z-z0|/delta {dist/delta:.2f}, '
          f'norm of X_n {norm:.3f}, 4th singular value/1st {sv[3]/sv[0]:.0e}, levels {[round(float(x),4) for x in vals]}, locality quotient {loc:.2f}')
