"""Test of the construction in Proposition A (real case) with exact maximum points.

T is a finite probability space.  For fixed signs eps the functional
    (S+H, sum eps_j a_j psi_j) - |H|^2/2 - sum kappa_i |H-H_{i-1}|^2
with pointwise interval constraints is maximized pointwise in closed form, and
max_H Phi_k = max over eps of these maxima.  So for few functions psi_j the maximum points H_k are computed
exactly (up to rounding) by enumeration of all sign patterns.  The errors E_k are chosen adversarially.

Checked: |h_k| <= rho^k (Step 1), the measure of T\\E and the lower bound for small indices (Step 2),
the inequality (2.3) (Step 3), and the lower bound for the final function.
Second part: the same with much smaller L^infinity-balls ('tight'), where the constraints are really active;
there only the exact consequences of maximality are tested:
    kappa_k |h_k|^2 <= second difference <= 2 A(E_k)     and     a_j(|y_j|-|x_j|) <= Q_k |P|^2.
Evidence only; no proof depends on it.
"""
import itertools
import sys
import numpy as np

rng = np.random.default_rng(12345)


def system(m, N, spiky):
    w = rng.exponential(size=m) ** (3 if spiky else 1)
    w /= w.sum()
    psi = rng.standard_normal((m, N))
    if spiky:                      # large values on small atoms
        psi *= np.minimum(w ** -0.5, 200)[:, None] ** rng.uniform(0, 1, size=N)
    if rng.uniform() < .5:         # strongly dependent system
        psi = psi @ rng.standard_normal((N, N)) * .5 + psi[:, :1]
    G = psi.T @ (w[:, None] * psi)
    psi /= np.sqrt(np.linalg.eigvalsh(G)[-1]) * (1 + 1e-12)
    beta = np.min(w @ np.abs(psi))
    return w, psi, beta


def run(m, N, spiky, K, tight):
    w, psi, beta = system(m, N, spiky)
    a = 2.0 ** (-rng.uniform(0, 14, size=N))
    a /= np.linalg.norm(a) * (1 + 1e-12)
    ip = lambda F: psi.T @ (w * F)
    n2 = lambda F: float(np.sqrt(w @ F ** 2))
    A = lambda F: float(a @ np.abs(ip(F)))
    signs = np.array(list(itertools.product([1.0, -1.0], repeat=N)))
    fe = signs @ (a[:, None] * psi.T)             # all f_eps
    rho = .25
    lam0 = (64 / beta) if not tight else rng.uniform(.3, 1.5)
    lam = [lam0 * (2 * rho) ** k for k in range(K + 1)]
    eps = [None] + [2.0 ** (-k - 2) * rho ** (2 * k) for k in range(1, K + 1)]
    kap = [None] + [2.0 ** (-k - 1) for k in range(1, K + 1)]
    H = [np.zeros(m)]                             # H[0] is H_{-1}
    S = np.zeros(m)
    out = dict(step1=0., mu=0., small=9., allj=9., diff=-9., varj=-9., active=0)
    prev = None
    for k in range(K + 1):
        lo = np.max([H[i] - lam[i] for i in range(k + 1)], axis=0)
        hi = np.min([H[i] + lam[i] for i in range(k + 1)], axis=0)
        Q = .5 + sum(kap[1:k + 1])
        lin = 2 * sum((kap[i] * H[i] for i in range(1, k + 1)), np.zeros(m))
        cand = np.clip((fe + lin) / (2 * Q), lo, hi)
        q = .5 * (cand ** 2) @ w + sum((kap[i] * ((cand - H[i]) ** 2 @ w) for i in range(1, k + 1)), np.zeros(len(cand)))
        val = np.abs((S + cand) * w @ psi) @ a - q
        Hk = cand[np.argmax(val)]
        out['active'] = max(out['active'], float(w[(Hk <= lo + 1e-15) | (Hk >= hi - 1e-15)].sum()))
        hk = Hk - H[-1]
        x = ip(S + Hk)
        if k >= 1:
            base = prev                            # S_{k-1}+H_{k-1}
            d = A(base + hk + E) - A(base + hk) - A(base + E) + A(base)
            out['diff'] = max(out['diff'], kap[k] * n2(hk) ** 2 - d, d - 2 * A(E))
            out['step1'] = max(out['step1'], n2(hk) / rho ** k)
        else:
            out['step1'] = n2(hk)
        good = np.all([np.abs(Hk - H[i]) <= lam[i] / 2 for i in range(k + 1)], axis=0)
        out['mu'] = max(out['mu'], float(w[~good].sum()) / beta ** 2)
        for j in range(N):
            for s in (beta / 4, beta / 16, 1.0, .1):
                if s * a[j] <= lam[k] / 2:
                    P = s * a[j] * np.sign(psi[:, j]) * good
                    out['varj'] = max(out['varj'], (a[j] * (abs(ip(P)[j]) - abs(x[j])) - Q * n2(P) ** 2) / a[j] ** 2)
            if a[j] <= 2 * lam[k] / beta:
                out['small'] = min(out['small'], abs(x[j]) / (beta ** 2 * a[j]))
            out['allj'] = min(out['allj'], abs(x[j]) / (beta ** 2 * a[j]))
        prev = S + Hk
        H.append(Hk)
        if k < K:                                  # adversarial error, |E| <= eps_{k+1}
            j = np.argmin(np.abs(np.log(np.maximum(np.abs(x), 1e-300) / eps[k + 1])) if rng.uniform() < .7 else rng.uniform(size=N))
            v = -np.sign(x[j]) * psi[:, j] if rng.uniform() < .8 else rng.standard_normal(m)
            E = eps[k + 1] * v / n2(v)
            S = S + E
    out['final'] = float(np.min(np.abs(ip(S + H[-1])) / (beta ** 2 * a)))
    return out


tot = {}
for tight in (False, True):
    acc = []
    for trial in range(300):
        acc.append(run(int(rng.integers(6, 40)), int(rng.integers(2, 11)), rng.uniform() < .6, 9, tight))
    f = lambda key, fun: fun(o[key] for o in acc)
    print('--- %s: 300 systems, 10 steps each' % ('tight balls' if tight else 'constants of Proposition A'))
    print('largest measure of the set where a constraint is active: %.3f' % f('active', max))
    print('exact consequences of maximality, largest violation: second difference %.1e, variation %.1e (rounding only)'
          % (f('diff', max), f('varj', max)))
    if not tight:
        print('Step 1: max |h_k|/rho^k = %.3f (must be <= 1)' % f('step1', max))
        print('Step 2: max mu(T\\E)/beta^2 = %.4f (must be <= 1/4); min |x_j|/(beta^2 a_j), small j = %.3f (must be >= 1/16)'
              % (f('mu', max), f('small', min)))
        print('Step 3: min |x_j|/(beta^2 a_j) over all steps = %.3f; at the last step = %.3f (must be >= 1/20)'
              % (f('allj', min), f('final', min)))
        ok = f('step1', max) <= 1 and f('mu', max) <= .25 and f('small', min) >= 1 / 16 and f('allj', min) >= 1 / 20
        tot['A'] = ok
    tot['max' + str(tight)] = f('diff', max) < 1e-9 and f('varj', max) < 1e-9
print('PASS' if all(tot.values()) else 'FAIL', tot, file=sys.stdout)
