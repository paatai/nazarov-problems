# Curated by Paata Ivanisvili
# N203, hostile audit A. Lemma 6.1 (transfer without a factor n per letter), tested with EXPLICIT constants from its proof on real
# channel data: words x != y of length n <= 9, all orders k <= n, random and optimised points Z*, q from 10^-6 to 0.999.
# With kappa = min_r Re((1+Z_r*)/(1-Z_r*)), R' = 2q/(p kappa), a = log 1/|F(Z*)|, W = sum log 1/(1-|Z_r*|), eps = max_{|I|=k}|Delta T_I|:
#   (T)  log(1/eps) <= (2R'+1)(a + 2k log 2) + 2R'(W + k log 4 + log 2 + 2k log c0) + W + k log 32,  c0 = sup (1+|v|)/|2+v| on Re v=-1/2
#   (G)  |F(Z)| <= eps 4^k prod 1/(1-|Z_r|)   whenever |Z_r| < 1 and Re((1+Z_r)/(1-Z_r)) >= 2q/p   (steps (i), (ii))
# and the identity (prod Z_r) G(u) = p^k F(Z) (UB2, (4.14)).
import itertools, math
import numpy as np
from small_n_pairs import moments
rng = np.random.default_rng(20261229)
yy = np.linspace(0, 200, 400001); c0 = ((1 + np.sqrt(.25 + yy**2)) / np.sqrt(2.25 + yy**2)).max()
print("c0 = %.5f" % c0)

def setup(n, k):
    S = np.array(list(itertools.combinations(range(1, n + 1), k)))                 # 1-based positions / ranks
    ex = np.concatenate([S[:, :1], np.diff(S, axis=1)], axis=1)                       # exponents i_1, gaps
    masks = np.array([sum(1 << (i - 1) for i in s) for s in S])
    return S, ex, masks

def Fval(D, ex, Z):            # Z: (..., k)
    return (np.prod(Z[..., None, :] ** ex, axis=-1) * D).sum(-1)

def caley_inv(w): return (w - 1) / (w + 1)

tot = 0; worstT = -np.inf; worstG = -np.inf; idmax = 0; argT = argG = None
for n in range(2, 10):
    for (a_, b_) in [(1, 10**6), (1, 100), (1, 10), (1, 2), (9, 10), (99, 100), (999, 1000)]:
        q = a_ / b_; p = 1 - q
        M = moments(n, a_, b_)
        X = 1 << n
        for trial in range(40):
            if trial % 4 == 0: x, y = rng.choice(X, 2, replace=False)
            else:                                                       # words that agree up to a late place / differ only at the end
                x = int(rng.integers(X)); y = x ^ (1 << (n - 1 - int(rng.integers(0, 2))))
            k = int(rng.integers(1, n + 1))
            S, ex, masks = setup(n, k)
            bitx = np.array([1.0 if (x & m) == m else 0.0 for m in masks]); bity = np.array([1.0 if (y & m) == m else 0.0 for m in masks])
            D = bity - bitx
            if not D.any(): continue
            DT = np.array([(M[y, m] - M[x, m]) / b_**n for m in masks], dtype=float)   # exact integers, one rounding
            eps = np.abs(DT).max(); assert eps > 0
            # identity (4.14) at random u in the unit disc
            u = np.sqrt(rng.random(k)) * np.exp(2j * np.pi * rng.random(k)); Z = q + p * u
            exr = ex - 1
            Gu = (np.prod(u ** exr, axis=1) * DT).sum()
            lhs, rhs = np.prod(Z) * Gu, p**k * Fval(D, ex, Z)
            idmax = max(idmax, abs(lhs - rhs) / max(p**k, 1e-300))
            # (G): half-plane Re w >= 2q/p ; include the boundary line and points close to Z = 1 and Z = -1
            m = 3000
            re = 2 * q / p + (rng.random((m, k)) < .6) * 10 ** rng.uniform(-6, 3, (m, k)) + 1e-12
            im = rng.choice([-1, 1], (m, k)) * 10 ** rng.uniform(-6, 4, (m, k)) * (rng.random((m, k)) < .7)
            Z = caley_inv(re + 1j * im)
            one = 4 * re / (np.abs(re + 1j * im + 1)**2) / (1 + np.abs(Z))                # 1-|Z| without cancellation
            r = np.log(np.abs(Fval(D, ex, Z)) + 1e-300) - math.log(eps) - k * math.log(4) + np.log(one).sum(1)
            if r.max() > worstG: worstG = r.max(); argG = (n, q, k)
            # (T): arbitrary points Z* in the open polydisc
            re = 10 ** rng.uniform(-5, 3, (m, k)); im = rng.choice([-1, 1], (m, k)) * 10 ** rng.uniform(-5, 3, (m, k))
            if trial % 2: re = np.repeat(re[:, :1], k, 1)
            Z = caley_inv(re + 1j * im); one = 4 * re / (np.abs(re + 1j * im + 1)**2) / (1 + np.abs(Z))
            FZ = np.abs(Fval(D, ex, Z)); good = FZ > 1e-9 * np.prod(1 / one, axis=1) * 1e-3
            if not good.any(): continue
            a = -np.log(FZ[good]); W = -np.log(one[good]).sum(1); kap = re[good].min(1); Rp = 2 * q / (p * kap)
            right = (2 * Rp + 1) * (a + 2 * k * math.log(2)) + 2 * Rp * (W + k * math.log(4) + math.log(2) + 2 * k * math.log(c0)) + W + k * math.log(32)
            d = math.log(1 / eps) - right                                  # must be <= 0
            tot += good.sum()
            if d.max() > worstT: worstT = d.max(); i = int(d.argmax()); argT = (n, q, k, float(math.log(1 / eps)), float(right[i]))
print("identity (4.14): largest |lhs-rhs|/p^k = %.2e" % idmax)
print("(G): largest log( |F(Z)| / (eps 4^k prod 1/(1-|Z_r|)) ) = %.4f  (must be <= 0), at (n,q,k) =" % worstG, argG)
print("(T): %d points; largest log(1/eps) - right side = %.4f (must be <= 0), at (n,q,k,left,right) =" % (tot, worstT), argT)
