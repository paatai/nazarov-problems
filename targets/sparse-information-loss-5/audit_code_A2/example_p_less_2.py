# Curated by Paata Ivanisvili
# Sharpness for p < 2: discrete model of the third example ([A], 7.8), m = 2, n = 1.
# Core of sigma: 2^J atoms c_I, |I| = J, mass 2^{-J} each (Cantor measure with ratio lam).
# Peaks of w: atoms at the centres c_I, |I| = k <= J-1, with mass 2^{k(r-1)} l_k^r (common factors dropped), r = 2p.
# T = R^{(1)}: kernel (x-y1)/|(x-y1,x-y2)|^3.  Norm L^r(sigma) x L^r(sigma) -> L^p(w), from below by a
# monotone power iteration with many starts.  Sparse form: phi = 1.
# Prediction: ||T|| ~ J^{1/p-1/2}, sparse ~ J^{1/p}, quotient ~ J^{1/2}.
import numpy as np
rng = np.random.default_rng(3)


def tree(J, lam):
    levels = [np.array([0.0])]
    ell = 1.0
    for k in range(J):
        c = levels[-1]
        levels.append(np.concatenate([c + ell/4, c - ell/4]))
        ell *= lam
    return levels


def run(J, lam, p, starts=24, iters=300):
    r = 2*p
    lev = tree(J, lam)
    y = lev[J]; s = np.full(len(y), 2.0**-J)
    x = np.concatenate([lev[k] for k in range(J)])
    k = np.concatenate([np.full(len(lev[k]), k) for k in range(J)])
    lk = lam**k.astype(float)
    # T_I scaled by (l_k 2^k)^2 so that w-mass becomes 2^{-k}
    a = (x[:, None] - y[None, :])/lk[:, None]
    scale = 2.0**k
    K = a[:, :, None]/(a[:, :, None]**2 + a[:, None, :]**2)**1.5
    K = K*(scale**2)[:, None, None]*s[None, :, None]*s[None, None, :]
    wm = 2.0**(-k)
    best = 0
    for st in range(starts):
        if st == 0: f1 = np.ones(len(y)); f2 = np.ones(len(y))
        elif st < 6:
            # Rademacher type functions
            bits = np.array([[1 if (i >> b) & 1 else -1 for b in range(J)] for i in range(len(y))])
            f1 = bits @ rng.choice([-1, 1], J)/np.sqrt(J) + 0.01*rng.normal(size=len(y)); f2 = np.ones(len(y)) + 0.1*rng.normal(size=len(y))
        else: f1 = rng.normal(size=len(y)); f2 = np.abs(rng.normal(size=len(y)))
        nr = lambda f: (s @ abs(f)**r)**(1/r)
        f1 = f1/nr(f1); f2 = f2/nr(f2); old = 0
        for it in range(iters):
            A = np.einsum('iab,b->ia', K, f2)
            T = A @ f1
            g = A.T @ (wm*abs(T)**(p - 1)*np.sign(T))/s
            f1 = np.sign(g)*abs(g)**(1/(r - 1)); f1 /= nr(f1)
            B = np.einsum('iab,a->ib', K, f1)
            T = B @ f2
            v = (wm @ abs(T)**p)**(1/p)
            g = B.T @ (wm*abs(T)**(p - 1)*np.sign(T))/s
            f2 = np.sign(g)*abs(g)**(1/(r - 1)); f2 /= nr(f2)
            if it > 20 and v < old*(1 + 1e-7): break
            old = v
        best = max(best, v)
    sparse = wm.sum()**(1/p)      # <sigma>_{D_I}^2 (l_k 2^k)^2 = 1
    return best, sparse


if __name__ == '__main__':
    for p in (1.15, 1.5, 1.9):
        print('p = %.2f, lam = 1/64' % p)
        for J in (2, 3, 4, 5, 6, 7, 8):
            b, sp = run(J, 1/64, p, starts=14 if J > 6 else 24)
            print('  J=%d ||T||=%.4f ||T||/J^(1/p-1/2)=%.4f sparse=%.4f quotient=%.4f quotient/J^(1/2)=%.4f'
                  % (J, b, b/J**(1/p - 0.5), sp, sp/b, sp/b/J**0.5), flush=True)
